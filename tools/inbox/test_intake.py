from concurrent.futures import ThreadPoolExecutor
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest
from unittest.mock import Mock, patch

from tools import inbox as intake, publication as handbook
from tools.inbox import adoption, arena, editorial, video

EXAMPLE = {"kind": "new", "difference": "A scheduled caller bypassed the check.",
           "target": "ENG-M11", "operation": "after", "current": "Folder boundaries",
           "change": "Check scheduled callers too.", "evidence": "A second job disagreed.",
           "test": "Replay the eligibility boundary at exactly 100."}


YES = {"vote": "yes", "reason": "Covers the scheduled caller."}
MAJORITY = {"votes": {"astra": YES, "neon": {"vote": "no", "reason": "Already covered."},
                      "fable": YES}}


def example_audit(parent):
    return ('**Capability.** The next worker can find every delivered request.\n\n'
            '## Audit\n\n**Scope.** Every handoff.\n\n**Inventory.** Read the log.\n\n'
            '**Gaps.** Two results.\n\n**Coverage.** One result.\n\n'
            f'### {parent}.A Follow an attempt\n\n**Trace.** Find the request.\n\n'
            '**Flag.** Repeated writes.\n\n**Keep.** Retried reads.\n\n**Fix.** Check the receipt first.\n\n'
            f'### {parent}.B Check recovery\n\n**Trace.** Find the reply.\n\n'
            '**Flag.** Lost work.\n\n**Keep.** Pending work.\n\n**Fix.** Read the queue.\n')


class BookFixture(unittest.TestCase):
    def setUp(self):
        # Even the live write path runs on an isolated copy of the book.
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        for path in handbook.bundle():
            copy = root / path.relative_to(handbook.ROOT)
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, copy)
        paths = {name: root / getattr(handbook, name).relative_to(handbook.ROOT)
                 for name in ("BOOK", "SKILL", "RESEARCH")}
        book = patch.multiple(handbook, ROOT=root, **paths)

        def editor(name, prompt, **options):
            if name == "neon":
                return json.loads(prompt.splitlines()[-1])["write"]
            return {"preserves": True, "reason": "Same decision."}

        editing = patch("tools.inbox.editorial.ask", side_effect=editor)
        self.editor = editing.start()
        self.addCleanup(editing.stop)
        # These scripted replies cite one shared batch. Adapter tests exercise the
        # real budget on all three books, and batching tests set a smaller limit.
        budget = patch.object(arena, "TEXT_BUDGET", 1_000_000)
        budget.start()
        self.addCleanup(budget.stop)
        checker = patch("tools.inbox.consistency.ask", return_value={
            "status": "distinct", "reference": "engineering/01:1", "reason": "A new case."})
        self.checker = checker.start()
        self.addCleanup(checker.stop)
        book.start()
        self.addCleanup(book.stop)
        self.target, self.spot = next((key, spot) for key, spot in adoption.locations().items()
                                      if key.startswith("10:") and key[3:].isdigit())
        self.edit = dict(EXAMPLE, target=self.target, current=self.spot.current, revision=self.spot.revision)

    def checked(self, edit):
        result = dict(MAJORITY, proposal=edit, status="accepted")
        editorial.finish(result)
        return result


