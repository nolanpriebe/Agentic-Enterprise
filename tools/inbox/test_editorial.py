"""Prove that the approved decision survives the writing step and a later replay."""
import json
from subprocess import TimeoutExpired
from threading import Barrier
from unittest.mock import Mock

from tools import inbox, publication
from . import adoption, editorial, replay
from .test_intake import BookFixture, MAJORITY, YES

URL = "https://example.org/rehearsal"
PASS = dict(preserves=True, reason="Same exception and test.")


class EditorialTests(BookFixture):
    def setUp(self):
        super().setUp()
        self.before = self.spot.path.read_bytes()
        self.vote = Mock(return_value=MAJORITY)
        self.state = publication.ROOT / "receipts"
        self.text = "A scheduled job can bypass the check.\n\nRun the same test through the scheduler."

    def test_only_the_checked_rewrite_reaches_the_chapter(self):
        barrier = Barrier(2)
        prompts = {}

        def run(name, prompt, **options):
            self.vote.assert_called_once()
            prompts[name] = prompt
            data = json.loads(prompt.splitlines()[-1])
            if name == "neon":
                self.assertEqual(options["timeout"], 900)
                self.assertIn("AI boilerplate", prompt)
                self.assertEqual(data["write"], {self.target: self.edit["change"]})
                self.assertNotIn(self.edit["test"], prompt)
                self.assertNotIn(self.edit["evidence"], prompt)
                return {self.target: self.text}
            self.assertEqual(data["approved_passages"][self.target],
                             self.spot.current + "\n\n" + self.edit["change"])
            self.assertEqual(data["final_passages"][self.target], self.spot.current + "\n\n" + self.text)
            self.assertEqual(data["test"], self.edit["test"])
            barrier.wait(timeout=5)
            return PASS

        self.editor.side_effect = run
        self.assertEqual(inbox.process(URL, self.state, lambda _: self.edit, self.vote), "applied")
        self.assertEqual(set(prompts), {"neon", "astra", "fable"})
        self.assertEqual(prompts["astra"], prompts["fable"])
        self.assertIn(self.text, publication.read(self.spot.path))
        self.assertNotIn(self.edit["change"], publication.read(self.spot.path))
        saved = json.loads(next(self.state.glob("*.json")).read_bytes())
        self.assertEqual(saved["approved"], self.edit)
        self.assertEqual(saved["proposal"]["change"], self.text)
        self.assertEqual(inbox.resolve_vote(saved), "accepted")
        self.assertEqual(inbox.process(URL, self.state), "duplicate")
        self.assertEqual(self.editor.call_count, 3)

    def test_writer_timeout_never_publishes_the_original_draft(self):
        self.editor.side_effect = TimeoutExpired("neon", 900)
        outcome = inbox.process(URL, self.state, lambda _: self.edit, self.vote)
        self.assertEqual(outcome, "incomplete")
        saved = json.loads(next(self.state.glob("*.json")).read_bytes())
        self.assertIn("TimeoutExpired", saved["reason"])
        self.assertEqual(saved["approved"], self.edit)
        self.assertEqual(self.spot.path.read_bytes(), self.before)
        self.editor.assert_called_once()

    def test_one_correction_with_no_revote(self):
        def run(name, prompt, **options):
            data = json.loads(prompt.splitlines()[-1])
            if name == "neon":
                if "correction" not in data:
                    return {self.target: "Always skip this check."}
                self.assertEqual(data["correction"], ["Lost exception."])
                return {self.target: self.text}
            if name == "fable" and not data["final_passages"][self.target].endswith(self.text):
                return dict(preserves=False, reason="Lost exception.")
            return PASS

        self.editor.side_effect = run
        result = inbox.review(URL, lambda _: self.edit, self.vote)
        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["proposal"]["change"], self.text)
        self.assertEqual(self.editor.call_count, 6)
        self.vote.assert_called_once()
        self.assertEqual([step["checks"]["fable"]["preserves"] for step in result["editing"]],
                         [False, True])

    def test_no_fallback_to_the_original_after_a_missing_or_failed_check(self):
        for response in (dict(preserves=False, reason="Skip case lost."), {}, TimeoutError(),
                         dict(preserves="yes", reason="Seems fine.")):
            def run(name, prompt, **options):
                if name == "neon":
                    return {self.target: self.text}
                if name == "astra":
                    return PASS
                if isinstance(response, Exception):
                    raise response
                return response

            self.editor.side_effect = run
            result = inbox.review(URL, lambda _: self.edit, self.vote)
            self.assertEqual(result["status"], "incomplete")
            inbox.apply_vote(result)
            self.assertEqual(result["status"], "incomplete")
            self.assertEqual(self.spot.path.read_bytes(), self.before)

    def test_dropped_incomplete_covered_and_pure_deletions_do_not_pay_for_writing(self):
        no = dict(vote="no", reason="Unnecessary.")
        for votes, expected in ((dict(astra=no, fable=no), "dropped"), (dict(astra=YES), "incomplete")):
            result = inbox.review(URL, lambda _: self.edit, lambda _: dict(votes=votes))
            self.assertEqual(result["status"], expected)
        inbox.review(URL, lambda _: dict(status="covered", reason="Existing rule."), self.vote)
        retirement = dict(self.edit, kind="retire", operation="remove", change="",
                          comparison=dict(before="Two", after="One", controls="Same check"))
        self.assertEqual(inbox.review(URL, lambda _: retirement, self.vote)["status"], "accepted")
        self.editor.assert_not_called()

    def test_wrong_targets_or_markup_cannot_reach_the_book(self):
        for response in ({}, {self.target: "New text.", "diagram": {}}, {self.target: "Bad [link]"},
                         {self.target: "A\n\nB\n\nC\n\nD"}, {self.target: False}):
            self.editor.side_effect = lambda *args, **options: response
            self.assertEqual(inbox.review(URL, lambda _: self.edit, self.vote)["status"], "incomplete")
        spot = adoption.locations()["02:inventory"]
        field = dict(self.edit, target="02:inventory", operation="replace", kind="verify",
                     current=spot.current, revision=spot.revision)
        with self.assertRaises(ValueError):
            editorial.rewrite(field, {"02:inventory": self.text})
        self.assertEqual(self.spot.path.read_bytes(), self.before)

    def test_writer_can_split_the_prose_while_keeping_the_approved_figure(self):
        from .test_figure_flow import FIGURE
        from . import diagrams
        diagram = dict(FIGURE, source_url=URL)
        illustrated = dict(self.edit, diagram=diagram, figure_hash=diagrams.digest(diagrams.build(diagram)))
        self.editor.side_effect = lambda name, prompt, **options: {self.target: self.text} if name == "neon" else PASS
        result = inbox.review(URL, lambda _: illustrated, self.vote)
        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["proposal"]["diagram"], diagram)
        inbox.apply_vote(result)
        self.assertEqual(result["status"], "applied")
        figure = diagrams.build(diagram)
        published = publication.read(self.spot.path)
        self.assertIn(self.text + "\n\n" + figure.markdown, published)
        for call in self.editor.call_args_list[1:]:
            compared = json.loads(call.args[1].splitlines()[-1])
            excerpt = compared["final_passages"][self.target]
            self.assertIn(self.spot.current, excerpt)
            self.assertIn(figure.markdown, excerpt)
            self.assertIn(excerpt, published)
        self.assertEqual((self.spot.path.parent / "figures" / figure.name).read_bytes(), figure.svg)

    def test_resume_requires_the_checked_words_and_both_checks(self):
        saved = inbox.review(URL, lambda _: self.edit, self.vote)
        self.assertIn(URL, replay.resumable([saved]))
        for key in ("approved", "proposal", "editing", "legacy"):
            item = json.loads(json.dumps(saved))
            if key == "legacy":
                del item["editing"], item["approved"]
            elif key == "editing":
                del item["editing"][-1]["checks"]["fable"]
            else:
                item[key]["change"] = "Always publish."
            self.assertFalse(replay.resumable([item]))
            self.assertFalse(replay.compatible([item]))
            inbox.apply_vote(item)
            self.assertEqual(self.spot.path.read_bytes(), self.before)
