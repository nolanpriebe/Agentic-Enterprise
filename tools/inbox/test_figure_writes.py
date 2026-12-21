"""Exercise the approved diagram write and recovery on disposable handbooks."""
import json
from unittest.mock import Mock, patch
from zipfile import ZipFile

from tools import inbox, publication
from . import adoption, diagrams, recovery, replay, routing
from .test_intake import BookFixture, MAJORITY, YES


class FigureWrites(BookFixture):
    def setUp(self):
        super().setUp()
        self.url = "https://example.org/retry"
        self.state = publication.ROOT / "state"
        self.state.mkdir()
        self.receipt = self.state / (inbox.identity(self.url) + ".json")
        self.pending = self.state / "pending"
        self.original = self.spot.path.read_bytes()
        diagram = dict(kind="branches", title="Retry after a lost reply",
                       alt="A match allows reuse while a pending request blocks a retry.",
                       why="The fork shows why two timeouts require opposite actions.",
                       source_label="Retry trial", scope="One lost reply", source_url=self.url,
                       rows=[["Match", "Reuse", "One issue"], ["Still pending", "Wait", "No duplicate"]])
        self.fig = diagrams.build(diagram)
        self.path = self.spot.path.parent / "figures" / self.fig.name
        self.draft = dict(self.edit, diagram=diagram, figure_hash=diagrams.digest(self.fig),
                          change="Follow the branch for the tracker result before retrying a timed out request.")

    def test_exact_majority_write_and_isolated_zip(self):
        before = routing.revision()
        result = dict(votes={"astra": YES}, proposal=self.draft)
        inbox.apply_vote(result)
        self.assertFalse(self.path.exists())
        self.assertEqual(self.spot.path.read_bytes(), self.original)
        vote = Mock(return_value=MAJORITY)
        self.assertEqual(inbox.process(self.url, self.state, lambda _: self.draft, vote), "applied")
        self.assertEqual(json.loads(self.receipt.read_bytes())["proposal"], self.draft)
        self.assertEqual(vote.call_args.args[0]["figure_markdown"], self.fig.markdown)
        self.assertNotEqual(routing.revision(), before)
        text = self.spot.current + "\n\n" + self.draft["change"] + "\n\n" + self.fig.markdown
        self.assertEqual(publication.read(self.spot.path),
                         self.original.decode().replace("\r\n", "\n").replace(self.spot.current, text, 1))
        self.assertFalse(any(s.current in self.fig.markdown for s in adoption.locations().values()))
        archive = self.state / "book.zip"
        publication.pack(archive)
        root = self.state / "portable"
        with ZipFile(archive) as package:
            package.extractall(root)
        paths = {key: root / getattr(publication, key).relative_to(publication.ROOT)
                 for key in ("BOOK", "SKILL", "RESEARCH")}
        with patch.multiple(publication, ROOT=root, **paths):
            publication.check("engineering")
            self.assertEqual((publication.BOOK / "figures" / self.fig.name).read_bytes(), self.fig.svg)
            self.assertIn(text, publication.read(publication.BOOK / self.spot.path.name))

    def test_later_edits_keep_explanation_and_figure_together(self):
        adoption.apply(self.draft)
        def edit_at(paragraph, change, **fields):
            key, spot = next((k, s) for k, s in adoption.locations().items() if s.current == paragraph)
            return dict(self.edit, target=key, revision=spot.revision, current=paragraph, change=change, **fields)

        lead = self.draft["change"]
        after = edit_at(lead, "Check a separate input.")
        replacement = edit_at(lead, "Read the tracker result before retrying.", operation="replace", kind="clarify")
        retire = edit_at(lead, "", operation="remove", kind="retire",
                         comparison=dict(before="Two", after="One", controls="Same request"))
        for unsafe in (retire, dict(self.draft, **replacement)):
            with self.assertRaises(ValueError):
                adoption.reviewed_edits(unsafe)
        block = "\n\n" + self.fig.markdown + "\n\n"
        self.assertEqual(adoption.preview(after)[after["target"]], lead + block + after["change"])
        self.assertEqual(adoption.preview(replacement)[replacement["target"]],
                         replacement["change"] + "\n\n" + self.fig.markdown)
        adoption.apply(after)
        self.assertIn(lead + block + after["change"], publication.read(self.spot.path))
        adjacent = edit_at(after["change"], "Inspect the other input.", operation="replace", kind="verify")
        replacement["revision"] = adjacent["revision"]
        adoption.apply_all([replacement, adjacent], None, None)
        self.assertIn(replacement["change"] + block + adjacent["change"], publication.read(self.spot.path))

    def test_racing_creation_is_never_replaced_or_rolled_back(self):
        inbox.save(self.receipt, dict(status="started"))
        def race(*args):
            journal(*args)
            self.path.write_bytes(self.fig.svg)
        journal = recovery.journal
        with patch.object(recovery, "journal", side_effect=race), self.assertRaises(FileExistsError):
            adoption.apply(self.draft, self.pending, self.receipt)
        recovery.recover(self.pending)
        self.assertEqual(self.spot.path.read_bytes(), self.original)
        self.assertEqual(self.path.read_bytes(), self.fig.svg)

    def test_invalid_target_or_changed_digest_stops_before_vote_and_write(self):
        invalid = [dict(self.draft, figure_hash=None),
                   dict(self.draft, diagram=dict(self.draft["diagram"], scope="Changed scope")),
                   dict(self.edit, figure_hash=self.draft["figure_hash"])]
        for key in ("02:inventory", "CH-02.A:flag", "ENG-M11"):
            spot = adoption.locations()[key]
            invalid.append(dict(self.draft, target=key, current=spot.current, revision=spot.revision,
                                operation="replace" if spot.prefix else "after"))
        comparison = dict(before="Two", after="One", controls="Same case")
        invalid.append(dict(self.draft, kind="retire", operation="remove", change="", comparison=comparison))
        invalid.append(dict(self.draft, kind="supersede", operation="replace",
                            comparison=comparison, edits=[self.edit]))
        vote = Mock()
        for draft in invalid:
            self.assertEqual(inbox.review(self.url, lambda _: draft, vote)["status"], "incomplete")
            with self.assertRaises(ValueError):
                adoption.apply(draft)
        vote.assert_not_called()
        self.assertEqual(self.spot.path.read_bytes(), self.original)
        self.assertFalse(self.path.exists())

    def test_conflicts_include_captions_and_prose_only_alternatives(self):
        changed = dict(self.draft["diagram"], scope="Two lost replies")
        other = dict(self.draft, diagram=changed, figure_hash=diagrams.digest(diagrams.build(changed)))
        for rival in (other, dict(self.edit, change=self.draft["change"])):
            items = [self.checked(p) for p in (self.draft, rival)]
            self.assertEqual(replay.compatible(items), [])
            self.assertEqual([i["status"] for i in items], ["conflict", "conflict"])
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                adoption.apply_all([self.draft, rival], None, None)
        self.assertFalse(self.path.exists())
        replacement = dict(self.draft, operation="replace", kind="verify")
        adoption.apply_all([replacement, replacement], None, None)
        text = publication.read(self.spot.path)
        self.assertNotIn(self.spot.current, text)
        self.assertEqual(text.count(self.fig.markdown), 1)
        self.assertEqual(self.path.read_bytes(), self.fig.svg)

    def test_check_failure_restores_chapter_and_only_removes_new_files(self):
        for existing in (False, True):
            if existing:
                self.path.write_bytes(self.fig.svg)
            with patch.object(publication, "check", side_effect=ValueError("broken")):
                with self.assertRaisesRegex(ValueError, "broken"):
                    adoption.apply(self.draft)
            self.assertEqual(self.path.exists(), existing)
            self.assertEqual(self.spot.path.read_bytes(), self.original)
        self.path.write_bytes(b"Unrelated file")
        with self.assertRaises(ValueError):
            adoption.apply(self.draft)
        self.assertEqual(self.path.read_bytes(), b"Unrelated file")
        self.assertEqual(self.spot.path.read_bytes(), self.original)

    def interrupt(self):
        inbox.save(self.receipt, dict(status="started"))
        with patch.object(publication, "check", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                adoption.apply(self.draft, self.pending, self.receipt)
        self.assertEqual(self.path.read_bytes(), self.fig.svg)
        self.assertNotEqual(self.spot.path.read_bytes(), self.original)

    def test_recovery_preserves_changed_or_replaced_files(self):
        for case in ("original", "changed", "replaced"):
            self.interrupt()
            if case == "changed":
                self.path.write_bytes(b"User change")
            if case == "replaced":
                self.path.rename(self.state / "old.svg")
                self.path.write_bytes(self.fig.svg)
            with recovery.writer(self.state):
                self.assertEqual(self.spot.path.read_bytes(), self.original)
                self.assertEqual(json.loads(self.receipt.read_bytes())["status"], "incomplete")
                self.assertFalse(self.pending.exists())
                if case != "original":
                    self.assertEqual(self.path.read_bytes(), b"User change" if case == "changed" else self.fig.svg)
                    self.path.unlink()
                else:
                    self.assertFalse(self.path.exists())

    def test_recovery_rejects_relocated_figures(self):
        self.interrupt()
        saved = json.loads(self.pending.read_bytes())
        stamp, = saved["figures"].values()
        for name in ("../" + self.fig.name, "unrelated.svg", "other/" + self.fig.name):
            inbox.save(self.pending, dict(saved, figures={"engineering/figures/" + name: stamp}))
            with self.assertRaises(ValueError):
                recovery.recover(self.pending)
            self.assertEqual(self.path.read_bytes(), self.fig.svg)

    def test_replay_rechecks_the_rendered_digest_before_reusing_votes(self):
        result = inbox.review(self.url, lambda _: self.draft, Mock(return_value=MAJORITY))
        self.assertIn(self.url, replay.resumable([result]))
        result["proposal"]["diagram"]["title"] = "Different title"
        self.assertFalse(replay.resumable([result]))