class IntakeTests(BookFixture):
    def test_two_votes_write_exact_replacement_and_one_cannot(self):
        before = handbook.read(self.spot.path)
        result = {"votes": {"astra": YES, "critic": YES},
                  "proposal": dict(self.edit, operation="replace")}
        intake.apply_vote(result)
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(handbook.read(self.spot.path), before)
        result = self.checked(result["proposal"])
        intake.apply_vote(result)
        self.assertEqual(result["status"], "applied")
        self.assertEqual(handbook.read(self.spot.path),
                         before.replace(self.spot.current, self.edit["change"], 1))

    def test_invalid_majority_cannot_change_the_book(self):
        before = self.spot.path.read_bytes()
        for bad in ({"vote": "yes"}, dict(YES, status="failed"), dict(YES, reason=" ")):
            result = {"votes": {"astra": YES, "neon": bad}, "proposal": self.edit}
            intake.apply_vote(result)
            self.assertEqual(result["status"], "incomplete")
        result = dict(MAJORITY, proposal=self.edit, videos=[{"times": ["00:01"]}])
        intake.apply_vote(result)
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(self.spot.path.read_bytes(), before)

    def test_failed_check_rolls_back_and_stale_vote_preserves_other_work(self):
        before = self.spot.path.read_bytes()
        result = self.checked(self.edit)
        chapter = next(handbook.BOOK.glob("01 *.md"))
        chapter.write_bytes(b"[Missing](unknown-local-file.md)\n\n" + chapter.read_bytes())
        intake.apply_vote(result)
        self.assertIn("broken portable link", result["reason"])
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(self.spot.path.read_bytes(), before)
        changed = b"Additional edit.\n\n" + before
        self.spot.path.write_bytes(changed)
        intake.apply_vote(result)
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(self.spot.path.read_bytes(), changed)

    def test_edit_cannot_target_a_path_or_insert_markup(self):
        for edit in (dict(self.edit, target="../AGENTS.md"), dict(self.edit, change="Text\n## heading"),
                     dict(self.edit, change="Link [run](command:unsafe)")):
            with self.assertRaises(ValueError):
                adoption.apply(edit)

    def test_one_parallel_vote_on_one_edit(self):
        prompts = {}
        barrier = Barrier(3)

        def run(name, brief):
            self.assertNotIn(name, prompts)
            prompts[name] = brief
            barrier.wait(timeout=5)
            return {"vote": "no" if name == "fable" else "yes", "reason": "scope"}

        self.assertEqual(arena.compare(EXAMPLE, run)["status"], "accepted")
        self.assertEqual(set(prompts), {"astra", "neon", "fable"})
        self.assertEqual(len(set(prompts.values())), 1)

    def test_committed_changes_survive_a_lost_acknowledgment(self):
        url = "https://example.org/accepted"
        with TemporaryDirectory() as folder:
            state = Path(folder)
            vote = Mock(return_value=dict(MAJORITY))
            with patch.object(intake.recovery, "recover", side_effect=KeyboardInterrupt()), self.assertRaises(KeyboardInterrupt):
                intake.process(url, state, lambda _: self.changed_rule(), vote)
            after = self.spot.path.read_bytes()
            self.assertEqual(intake.process(url, state, lambda _: self.changed_rule(), vote), "duplicate")
            self.assertEqual(self.spot.path.read_bytes(), after)
            self.assertFalse((state / "pending").exists())
            self.assertEqual(json.loads(next(state.glob("*.json")).read_bytes())["status"], "applied")
        vote.assert_called_once()

    def test_failed_adapter_cannot_cast_a_vote(self):
        for name in arena.VOTERS:
            with self.subTest(adapter=name):
                def vote(who, prompt):
                    if who == name:
                        return {"status": "failed", "vote": "yes", "reason": "unusable"}
                    return {"vote": "yes" if who == next(v for v in arena.VOTERS if v != name)
                            else "no", "reason": "evaluated"}
                self.assertEqual(arena.compare(EXAMPLE, vote)["status"], "incomplete")

    def test_invalid_vote_and_missing_model_do_not_grant_permission(self):
        def run(name, brief):
            if name == "neon":
                raise TimeoutError()
            return {"vote": "yes" if name == "astra" else "yes if narrowed", "reason": "scope"}
        self.assertEqual(arena.compare(EXAMPLE, run)["status"], "incomplete")
        self.assertEqual(arena.compare(EXAMPLE, lambda *_: {"vote": "no", "reason": "weak"})["status"],
                         "dropped")

    def test_replay_and_concurrent_aliases_only_vote_once(self):
        prepare = Mock(return_value=self.edit)
        vote = Mock(return_value=dict(MAJORITY))
        with TemporaryDirectory() as folder:
            state = Path(folder)
            urls = ["https://youtu.be/12345678901", "https://youtube.com/watch?v=12345678901"]
            # Submit the alias while the first review still owns the lock.
            with ThreadPoolExecutor(1) as worker:
                def overlap(url):
                    other = worker.submit(intake.process, urls[1], state, prepare, vote)
                    self.assertEqual(other.result(timeout=5), "busy")
                    return self.edit

                prepare.side_effect = overlap
                self.assertEqual(intake.process(urls[0], state, prepare, vote), "applied")
            self.assertEqual(intake.process(urls[0], state, prepare, vote), "duplicate")
            self.assertEqual(json.loads(next(state.glob("*.json")).read_text(encoding="utf8"))["proposal"], self.edit)
            self.assertEqual(handbook.read(self.spot.path).count(self.edit["change"]), 1)
        prepare.assert_called_once()
        passage = handbook.read(next(handbook.BOOK.glob("01 *.md"))).splitlines()[0]
        vote.assert_called_once_with(dict(self.edit, compare_with={"engineering/01:1": passage}))

    def test_inbox_ignores_known_links_and_unreadable_input(self):
        with TemporaryDirectory() as folder:
            state = Path(folder)
            (state / "item.url").write_text("[InternetShortcut]\nURL=https://youtu.be/O_zcc6Xl12g")
            (state / "links.txt").write_text("noise\nhttps://example.org/two\n")
            prepare = Mock(return_value={"status": "unreadable"})
            vote = Mock()
            self.assertCountEqual([intake.process(url, state, prepare, vote)
                                   for url in intake.links(state)], ["duplicate", "incomplete"])
            prepare.assert_called_once()
            vote.assert_not_called()

    @patch("tools.inbox.sources.read", return_value=("Public article", []))
    @patch("tools.inbox.arena.ask")
    def test_reader_sees_detail_below_the_summary_and_voters_get_cited_rules(self, ask, reader):
        # The summary omits this step. Reviewers must see changes inside the procedure.
        catalogue = next(handbook.BOOK.glob("11 *.md"))
        detail = "Compare findings before and after the reporting filter."
        marker = '<a id="eng-m40"></a>'
        catalogue.write_text(handbook.read(catalogue).replace(marker, marker + "\n" + detail), encoding="utf8")
        ask.return_value = dict(EXAMPLE, target=self.target, difference="Closest checks are ENG-M40 and M40.")
        proposal = intake.frame("https://example.org/reviewer-evaluation")
        prompt = ask.call_args.args[1]
        for n in ("00", "12", "13", "14"):
            self.assertIn(handbook.read(next(handbook.BOOK.glob(n + " *.md"))), prompt)
        self.assertIn(handbook.read(handbook.SKILL), prompt)
        self.assertEqual(list(proposal["cited_mechanisms"]), ["ENG-M40"])
        self.assertIn(detail, prompt)
        self.assertIn(detail, proposal["cited_mechanisms"]["ENG-M40"])
        self.assertNotIn("### M39.", proposal["cited_mechanisms"]["ENG-M40"])

    @patch("tools.inbox.sources.download")
    @patch("tools.inbox.arena.ask")
    def test_post_reader_includes_quoted_source(self, ask, fetch):
        tweet = {"id": "123", "text": "Comment", "quote": {
            "id": "456", "text": "Original evidence"}}
        fetch.return_value = json.dumps({"tweet": tweet})
        ask.return_value = dict(EXAMPLE, target=self.target, change="Share a workflow only when permissions match.")
        vote = Mock(return_value=dict(MAJORITY))
        with TemporaryDirectory() as folder:
            state = Path(folder)
            url = "https://x.com/user/status/123?s=tracking"
            self.assertEqual(intake.process(url, state, vote=vote), "applied")
            self.assertEqual(intake.process("https://twitter.com/i/status/123", state, vote=vote),
                             "duplicate")
            vote.assert_called_once()
            proposal = vote.call_args.args[0]
            self.assertEqual(self.spot.current, proposal["current"])
            self.assertIn("## Audit", proposal["chapter"])
            self.assertIn(handbook.read(self.spot.path).splitlines()[-1], proposal["chapter"])
            self.assertEqual(len(proposal["related"]), 10)
            self.assertEqual(proposal["source_text"][1]["text"], "Original evidence")
            self.assertNotIn("source_text", next(state.glob("*.json")).read_text())
        fetch.assert_called_once_with("https://api.fxtwitter.com/i/status/123", 512_000)
        prompt = ask.call_args.args[1]
        self.assertIn("Original evidence", prompt)
        self.assertNotIn("media_not_reviewed", prompt)
        self.assertNotIn("s=tracking", prompt)
        self.assertFalse(ask.call_args.kwargs["search"])

    @patch("tools.inbox.sources.download")
    def test_post_reader_rejects_wrong_id_and_handles_outages(self, fetch):
        url = "https://twitter.com/user/status/123"
        fetch.return_value = '{"tweet":{"id":"124","text":"wrong"}}'
        self.assertEqual(intake.public_post(url), [])
        fetch.side_effect = TimeoutError()
        self.assertEqual(intake.public_post(url), [])
        self.assertEqual(intake.public_post("https://example.org/status/123"), [])
        self.assertEqual(fetch.call_count, 2)

    def test_incomplete_evidence_is_never_a_rejection_or_approval(self):
        for vote in ("yes", "no"):
            def run(name, prompt, **kwargs):
                if name == "neon":
                    return {"status": "incomplete", "reason": "Missing demonstration"}
                return {"vote": vote, "reason": "Judgment", "visual": "00:01 chart"}
            result = arena.compare(dict(EXAMPLE, _images=[b"image"], videos=[{"times": ["00:01"]}]), run)
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(result["votes"]["astra"]["vote"], vote)

    @patch("tools.inbox.sources.download")
    @patch("tools.inbox.video.watch")
    @patch("tools.inbox.arena.ask")
    def test_quoted_video_reaches_reader_and_all_voters(self, ask, watch, fetch):
        url = "https://x.com/user/status/123"
        clip = "https://video.twimg.com/example.mp4"
        tweet = {"id": "123", "text": "Comment", "quote": {"id": "456", "text": "",
                 "media": {"videos": [{"url": clip}]}}}
        fetch.return_value = json.dumps({"tweet": tweet})
        watch.return_value = ({"times": ["00:01"], "transcript": "Practitioner describes a trial"}, [b"jpeg"])
        ask.return_value = EXAMPLE
        proposal = intake.frame(url)
        watch.assert_called_once_with(clip)
        self.assertIn("Practitioner describes", ask.call_args.args[1])
        self.assertEqual(ask.call_args.kwargs["images"], [b"jpeg"])

        def reviewer(name, brief, images=None):
            self.assertIn("Practitioner describes", brief)
            self.assertIn("without benchmarks", brief)
            self.assertEqual(images, [b"jpeg"])
            return {"vote": "yes", "visual": "00:01 view", "reason": "Useful trial"}

        with TemporaryDirectory() as folder:
            state = Path(folder)
            status = intake.process(url, state, lambda _: proposal, lambda p: arena.compare(p, reviewer))
            self.assertEqual(status, "applied")
            receipt = next(state.glob("*.json")).read_text(encoding="utf8")
            self.assertNotIn("Practitioner describes", receipt)
            self.assertEqual(len(json.loads(receipt)["votes"]), 3)
            self.assertIn(EXAMPLE["change"], handbook.read(adoption.locations()["ENG-M11"].path))
        watch.side_effect = video.MissingEvidence("No transcript")
        ask.reset_mock()
        vote = Mock()
        with TemporaryDirectory() as folder:
            self.assertEqual(intake.process(url, Path(folder), vote=vote), "incomplete")
        ask.assert_not_called()
        vote.assert_not_called()

    def test_unreviewed_media_stops_before_voting(self):
        for media in ({"photos": [1]}, {"videos": [{"url": "https://other.invalid/file.mp4"}]}):
            with self.assertRaises(video.MissingEvidence):
                video.post_videos(media)
        with TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "frame.jpg").write_bytes(b"jpeg")
            report = ("**Duration:** 00:02\n**Frames:** 1 selected\n**Transcript:** failed\n"
                      f"## Frames\n- `{root / 'frame.jpg'}` (t=00:00, reason=test)\n## Transcript\n")
            with self.assertRaises(video.MissingEvidence):
                video.parse_report(report, root)

    def test_no_additive_edits_for_existing_decisions(self):
        for kind in ("clarify", "verify", "narrow"):
            with self.assertRaises(ValueError):
                adoption.apply(dict(self.edit, kind=kind))

    def test_covered_and_research_preserve_evidence_without_a_write(self):
        before = {path: path.read_bytes() for path in handbook.bundle()}
        vote = Mock()
        for status in ("covered", "research", "skip"):
            with TemporaryDirectory() as folder:
                prepare = Mock(return_value={"status": status, "reason": "Same tradeoff."})
                self.assertEqual(intake.process("https://example.org/item", Path(folder), prepare, vote), status)
                receipt = json.loads(next(Path(folder).glob("*.json")).read_text())
                self.assertEqual(receipt["reason"], "Same tradeoff.")
                self.assertEqual({path: path.read_bytes() for path in handbook.bundle()}, before)
        vote.assert_not_called()

    def test_replacing_an_audit_field_updates_the_export(self):
        spot = adoption.locations()["02:inventory"]
        edit = dict(self.edit, target="02:inventory", operation="replace", kind="verify",
                    revision=spot.revision, current=spot.current)
        result = self.checked(edit)
        intake.apply_vote(result)
        self.assertEqual(result["status"], "applied")
        self.assertEqual(handbook.chapter_audits()["02"]["inspect"], edit["change"])
        self.assertIn("**Inventory.** " + edit["change"], handbook.read(spot.path))

    def test_duplicate_or_empty_audit_field_fails_book_check(self):
        path = self.spot.path
        original = handbook.read(path)
        field = next(line for line in original.splitlines() if line.startswith("**Inventory.** "))
        for invalid in ("**Inventory.** ", field + "\n" + field):
            path.write_text(original.replace(field, invalid), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "inventory field|single-line Audit"):
                handbook.check()

    def changed_rule(self):
        other = adoption.locations()["08:inventory"]
        follow = dict(target="08:inventory", kind="supersede", operation="replace",
                      revision=other.revision, current=other.current,
                      change="Compare the same task with one worker and two. Retain the approval boundary.")
        return dict(self.edit, kind="retire", operation="remove", change="", edits=[follow],
                    comparison=dict(before="Two workers caught both faults in 15 minutes.",
                                    after="One caught both in 10 minutes.",
                                    controls="Both stopped at the protected action and accepted the valid case."))

    @patch("tools.inbox.sources.read", return_value=("Recorded comparison", []))
    @patch("tools.inbox.arena.ask")
    def test_one_vote_round_can_retire_and_replace_across_chapters(self, ask, reader):
        edit = self.changed_rule()
        ask.return_value = edit
        # The reader cannot pick the prior text, a revision or a path.
        ask.return_value["edits"][0]["current"] = "Invented"
        proposal = intake.frame("https://example.org/simplify")
        self.assertNotEqual(proposal["edits"][0]["current"], "Invented")
        self.assertIn("# 7.", proposal["chapter"])
        self.assertIn("# 9.", proposal["chapter"])
        vote = Mock(return_value=dict(MAJORITY))
        with TemporaryDirectory() as folder:
            state = Path(folder)
            self.assertEqual(intake.process("https://example.org/simplify", state,
                                            lambda _: proposal, vote), "applied")
            receipt = json.loads(next(state.glob("*.json")).read_text(encoding="utf8"))
            self.assertEqual(receipt["proposal"]["comparison"], edit["comparison"])
        vote.assert_called_once()
        self.assertNotIn(self.spot.current, handbook.read(self.spot.path))
        self.assertEqual(handbook.chapter_audits()["08"]["inspect"], edit["edits"][0]["change"])
        sent = json.loads(self.editor.call_args_list[0].args[1].splitlines()[-1])
        self.assertEqual(sent["write"], {"08:inventory": edit["edits"][0]["change"]})

    def test_retirement_requires_a_comparison_and_cannot_remove_audit_fields(self):
        edit = self.changed_rule()
        invalid = [dict(edit, comparison={}), dict(edit, edits=[edit["edits"][0]] * 2)]
        for key in ("02:gaps", "ENG-M11"):
            spot = adoption.locations()[key]
            invalid.append(dict(edit, target=key, revision=spot.revision, current=spot.current))
        for proposal in invalid:
            with self.assertRaises(ValueError):
                adoption.apply(proposal)

    def test_related_changes_are_restored_on_a_failed_validation(self):
        edit = self.changed_rule()
        paths = [self.spot.path, adoption.locations()["08:inventory"].path]
        original = [path.read_bytes() for path in paths]
        with patch.object(handbook, "check", side_effect=ValueError("inconsistent")):
            with self.assertRaisesRegex(ValueError, "inconsistent"):
                adoption.apply(edit)
        self.assertEqual([path.read_bytes() for path in paths], original)
        paths[1].write_bytes(b"New evidence.\n\n" + original[1])
        with self.assertRaisesRegex(ValueError, "changed"):
            adoption.apply(edit)
        self.assertEqual(paths[0].read_bytes(), original[0])
        self.assertTrue(paths[1].read_bytes().startswith(b"New evidence.\n"))

    def test_interrupted_batch_recovers_without_another_vote(self):
        edit = self.changed_rule()
        first = self.spot.path
        second = adoption.locations()["08:inventory"].path
        original = first.read_bytes()
        save = adoption.write

        def interrupted(path, data):
            if path == second:
                raise KeyboardInterrupt()
            save(path, data)

        url = "https://example.org/interrupted"
        vote = Mock(return_value=dict(MAJORITY))
        with TemporaryDirectory() as folder:
            state = Path(folder)
            with patch.object(adoption, "write", interrupted), self.assertRaises(KeyboardInterrupt):
                intake.process(url, state, lambda _: edit, vote)
            self.assertNotEqual(first.read_bytes(), original)
            self.assertTrue((state / "pending").exists())
            second.write_bytes(second.read_bytes() + b"Later user edit")
            self.assertEqual(intake.process(url, state, lambda _: edit, vote), "unfinished")
            self.assertEqual(first.read_bytes(), original)
            self.assertTrue(second.read_bytes().endswith(b"Later user edit"))
            self.assertFalse((state / "pending").exists())
            self.assertEqual(json.loads(next(state.glob("*.json")).read_bytes())["status"], "incomplete")
        vote.assert_called_once()

    def test_private_inputs(self):
        for url in ("https://127.0.0.1/a", "https://someone:secret@example.com/",
                    "https://test.internal/a", "http://localhost", "https://example.org/?token=a"):
            with self.assertRaises(ValueError):
                intake.identity(url)
