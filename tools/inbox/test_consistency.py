"""Exercise the pre-vote comparison on disposable books with scripted replies."""
import json
from unittest.mock import Mock, patch

from tools import inbox, publication
from . import adoption, arena, replay
from .test_intake import BookFixture, MAJORITY, YES, example_audit


class ConsistencyTests(BookFixture):
    def setUp(self):
        super().setUp()
        self.vote = Mock(return_value=MAJORITY)
        self.state = publication.ROOT / ".intake"
        self.urls = replay.indexed()[:3]
        self.rule = "| Reversible staging drill | Proceed within the approved limits. |"
        path = next(publication.BOOK.glob("13 *.md"))
        original = publication.read(path).rstrip("\n")
        self.ref = f"engineering/13:{len(original.splitlines()) + 1}"
        path.write_text(original + "\n" + self.rule + "\n", encoding="utf8")

    def review(self, edit):
        return inbox.review(self.urls[0], lambda _: edit, self.vote)

    def other(self, change="Inspect a scheduled run too."):
        key, spot = next((k, s) for k, s in adoption.locations().items()
                         if k.startswith("10:") and k[3:].isdigit() and k != self.target)
        return dict(self.edit, target=key, current=spot.current, change=change)

    def test_exact_duplicate_records_passage_without_model_calls(self):
        duplicate = self.other()["current"]
        result = self.review(dict(self.edit, change=duplicate))
        self.assertEqual(result["status"], "covered")
        self.assertEqual(result["consistency"]["passage"], duplicate)
        self.checker.assert_not_called()
        self.vote.assert_not_called()

    def test_same_decision_and_contradictory_permission_stop_before_voting(self):
        for change, status, outcome in [
            ("Run authorized reversible staging drills.", "covered", "covered"),
            ("Require fresh approval for every slow but reversible staging drill.", "conflict", "research"),
        ]:
            with self.subTest(status=status):
                self.checker.return_value = dict(status=status, reference=self.ref, reason="Same authority.")
                result = self.review(dict(self.edit, change=change))
                self.assertIn(change, self.checker.call_args.args[1])
                self.assertEqual(result["status"], outcome)
                self.assertEqual(result["consistency"]["passage"], self.rule)
                self.assertIn(self.ref, result["reason"])
                self.assertNotIn("proposal", result)
        self.vote.assert_not_called()

    def test_scoped_check_shares_exact_table_row_and_no_checker_judgment(self):
        for slug in publication.PREFIXES:
            book = publication.book_path(slug)
            book.mkdir()
            (book / "01 Case.md").write_text(
                f'Example from {slug}.\n\n<a id="{publication.PREFIXES[slug].lower()}-01"></a>\n\n'
                + example_audit(publication.PREFIXES[slug] + "-01"))
        edit = dict(self.edit, change="Time recovery in staging only when the drill tests a deadline.",
                    test="Detect a missed deadline. Leave an untimed rehearsal alone.")
        self.checker.return_value = dict(status="distinct", reference=self.ref, reason="Private rationale.")
        run = Mock(return_value=YES)
        self.vote.side_effect = lambda proposal: arena.compare(proposal, run)
        result = self.review(edit)
        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["proposal"], edit)
        self.checker.assert_called_once()
        prompt = self.checker.call_args.args[1]
        for slug in publication.PREFIXES:
            self.assertIn(f"[{slug}/01:1] Example from {slug}.", prompt)
        self.assertIn(f"[{self.ref}] {self.rule}", prompt)
        self.vote.assert_called_once()
        ballots = [c.args for c in run.call_args_list]
        self.assertCountEqual([name for name, _ in ballots], arena.VOTERS)
        for _, brief in ballots:
            self.assertIn(json.dumps(dict(edit, compare_with={self.ref: self.rule}), ensure_ascii=False), brief)
            self.assertNotIn("Private rationale.", brief)

    def test_batches_require_verified_replies_and_a_late_conflict_wins(self):
        def check(name, prompt):
            self.assertLessEqual(len(prompt.encode("utf8")), arena.TEXT_BUDGET)
            key = prompt.split("Handbooks:\n[", 1)[1].split("]", 1)[0]
            if f"[{self.ref}]" in prompt:
                return dict(status="conflict", reference=self.ref, reason="Changed authority.")
            return dict(status="covered", reference=key, reason="Same decision.")
        with patch.object(arena, "TEXT_BUDGET", 190_000):
            self.checker.side_effect = check
            result = self.review(self.edit)
            self.assertGreater(self.checker.call_count, 1)
            self.assertEqual(result["status"], "research")
            self.assertEqual(result["consistency"]["passage"], self.rule)
            self.checker.side_effect = None
            self.checker.return_value = dict(status="distinct", reference=self.ref, reason="Wrong batch.")
            self.assertEqual(self.review(self.edit)["status"], "incomplete")
            self.vote.assert_not_called()

    def test_approved_batches_share_all_passages_but_no_reviewer_judgment(self):
        def check(name, prompt):
            key = prompt.split("Handbooks:\n[", 1)[1].split("]", 1)[0]
            return dict(status="distinct", reference=key, reason="Private rationale.")

        with patch.object(arena, "TEXT_BUDGET", 190_000):
            self.checker.side_effect = check
            result = self.review(self.edit)
            self.assertEqual(result["status"], "accepted")
            cited = self.vote.call_args.args[0]["compare_with"]
            self.assertGreater(len(cited), 1)
            self.assertEqual(len(cited), self.checker.call_count)
            self.assertNotIn("Private rationale.", str(cited))

    def test_unusable_checks_cannot_vote_or_claim_coverage(self):
        valid = dict(status="distinct", reference=self.ref, reason="New evidence.")
        for bad in [None, {}, dict(valid, status="yes"), dict(valid, reason=" "),
                    dict(valid, reference=[]), dict(valid, reference="engineering/99:999"),
                    dict(valid, status="covered", reference="pending/1/10:3"),
                    dict(valid, passage="Invented permission.")]:
            with self.subTest(reply=bad):
                self.checker.return_value = bad
                self.assertEqual(self.review(self.edit)["status"], "incomplete")
        self.vote.assert_not_called()

    def test_resume_requires_verified_citations_in_order(self):
        check = dict(status="distinct", reference=self.ref, passage=self.rule, reason="New check.")
        first = dict(self.checked(self.edit), url=self.urls[0], consistency=check)
        pending = dict(check, reference=f"pending/1/{self.target}", passage=self.edit["change"])
        second = dict(self.checked(self.other()), url=self.urls[1], consistency=pending)
        self.assertEqual(list(replay.resumable([first, second])), self.urls[:2])
        for bad in [None, {}, dict(check, status="conflict"), dict(check, passage="Fabricated."),
                    dict(check, additional={"engineering/01:1": "Fabricated."})]:
            self.assertFalse(replay.resumable([dict(first, consistency=bad), second]))
        self.checker.assert_not_called()

    def test_resume_compares_other_targets_and_coalesces_same_target(self):
        other = self.other()
        reader = Mock(side_effect=[self.edit, KeyboardInterrupt, other, self.edit])
        with self.assertRaises(KeyboardInterrupt):
            replay.run(self.urls, self.state, reader, self.vote)
        ref = f"pending/1/{self.target}"
        self.checker.side_effect = [dict(status="covered", reference=ref, reason="Same pending check."),
                                    self.checker.return_value]
        counts = replay.run(self.urls, self.state, reader, self.vote)
        self.assertEqual(counts, {"applied": 2, "research": 1})
        self.assertIn(f"[{ref}] {self.edit['change']}", self.checker.call_args_list[1].args[1])
        self.assertNotIn(f"[{ref}]", self.checker.call_args_list[2].args[1])
        self.assertEqual(self.vote.call_count, 2)
        text = publication.read(self.spot.path)
        self.assertEqual(text.count(self.edit["change"]), 1)
        self.assertNotIn(other["change"], text)

    def test_pending_retirement_cannot_supply_published_coverage(self):
        retire = dict(self.edit, kind="retire", operation="remove", change="",
                      comparison=dict(before="Two checks.", after="One check.", controls="Same failures."))
        reader = Mock(side_effect=[retire, self.other(self.spot.current)])
        counts = replay.run(self.urls[:2], self.state, reader, self.vote)
        self.assertEqual(counts, {"applied": 1, "research": 1})
        self.vote.assert_called_once()

    def test_pending_replacement_marks_the_old_line_and_shares_the_new_one(self):
        replacement = dict(self.edit, operation="replace", kind="verify")
        ref = f"pending/1/{self.target}"
        self.checker.side_effect = [self.checker.return_value,
                                    dict(status="distinct", reference=ref, reason="Different scope.")]
        reader = Mock(side_effect=[replacement, self.other()])
        counts = replay.run(self.urls[:2], self.state, reader, self.vote)
        self.assertEqual(counts, {"applied": 2})
        passage = f"engineering/09:{self.spot.line + 1}"  # CH-10 now lives in chapter 9.
        self.assertIn(json.dumps({passage: ref}), self.checker.call_args.args[1])
        self.assertEqual(self.vote.call_args.args[0]["compare_with"], {ref: replacement["change"]})
