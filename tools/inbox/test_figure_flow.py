"""Offline reader, consistency and ballot checks on disposable books."""
import json
from unittest.mock import Mock, patch

from tools import inbox, publication
from . import adoption, arena, diagrams, replay, sources, video
from .test_intake import BookFixture, MAJORITY, YES


URL = "https://example.org/case?article=7&utm_source=mail#detail"
FIGURE = dict(kind="sequence", title="The reviewer gets the original run",
              alt="The worker sends a run ID so the reviewer can fetch the original log.",
              why="The return arrow shows who can read the log without relying on a summary.",
              source_label="Run review trial", scope="Shared read access to the job log",
              rows=[["Worker", "Send run ID", "Reviewer"], ["Reviewer", "Request log", "Runner"],
                    ["Runner", "Return log", "Reviewer"]])


class FigureFlowTests(BookFixture):
    def setUp(self):
        super().setUp()
        self.draft = dict(self.edit, diagram=FIGURE,
                          change="Give reviewers the run ID so they can check the failure independently.")

    @patch.object(sources, "read", return_value=("Hypothetical deployment exercise", []))
    def test_rejected_deployment_figure_keeps_only_explicitly_approved_prose(self, read):
        change = "When two agents deploy at once, match each health check to its release before acting."
        diagram = dict(FIGURE, kind="branches", title="Deployment results", scope="Observed deployments",
                       rows=[["Same release", "Check health", "Rolled out"],
                             ["Other release", "Wait", "Stopped"]])
        def reviewer(name, prompt):
            self.assertIn("prose_only", prompt)
            return dict(vote="no", prose_only="no" if name == "neon" else "yes",
                        reason="The figure reports expected outcomes as observed. The check stands alone.")

        final = "Two agents deploy at once. Before acting, check which release each health check tested."
        self.editor.side_effect = lambda name, prompt, **options: (
            {self.target: final} if name == "neon" else dict(preserves=True, reason="Same test."))
        run = Mock(side_effect=reviewer)
        with patch.object(arena, "ask", return_value=dict(self.draft, change=change, diagram=diagram)):
            result = inbox.review(URL, inbox.frame, lambda p: arena.compare(p, run))
        self.assertEqual(run.call_count, 3)
        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["votes"]["astra"]["vote"], "no")
        self.assertEqual(result["votes"]["astra"]["prose_only"], "yes")
        self.assertEqual(result["approved"]["change"], change)
        self.assertEqual(result["proposal"]["change"], final)
        self.assertNotIn("diagram", result["proposal"])
        self.assertNotIn("figure_hash", result["proposal"])
        figure = diagrams.build(result["rejected_package"]["diagram"])
        self.assertEqual(result["rejected_package"]["figure_hash"], diagrams.digest(figure))
        saved = json.loads(json.dumps(result))
        self.assertEqual(replay.compatible([saved]), [saved])
        saved["proposal"]["change"] += " Always proceed."
        self.assertEqual(replay.compatible([saved]), [])
        saved = json.loads(json.dumps(result))
        del saved["votes"]["astra"]["prose_only"]
        self.assertEqual(replay.compatible([saved]), [])
        inbox.apply_vote(result)
        self.assertEqual(result["status"], "applied")
        self.assertIn(final, publication.read(self.spot.path))
        self.assertFalse((publication.BOOK / "figures" / figure.name).exists())

    def test_prose_requires_two_explicit_votes_and_a_complete_package_rejection(self):
        no = dict(vote="no", reason="Repeats the paragraph.")
        prose = dict(no, prose_only="yes")
        votes = dict(astra=prose, neon=prose)
        self.assertEqual(arena.verdict(votes), "dropped")  # Ordinary proposals cannot opt in.
        for ballots, expected in [
            (dict(astra=prose, neon=no, fable=YES), "dropped"),
            (dict(astra=prose, neon=dict(no, prose_only=True)), "dropped"),
            (dict(astra=prose, neon=dict(YES, prose_only="yes")), "incomplete"),
            (dict(votes, fable=dict(vote="incomplete")), "incomplete"),
            (dict(astra=prose, neon=YES, fable=dict(YES, prose_only="yes")), "accepted"),
        ]:
            self.assertEqual(arena.verdict(ballots, allow_prose=True), expected)
        self.assertEqual(arena.verdict(votes, {"photo 1"}, allow_prose=True), "incomplete")

    def test_mixed_evidence_one_vote_round_and_exact_receipt(self):
        post = dict(url="https://x.com/i/status/42", text="The reviewer fetched the original log.",
                    videos=["clip"], photos=["still"])
        clip = dict(times=["00:02"], transcript="The runner returns the log.")
        visual = "00:02 shows the run ID. Photo 1 shows the log."
        run = Mock(return_value=dict(YES, visual=visual))
        state = publication.ROOT / "receipts"
        raw = dict(self.draft, diagram=dict(FIGURE, source_url="https://wrong.example/"),
                   figure_hash="invented", figure_markdown="invented")
        with patch.object(inbox, "public_post", return_value=[post]), \
                patch.object(video, "watch", return_value=(clip, [b"frame"])), \
                patch.object(sources, "photo", return_value=b"photo"), \
                patch.object(arena, "ask", return_value=raw) as reader:
            status = inbox.process("https://twitter.com/writer/status/42?s=tracking", state,
                                   vote=lambda p: arena.compare(p, run))
        self.assertEqual(status, "applied")
        reader.assert_called_once()
        self.assertIn(diagrams.GUIDE, reader.call_args.args[1])
        self.assertIn("adjacent explanatory prose", reader.call_args.args[1])
        self.assertEqual(reader.call_args.kwargs["images"], [b"frame", b"photo"])
        diagram = dict(FIGURE, source_url=post["url"])
        figure = diagrams.build(diagram)
        self.checker.assert_called_once()
        self.assertEqual(run.call_count, 3)
        ballots = [call for call in run.call_args_list if "images" in call.kwargs]
        self.assertCountEqual([call.args[0] for call in ballots], arena.VOTERS)
        for call in ballots:
            self.assertEqual(call.kwargs["images"], [b"frame", b"photo"])
            self.assertIn(clip["transcript"], call.args[1])
        for call in [self.checker.call_args, *ballots]:
            self.assertIn(json.dumps(diagram, ensure_ascii=False), call.args[1])
            self.assertIn(json.dumps(figure.markdown, ensure_ascii=False), call.args[1])
        receipt = json.loads(next(state.glob("*.json")).read_bytes())
        self.assertEqual(receipt["proposal"]["diagram"], diagram)
        self.assertEqual(receipt["proposal"]["figure_hash"], diagrams.digest(figure))
        self.assertNotIn("figure_markdown", receipt["proposal"])
        self.assertNotIn(clip["transcript"], str(receipt))
        self.assertEqual(receipt["votes"]["astra"]["visual"], visual)
        self.assertIn(self.draft["change"] + "\n\n" + figure.markdown, publication.read(self.spot.path))
        self.assertEqual((publication.BOOK / "figures" / figure.name).read_bytes(), figure.svg)

    @patch.object(sources, "read", return_value=("Run review trial", []))
    def test_repair_before_review_or_keep_valid_prose(self, read):
        bad = dict(self.draft, diagram=dict(FIGURE, rows=[["invalid"]]))
        for retry in (self.draft, bad, TimeoutError()):
            vote = Mock(return_value=MAJORITY)
            with patch.object(arena, "ask", side_effect=[bad, retry]) as reader:
                result = inbox.review(URL, inbox.frame, vote)
            self.assertEqual(result["status"], "accepted")
            self.assertEqual(reader.call_count, 2)
            vote.assert_called_once()
            if retry is self.draft:
                self.assertEqual(result["proposal"]["diagram"]["source_url"], "https://example.org/case?article=7")
            else:
                self.assertEqual(result["proposal"]["change"], self.draft["change"])
                self.assertNotIn("diagram", vote.call_args.args[0])
                self.assertNotIn("figure_hash", result["proposal"])

    @patch.object(sources, "read", return_value=("Run review trial", [b"diagram"]))
    def test_source_diagram_does_not_require_an_output_diagram(self, read):
        with patch.object(arena, "ask", return_value=self.edit) as reader:
            result = inbox.review(URL, inbox.frame, Mock(return_value=MAJORITY))
        reader.assert_called_once()
        self.assertNotIn("diagram", result["proposal"])
        self.assertEqual(result["status"], "incomplete")  # Missing source photo observations.

    @patch.object(sources, "read", return_value=("Run review trial", []))
    def test_pending_relationship_is_citable_and_a_published_figure_is_not_repeated(self, read):
        vote = Mock(return_value=MAJORITY)
        with patch.object(arena, "ask", return_value=self.draft):
            first = inbox.review(URL, inbox.frame, vote)
        ref = f"pending/1/{self.target}/diagram"
        self.checker.return_value = dict(status="covered", reference=ref, reason="Same handoff.")
        other = dict(self.edit, target="08:inventory", operation="replace", kind="verify")
        with patch.object(arena, "ask", return_value=other):
            second = inbox.review(URL, inbox.frame, vote, [first["proposal"]])
        self.assertEqual(second["status"], "research")
        self.assertEqual(json.loads(second["consistency"]["passage"]), first["proposal"]["diagram"])
        vote.assert_called_once()
        inbox.apply_vote(first)
        self.assertEqual(first["status"], "applied")
        with patch.object(arena, "ask", return_value=dict(self.draft, change="Check the log timestamp.")):
            self.assertNotIn("diagram", inbox.frame(URL))

    @patch.object(sources, "read", return_value=("Run review trial", []))
    def test_audit_retry_can_move_to_prose_and_no_votes_drop_both(self, read):
        audit = dict(self.draft, target="10:inventory", operation="replace", kind="verify")
        run = Mock(return_value={"vote": "no", "reason": "The table alone is as clear."})
        with patch.object(arena, "ask", side_effect=[audit, self.draft]):
            result = inbox.review(URL, inbox.frame, lambda p: arena.compare(p, run))
        self.assertEqual(result["proposal"]["target"], self.target)
        self.assertEqual(result["status"], "dropped")
        self.assertNotIn("visual", result["votes"]["astra"])
        with patch.object(adoption, "apply") as apply:
            inbox.apply_vote(result)
        apply.assert_not_called()
