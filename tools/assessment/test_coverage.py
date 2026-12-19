import json
import unittest

from tools.assessment import plan, unique, validate


class CoverageTests(unittest.TestCase):
    def test_full_run_matches_union_of_independent_chapters(self):
        work = plan()["checks"]
        partition = [key for n in range(1, 11) for key in plan([n])["checks"]]
        self.assertCountEqual(work.keys(), partition)
        self.assertEqual(len([k for k in work if k.startswith("CH-")]), 10)
        self.assertIn("ENG-M11", plan([2])["checks"])
        self.assertNotIn("ENG-M11", plan([4])["checks"])
        with self.assertRaisesRegex(ValueError, "Unknown chapters"):
            plan([11])

    def test_reject_duplicate_results_and_unsupported_outcomes(self):
        with self.assertRaisesRegex(ValueError, "Duplicate key"):
            json.loads('{"CH-02":{}, "CH-02":{}}', object_pairs_hook=unique)
        work = plan([8])
        key = "CH-08"
        for row in (None, {"status": "met"}, {"status": "unverified", "evidence": "No access"},
                    {"status": "out_of_scope", "evidence": " "}, {"status": "pending"}):
            with self.assertRaises(ValueError):
                validate(dict(work, revision="abc", checks={key: row}), work, "abc")
        valid = {"status": "unverified", "evidence": "No logs", "next": "Inspect the last handoff"}
        counts = validate(dict(work, revision="abc", checks={key: valid}), work, "abc")
        self.assertEqual(counts["unverified"], 1)
        self.assertEqual(counts["met"], 0)
