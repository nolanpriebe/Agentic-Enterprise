from concurrent.futures import ThreadPoolExecutor
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest
from unittest.mock import Mock, patch

from tools import adoption, arena, handbook, intake, video

EXAMPLE = {"kind": "new", "difference": "A scheduled caller bypassed the check.",
           "target": "ENG-M11", "operation": "after", "current": "Folder boundaries",
           "change": "Check scheduled callers too.", "evidence": "A second job disagreed.",
           "test": "Replay the eligibility boundary at exactly 100."}


MAJORITY = {"votes": {"astra": {"vote": "yes"}, "neon": {"vote": "no"}, "fable": {"vote": "yes"}}}


class IntakeTests(unittest.TestCase):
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
        book.start()
        self.addCleanup(book.stop)
        self.target, self.spot = next((key, spot) for key, spot in adoption.locations().items()
                                      if key.startswith("10:") and key[3:].isdigit())
        self.edit = dict(EXAMPLE, target=self.target, current=self.spot.current, revision=self.spot.revision)

    def test_two_votes_write_exact_replacement_and_one_cannot(self):
        before = handbook.read(self.spot.path)
        result = {"votes": {"astra": {"vote": "yes"}, "critic": {"vote": "yes"}},
                  "proposal": dict(self.edit, operation="replace")}
        intake.apply_vote(result)
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(handbook.read(self.spot.path), before)
        result.update(MAJORITY)
        intake.apply_vote(result)
        self.assertEqual(result["status"], "applied")
        self.assertEqual(handbook.read(self.spot.path),
                         before.replace(self.spot.current, self.edit["change"], 1))

    def test_failed_check_rolls_back_and_stale_vote_preserves_other_work(self):
        before = self.spot.path.read_bytes()
        result = dict(MAJORITY, proposal=self.edit)
        with patch.object(handbook, "check", side_effect=ValueError("broken link")):
            intake.apply_vote(result)
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(self.spot.path.read_bytes(), before)
        changed = before + b"Additional edit.\n"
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
            if "Independent read-only critic" in brief:
                self.assertEqual(name, "neon")
                return {"note": "Disagree"}
            self.assertNotIn(name, prompts)
            prompts[name] = brief
            barrier.wait(timeout=5)
            return {"vote": "no" if name == "fable" else "yes", "reason": "scope"}

        self.assertEqual(arena.compare(EXAMPLE, run)["status"], "accepted")
        self.assertEqual(set(prompts), {"astra", "neon", "fable"})
        self.assertEqual(len(set(prompts.values())), 1)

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
            with ThreadPoolExecutor(2) as workers:
                outcomes = list(workers.map(lambda url: intake.process(url, state, prepare, vote), urls))
            self.assertCountEqual(outcomes, ["applied", "duplicate"])
            self.assertEqual(intake.process(urls[0], state, prepare, vote), "duplicate")
            self.assertEqual(json.loads(next(state.glob("*.json")).read_text(encoding="utf8"))["proposal"], self.edit)
            self.assertEqual(handbook.read(self.spot.path).count(self.edit["change"]), 1)
        prepare.assert_called_once()
        vote.assert_called_once_with(self.edit)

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

    @patch("tools.intake.urlopen")
    @patch("tools.arena.ask")
    def test_post_reader_includes_quoted_source(self, ask, fetch):
        tweet = {"id": "123", "text": "Comment", "quote": {
            "id": "456", "text": "Original evidence"}}
        fetch.return_value.__enter__.return_value.read.return_value = json.dumps({"tweet": tweet})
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
        fetch.assert_called_once_with("https://api.fxtwitter.com/i/status/123", timeout=15)
        prompt = ask.call_args.args[1]
        self.assertIn("Original evidence", prompt)
        self.assertNotIn("media_not_reviewed", prompt)
        self.assertNotIn("s=tracking", prompt)
        self.assertFalse(ask.call_args.kwargs["search"])

    @patch("tools.intake.urlopen")
    def test_post_reader_rejects_wrong_id_and_handles_outages(self, fetch):
        url = "https://twitter.com/user/status/123"
        fetch.return_value.__enter__.return_value.read.return_value = '{"tweet":{"id":"124","text":"wrong"}}'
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

    @patch("tools.intake.urlopen")
    @patch("tools.video.watch")
    @patch("tools.arena.ask")
    def test_quoted_video_reaches_reader_and_all_voters(self, ask, watch, fetch):
        url = "https://x.com/user/status/123"
        clip = "https://video.twimg.com/example.mp4"
        tweet = {"id": "123", "text": "Comment", "quote": {"id": "456", "text": "",
                 "media": {"videos": [{"url": clip}]}}}
        fetch.return_value.__enter__.return_value.read.return_value = json.dumps({"tweet": tweet})
        watch.return_value = ({"times": ["00:01"], "transcript": "Practitioner describes a trial"}, [b"jpeg"])
        ask.return_value = EXAMPLE
        proposal = intake.frame(url)
        watch.assert_called_once_with(clip)
        self.assertIn("Practitioner describes", ask.call_args.args[1])
        self.assertEqual(ask.call_args.kwargs["images"], [b"jpeg"])

        def reviewer(name, brief, images=None):
            if "Independent read-only critic" in brief:
                return {"note": "Optional practice"}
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
            with self.assertRaises(video.MissingEvidence):
                arena.stream_answer("neon", '{"event":"result","result":{"status":"SUCCESS","response":"ok"}}', root)

    def test_no_additive_edits_for_existing_decisions(self):
        for kind in ("clarify", "verify", "narrow"):
            with self.assertRaises(ValueError):
                adoption.apply(dict(self.edit, kind=kind))

    def test_covered_and_research_preserve_evidence_without_a_write(self):
        vote = Mock()
        for status in ("covered", "research", "skip"):
            with TemporaryDirectory() as folder:
                prepare = Mock(return_value={"status": status, "reason": "Same tradeoff."})
                self.assertEqual(intake.process("https://example.org/item", Path(folder), prepare, vote), status)
                receipt = json.loads(next(Path(folder).glob("*.json")).read_text())
                self.assertEqual(receipt["reason"], "Same tradeoff.")
        vote.assert_not_called()

    def test_replacing_an_audit_field_updates_the_export(self):
        spot = adoption.locations()["02:inspect"]
        edit = dict(self.edit, target="02:inspect", operation="replace", kind="verify",
                    revision=spot.revision, current=spot.current)
        result = dict(MAJORITY, proposal=edit)
        intake.apply_vote(result)
        self.assertEqual(result["status"], "applied")
        self.assertEqual(handbook.chapter_audits()["02"]["inspect"], edit["change"])
        self.assertIn("**Inspect.** " + edit["change"], handbook.read(spot.path))

    def test_duplicate_or_empty_audit_field_fails_book_check(self):
        path = self.spot.path
        original = handbook.read(path)
        field = next(line for line in original.splitlines() if line.startswith("**Inspect.** "))
        for invalid in ("**Inspect.** ", field + "\n" + field):
            path.write_text(original.replace(field, invalid), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "one inspect field"):
                handbook.check()

    def test_private_inputs(self):
        for url in ("https://127.0.0.1/a", "https://someone:secret@example.com/",
                    "https://test.internal/a", "http://localhost", "https://example.org/?token=a"):
            with self.assertRaises(ValueError):
                intake.identity(url)
