"""Route synthetic evidence through real book checks in a disposable checkout."""
from hashlib import sha256
import json
from unittest.mock import Mock, patch

from tools import inbox, publication
from . import adoption, arena, recovery, replay, sources, video
from .test_intake import BookFixture, MAJORITY, example_audit

URL = "https://example.org/trial"
PLATFORM = "agent-platforms"
MEASUREMENT = "measurement-adoption"


class RoutingTests(BookFixture):
    def setUp(self):
        super().setUp()
        self.state = publication.ROOT / ".intake"
        self.vote = Mock(return_value=MAJORITY)
        for slug, prefix in [(PLATFORM, "plt"), (MEASUREMENT, "mea")]:
            book = publication.book_path(slug)
            book.mkdir()
            (book / "VERSION").write_text("0.1.0")
            (book / "CHANGES.md").touch()
            contents = ["## Chapters", ""]
            skill = publication.SKILL.parent.parent / ("audit-" + slug)
            skill.mkdir()
            (skill / "SKILL.md").write_text("Check " + slug)
            (skill / "references").mkdir()
            (skill / "references/assessment.md").write_text("Detailed assessment")
            for n in range(1, 5):
                href = f"0{n}%20Case.md"
                contents.append(f"| [{n}. Case]({href}) | [Follow the handoff]({href}#handoff) "
                                f"| [{prefix.upper()}-0{n}]({href}#audit) |")
                (book / f"0{n} Case.md").write_text(
                    f'<a id="{prefix}-0{n}"></a>\n\n## Handoff\n\nOne run moved hosts.\n\n'
                    + example_audit(f"{prefix.upper()}-0{n}"))
            (book / "00 Start here.md").write_text("\n".join(contents))

    def test_extending_one_handbook_keeps_intake_and_audits_in_sync(self):
        book = publication.book_path(PLATFORM)
        text = publication.read(book / "04 Case.md").replace("plt-04", "plt-05").replace("PLT-04", "PLT-05")
        (book / "05 Case.md").write_text(text, encoding="utf-8")
        self.assertIn("PLT-05", publication.book_audits(PLATFORM))
        self.assertIn("PLT-05:inventory", adoption.locations())
        self.assertEqual(len(publication.book_audits(MEASUREMENT)), 4)

    def test_moving_a_check_preserves_its_intake_key(self):
        book = publication.book_path(PLATFORM)
        first, second = book / "01 Case.md", book / "02 Case.md"
        one, two = publication.read(first), publication.read(second)
        first.write_text(two)
        second.write_text(one)
        self.assertEqual(adoption.locations()["PLT-01:inventory"].path, second)
        self.assertEqual(adoption.locations()["PLT-02:inventory"].path, first)

    def edit_for(self, key, change):
        spot = adoption.locations()[key]
        return dict(self.edit, target=key, current=spot.current, revision=spot.revision,
                    kind="verify", operation="replace", change=change)

    @patch.object(sources, "read", return_value=("A handoff counted twice.", []))
    def test_one_vote_per_decision_and_exact_destination(self, read):
        notes = [{"domain": PLATFORM, "reason": "A retry can move hosts."}]
        edit = dict(self.edit, target="MEA-01:inventory", kind="verify", operation="replace",
                    change="Follow a request across both hosts.", domain=MEASUREMENT, notes=notes)
        with patch.object(arena, "ask", return_value=edit) as ask:
            self.assertEqual(inbox.process(URL, self.state, vote=self.vote), "applied")
        ask.assert_called_once()
        self.assertIn("[PLT-01:inventory]", ask.call_args.args[1])
        self.assertIn("Check measurement-adoption", ask.call_args.args[1])
        self.vote.assert_called_once()
        proposal = self.vote.call_args.args[0]
        self.assertIn("PLT-01", proposal["other_books"][PLATFORM])
        self.assertIn("10", proposal["other_books"]["engineering"])
        self.assertEqual(publication.book_audits(MEASUREMENT)["MEA-01"]["inspect"], edit["change"])
        self.assertEqual(publication.book_audits(PLATFORM)["PLT-01"]["inspect"], "Read the log.")
        receipt = json.loads(next(self.state.glob("*.json")).read_bytes())
        self.assertEqual((receipt["domain"], receipt["version"], receipt["notes"]), (MEASUREMENT, "0.1.0", notes))

    def test_every_audit_paragraph_has_one_protected_target(self):
        spots = adoption.locations()
        expected = {}
        for slug in publication.BOOKS:
            for key, fields in publication.book_audits(slug).items():
                for name, alias in publication.AUDIT_FIELDS.items():
                    expected[key + ":" + name] = fields[alias]
            for key, fields in publication.procedures(slug).items():
                for name in ("trace", "flag", "keep", "fix"):
                    expected[key + ":" + name] = fields[name]
        self.assertEqual({k: v.current for k, v in spots.items() if v.prefix}, expected)
        edit = self.edit_for("CH-07.A:keep", "Keep a tested alternative.")
        self.assertEqual(spots[edit["target"]].path.name[:2], "03")
        for bad in [dict(edit, target="07:decision"), dict(edit, operation="after", kind="new"),
                    dict(edit, operation="replace", kind="new"), dict(edit, change="First.\n\nSecond."),
                    dict(edit, change="Keep both. **Fix.** Lost."),
                    dict(edit, operation="remove", kind="retire", change="",
                         comparison=dict(before="Two", after="One", controls="Unchanged"))]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                adoption.apply(bad)

    @patch.object(sources, "read", return_value=("Handoff trial.", []))
    def test_edit_one_procedure_and_keep_the_rest_of_the_audit(self, read):
        edit = self.edit_for("PLT-02.B:trace", "Find the terminal reply.")
        edit["difference"] = "MEA-03.A checks repeated writes."
        before = publication.procedures(PLATFORM)
        with patch.object(arena, "ask", return_value=edit) as ask:
            self.assertEqual(inbox.process(URL, self.state, vote=self.vote), "applied")
        self.assertIn("[PLT-02.B:trace] **Trace.** Find the reply.", ask.call_args.args[1])
        proposal = self.vote.call_args.args[0]
        self.assertEqual(proposal["related"]["PLT-02"]["inventory"], "Read the log.")
        self.assertEqual(proposal["cited_procedures"]["MEA-03.A"]["flag"], "Repeated writes.")
        before["PLT-02.B"]["trace"] = edit["change"]
        self.assertEqual(publication.procedures(PLATFORM), before)
        self.assertIn("**Trace.** " + edit["change"], publication.read(publication.book_path(PLATFORM) / "02 Case.md"))

    @patch.object(sources, "read", return_value=("Evidence about a handoff.", []))
    def test_large_prompts_preserve_full_chapters_and_reject_unseen_targets(self, read):
        edit = self.edit_for("PLT-02.B:trace", "Find the terminal reply.")
        seen = []

        def select(name, prompt, **kwargs):
            self.assertLessEqual(len(prompt.encode("utf8")), arena.TEXT_BUDGET)
            self.assertIn("Evidence about a handoff.", prompt)
            if "Find relevant chapters" in prompt:
                keys = [line.removeprefix("Document key ") for line in prompt.splitlines()
                        if line.startswith("Document key ")]
                seen.extend(keys)
                return {"chapters": [k for k in keys if k == "agent-platforms/02 Case.md"]}
            self.assertIn("**Fix.** Read the queue.", prompt)
            self.assertNotIn("[MEA-01:inventory]", prompt)
            return edit

        with patch.object(arena, "TEXT_BUDGET", 190_000), patch.object(arena, "ask", side_effect=select):
            self.assertEqual(inbox.frame(URL)["target"], edit["target"])
            self.assertCountEqual(seen, [f"{slug}/{p.name}" for slug in publication.BOOKS
                                        for p in publication.book_path(slug).glob("[0-9][0-9] *.md")])
            edit["target"] = "MEA-01:inventory"
            with self.assertRaisesRegex(ValueError, "Unknown handbook paragraph"):
                inbox.frame(URL)
        with patch.object(arena, "TEXT_BUDGET", 190_000), patch.object(arena, "ask", return_value={}):
            with self.assertRaises(video.MissingEvidence):
                inbox.frame(URL)

    def test_overflow_prioritizes_whole_chapters_across_batches_with_the_same_evidence(self):
        images = [b"photo"]
        evidence = "A request moved hosts."
        prompt = evidence + " instructions" * 180
        documents = {k: f"\nDocument key {k}\n## Check {k}\n" + "é" * size + "\nEnd.\n"
                     for k, size in [("first", 2250), ("other", 900), ("late", 2250)]}
        seen = []

        def reader(name, request, **options):
            self.assertLessEqual(len(request.encode()), arena.budget(images))
            self.assertEqual(options["images"], images)
            self.assertIn(evidence, request)
            if "Find relevant chapters" in request:
                keys = [k for k, text in documents.items() if text in request]
                seen.extend(keys)
                return dict(chapters=keys, finding="Look at the original request.")
            for k in documents:
                self.assertIn("Check " + k, request)
            self.assertIn("Look at the original request.", request)
            return dict(chapters=["late", "first", "other"])

        with patch.object(arena, "TEXT_BUDGET", 18_000), patch.object(arena, "ask", side_effect=reader):
            selected = inbox.reading_material(documents, prompt, evidence, images)
            self.assertEqual(seen, list(documents))
            self.assertEqual(selected, {k: documents[k] for k in ["late", "other"]})
            self.assertLessEqual(len((prompt + "".join(selected.values())).encode()) + 2048,
                                 arena.budget(images))

    def test_overflow_cannot_invent_a_chapter_or_silently_ignore_all_matches(self):
        docs = {"one": "a" * 6000, "two": "b" * 6000}
        for bad in [[], ["missing"], ["one", "missing"], "one"]:
            replies = [dict(chapters=["one"]), dict(chapters=["two"]), dict(chapters=bad)]
            with self.subTest(bad=bad), patch.object(arena, "TEXT_BUDGET", 12_000), \
                    patch.object(arena, "ask", side_effect=replies), \
                    self.assertRaisesRegex(video.MissingEvidence, "chapter keys"):
                inbox.reading_material(docs, "prompt", "evidence", [])

    def test_reject_cross_book_dependency_and_mismatched_domain_before_vote(self):
        edit = self.edit_for("PLT-01:inventory", "Check the acting account.")
        other = self.edit_for("MEA-01:inventory", "Count one request.")
        mixed = dict(edit, kind="supersede", edits=[dict(other, kind="supersede")],
                     comparison=dict(before="Two", after="One", controls="Same request"))
        for bad in [mixed, dict(edit, domain=MEASUREMENT), dict(edit, change=edit["current"]),
                    dict(edit, target="../01 Case.md")]:
            self.assertEqual(inbox.review(URL, lambda _: bad, self.vote)["status"], "incomplete")
        self.vote.assert_not_called()

    def test_replay_recovers_same_filenames_and_reuses_votes(self):
        edits = [self.edit_for("PLT-01:inventory", "Check the acting account."),
                 self.edit_for("MEA-01:inventory", "Count one request.")]
        reader = Mock(side_effect=edits)
        urls = replay.indexed()[:2]
        paths = [adoption.locations()[edit["target"]].path for edit in edits]
        before = [path.read_bytes() for path in paths]
        def crash(path, data):
            recovery.write(path, data)
            if path == paths[1]:
                raise KeyboardInterrupt
        with patch.object(adoption, "write", side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):
                replay.run(urls, self.state, reader, self.vote)
        with recovery.writer(self.state):
            self.assertEqual([path.read_bytes() for path in paths], before)
        self.assertEqual(replay.run(urls, self.state, reader, self.vote), {"applied": 2})
        self.assertEqual(self.vote.call_count, 2)
        for path, edit in zip(paths, edits):
            self.assertIn(edit["change"], publication.read(path))

    def test_legacy_journal_restores_only_engineering(self):
        self.state.mkdir()
        receipt = self.state / (inbox.identity(URL) + ".json")
        inbox.save(receipt, dict(status="started", url=URL))
        path = next(publication.BOOK.glob("01 *.md"))
        other = (publication.book_path(PLATFORM) / "01 Case.md").rename(publication.book_path(PLATFORM) / path.name)
        original = path.read_bytes()
        for dest in (path, other):
            dest.write_bytes(b"Interrupted")
        files = {path.name: [original.decode(), sha256(b"Interrupted").hexdigest()]}
        inbox.save(self.state / "pending", dict(receipt=receipt.name, files=files))
        with recovery.writer(self.state):
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(other.read_bytes(), b"Interrupted")

    def test_another_book_changes_during_review_or_after_replay(self):
        path = publication.book_path(PLATFORM) / "01 Case.md"
        def changed(_):
            path.write_bytes(b"An inherited grant.\n\n" + path.read_bytes())
            return MAJORITY
        self.assertEqual(inbox.process(URL, self.state, lambda _: self.edit, changed), "incomplete")
        self.assertNotIn(self.edit["change"], publication.read(self.spot.path))
        reader = Mock(return_value={"status": "covered"})
        urls = replay.indexed()[:1]
        replay.run(urls, self.state, reader, self.vote)
        changed(None)
        replay.run(urls, self.state, reader, self.vote)
        self.assertEqual(reader.call_count, 2)

    @patch.object(sources, "read", return_value=("Agent appeal trial.", []))
    def test_research_is_discoverable_and_only_revisited_explicitly(self, read):
        answer = dict(self.edit, domain="appeals", reason="Who can reverse an agent decision?")
        with patch.object(arena, "ask", return_value=answer) as ask:
            self.assertEqual(inbox.process(URL, self.state, vote=self.vote), "research")
        ask.assert_called_once()
        self.assertEqual(inbox.process(URL, self.state, retry=True), "duplicate")
        with patch.object(inbox, "STATE", self.state), patch("sys.argv", ["intake", "--research"]), \
                patch("builtins.print") as output:
            inbox.main()
            self.assertIn("appeals", str(output.call_args))
            self.assertIn(answer["reason"], str(output.call_args))
        with patch.object(inbox, "STATE", self.state), patch("sys.argv", ["intake", "--research", URL]), \
                patch.object(inbox, "INBOX", publication.ROOT / "drops"), \
                patch.object(arena, "ask", return_value={"status": "covered"}) as ask:
            inbox.main()
            ask.assert_called_once()
        self.assertFalse(inbox.research(self.state))
        self.vote.assert_not_called()

    def test_revisit_one_indexed_research_item_leaves_other_sources_alone(self):
        urls = replay.indexed()[:2]
        reader = Mock(return_value={"status": "research", "domain": PLATFORM, "reason": "Missing control."})
        replay.run(urls, self.state, reader, self.vote)
        with patch.object(inbox, "STATE", self.state), patch("sys.argv", ["intake", "--research", urls[0]]), \
                patch.object(inbox, "frame", return_value={"status": "skip"}) as frame:
            inbox.main()
            frame.assert_called_once_with(urls[0])
        self.assertEqual(list(inbox.research(self.state)), [inbox.identity(urls[1])])
        self.vote.assert_not_called()

    def test_mixed_article_media_reaches_the_review_together(self):
        post = dict(url="https://x.com/i/status/1", text="Observed a failed handoff.", videos=["v"], photos=["p"])
        with patch.object(inbox, "public_post", return_value=[post]), \
                patch.object(video, "watch", return_value=({"times": ["00:01"]}, [b"frame"])), \
                patch.object(sources, "photo", return_value=b"figure"), patch.object(arena, "ask", return_value=self.edit):
            proposal = inbox.frame(post["url"])
        self.assertEqual(proposal["_images"], [b"frame", b"figure"])
        self.assertEqual(proposal["source_text"][0]["text"], post["text"])
        self.assertEqual(arena.frame_times(proposal), {"00:01", "photo 1"})
