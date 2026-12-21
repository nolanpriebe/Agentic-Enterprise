import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools import publication
from tools.assessment import plan, unique, validate


# Chapter selectors follow the reader. Results keep their historic audit IDs.
ORDER = {
    "engineering": [1, 2, 7, 4, 3, 9, 8, 6, 10, 5],
    "agent-platforms": [5, 6, 7, 8, 1, 2, 3, 9, 4],
    "measurement-adoption": [5, 6, 1, 2, 3, 7, 4],
}


def sample_chapters(book):
    return [ORDER[book].index(i) + 1 for i in (1, 2, 3)]


SAMPLES = {
    "agent-platforms": {
        "PLT-01": dict(status="gap", evidence="QA merged change 42 through the shared release grant.",
                       next="Move the grant to release. Check QA can file issues but only release can merge."),
        "PLT-02": dict(status="unverified", evidence="Run 7 timed out after sending the issue request.",
                       next="Find the issue tracker entry for run 7 before retrying."),
        "PLT-03": dict(status="met", evidence="Jobs A and B shared a worker in turn. Each got its files on time."),
    },
    "measurement-adoption": {
        "MEA-01": dict(status="gap", evidence="The pilot counted return 42 twice after a hosted retry.",
                       next="Group by return ID. Check that two runs count as one assisted return."),
        "MEA-02": dict(status="unverified", evidence="Only draft times are available for the faster delivery claim.",
                       next="Compare receipt and reply times for both groups."),
        "MEA-03": dict(status="met", evidence="Keep one agent. Both setups delivered all six replies by noon."),
    },
}


class CoverageTests(unittest.TestCase):
    def test_reading_order_preserves_audit_identity_and_mechanism_ownership(self):
        for slug, order in ORDER.items():
            prefix = publication.PREFIXES.get(slug, "CH")
            for number, key in enumerate(order, 1):
                self.assertIn(f"{prefix}-{key:02}", plan([number], slug)["checks"])
        for chapter, ids in [(3, [27, 28, 29]), (4, [23, 24, 25, 26]), (5, range(31, 40)), (8, [30, 40])]:
            self.assertEqual(set(list(plan([chapter])["checks"])[1:]), {f"ENG-M{i}" for i in ids})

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
        work = plan([7])
        key = "CH-08"
        for row in (None, {"status": "met"}, {"status": "unverified", "evidence": "No access"},
                    {"status": "out_of_scope", "evidence": " "}, {"status": "pending"}):
            with self.assertRaises(ValueError):
                validate(dict(work, revision="abc", checks={key: row}), work, "abc")
        valid = {"status": "unverified", "evidence": "No logs", "next": "Inspect the last handoff"}
        counts = validate(dict(work, revision="abc", checks={key: valid}), work, "abc")
        self.assertEqual(counts["unverified"], 1)
        self.assertEqual(counts["met"], 0)

    def test_chapter_selection_uses_only_the_selected_book(self):
        self.assertEqual(plan(), plan(book="engineering"))
        self.assertEqual(set(plan()), {"version", "checks"})
        for book in SAMPLES:
            full = plan(book=book)
            self.assertEqual(full["book"], book)
            self.assertEqual(full["checks"], publication.book_audits(book))
            for number, key in enumerate(full["checks"], 1):
                self.assertEqual(plan([number], book)["checks"], {key: full["checks"][key]})
            with self.assertRaisesRegex(ValueError, "Unknown chapters"):
                plan([1, len(full["checks"]) + 1], book)

    def test_same_version_and_revision_do_not_make_books_interchangeable(self):
        work = plan(sample_chapters("agent-platforms"), "agent-platforms")
        report = dict(version=work["version"], revision="abc", checks=SAMPLES["measurement-adoption"])
        with self.assertRaisesRegex(ValueError, "Missing checks: PLT-01"):
            validate(report, work, "abc")
        report["checks"] = SAMPLES["agent-platforms"]
        self.assertEqual(validate(dict(report, book="agent-platforms"), work, "abc")["met"], 1)
        with self.assertRaisesRegex(ValueError, "book"):
            validate(dict(report, book="measurement-adoption"), work, "abc")
        mixed = {**report["checks"], "MEA-01": SAMPLES["measurement-adoption"]["MEA-01"]}
        with self.assertRaisesRegex(ValueError, "Unexpected checks: MEA-01"):
            validate(dict(report, checks=mixed), work, "abc")

    def test_gap_and_unverified_need_a_next_check(self):
        for book, checks in SAMPLES.items():
            work = plan(sample_chapters(book), book)
            for key, row in checks.items():
                if row["status"] in ("gap", "unverified"):
                    incomplete = {**checks, key: dict(row, next=" ")}
                    with self.assertRaisesRegex(ValueError, f"{key} needs next"):
                        validate(dict(work, revision="abc", checks=incomplete), work, "abc")

    def test_portable_check_counts_findings_and_accepts_alternatives(self):
        for book, checks in SAMPLES.items():
            with self.subTest(book=book), TemporaryDirectory() as tmp:
                root = Path(tmp)
                archive = root / "book.zip"
                publication.pack(archive, book)
                with ZipFile(archive) as package:
                    package.extractall(root)
                self.assertFalse((root / "handbooks/engineering").exists())
                audit = [sys.executable, "-I", root / "tools/audit.py"]
                numbers = list(map(str, sample_chapters(book)))
                scope = ["--book", book] + [arg for n in numbers for arg in ("--chapter", n)]
                work = json.loads(subprocess.check_output([*audit, "plan", *scope]))
                self.assertEqual(work, plan(sample_chapters(book), book))
                data = dict(version=work["version"], revision="abc", checks=checks)
                result = subprocess.check_output([*audit, "check", *scope, "--revision", "abc"],
                                                 input=json.dumps(data), text=True)
                expected = dict(book=book, scope=numbers, coverage_only=True,
                                met=1, gap=1, unverified=1, out_of_scope=0)
                self.assertEqual(json.loads(result), expected)
