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


def sample_report(book, work):
    # Exercise the three historic findings as single-item inventories in the ZIP.
    checks = {}
    for key in work["checks"]:
        chapter, dot, _ = key.partition(".")
        row = SAMPLES[book][chapter]
        if dot:
            checks[key] = dict(row, ids=["case"])
        else:
            checks[key] = dict(row, coverage="complete", sources={"assignment": ["case"], "trace": ["case"]})
    return dict(version=work["version"], revision="abc", checks=checks)


class CoverageTests(unittest.TestCase):
    def test_reading_order_preserves_audit_identity_and_mechanism_ownership(self):
        for slug, order in ORDER.items():
            prefix = publication.PREFIXES.get(slug, "CH")
            for number, key in enumerate(order, 1):
                self.assertIn(f"{prefix}-{key:02}", plan([number], slug)["checks"])
        for chapter, ids in [(3, [27, 28, 29]), (4, [23, 24, 25, 26]), (5, range(31, 40)), (8, [30, 40])]:
            checks = plan([chapter])["checks"]
            mechanisms = {k for k in checks if k.startswith("ENG-M")}
            self.assertEqual(mechanisms, {f"ENG-M{i}" for i in ids})
            for key in mechanisms:
                self.assertEqual(checks[key]["parent"], next(iter(checks)))

    def test_plan_reads_each_chapter_once(self):
        from unittest.mock import patch

        for book in ORDER:
            with patch.object(publication, "read", wraps=publication.read) as read:
                plan(book=book)
            for number in range(1, len(ORDER[book]) + 1):
                name = f"{number:02} "
                self.assertEqual(sum(c.args[0].name.startswith(name) for c in read.call_args_list), 1)

    def test_full_run_matches_union_of_independent_chapters(self):
        work = plan()["checks"]
        partition = [key for n in range(1, 11) for key in plan([n])["checks"]]
        self.assertCountEqual(work.keys(), partition)
        self.assertEqual(len([k for k in work if k.startswith("CH-") and "." not in k]), 10)
        self.assertIn("ENG-M11", plan([2])["checks"])
        self.assertNotIn("ENG-M11", plan([4])["checks"])
        with self.assertRaisesRegex(ValueError, "Unknown chapters"):
            plan([11])

    def test_reject_duplicate_results_and_unsupported_outcomes(self):
        with self.assertRaisesRegex(ValueError, "Duplicate key"):
            json.loads('{"CH-02":{}, "CH-02":{}}', object_pairs_hook=unique)
        work = plan([7])
        key = "CH-08"
        valid = {"status": "unverified", "evidence": "No logs", "next": "Inspect the last handoff"}
        checks = dict.fromkeys(work["checks"], valid)
        for row in (None, {"status": "met"}, {"status": "unverified", "evidence": "No access"},
                    {"status": "out_of_scope", "evidence": " "}, {"status": "pending"}):
            with self.assertRaises(ValueError):
                validate(dict(work, revision="abc", checks={**checks, key: row}), work, "abc")
        counts = validate(dict(work, revision="abc", checks=checks), work, "abc")
        self.assertEqual(counts["unverified"], len(checks))
        self.assertEqual(counts["population"][key]["coverage"], "unknown")
        self.assertEqual(counts["met"], 0)

    def test_chapter_selection_uses_only_the_selected_book(self):
        self.assertEqual(plan(), plan(book="engineering"))
        self.assertEqual(set(plan()), {"version", "checks"})
        for book in ORDER:
            full = plan(book=book)
            self.assertEqual(full.get("book", "engineering"), book)
            parents = publication.book_audits(book)
            procedures = publication.procedures(book)
            capabilities = publication._checked_catalog(book)["capabilities"]
            partition = []
            for number, (chapter, fields) in enumerate(parents.items(), 1):
                key = f"CH-{chapter}" if book == "engineering" else chapter
                part = plan([number], book)["checks"]
                partition.extend(part)
                expected = dict(zip(("scope", "inventory", "gaps", "coverage"),
                                    (fields[k] for k in ("decision", "inspect", "gap", "accept"))))
                expected["capability"] = capabilities[key]
                self.assertTrue(expected["capability"].strip())
                self.assertEqual(part[key], expected)
                children = {k: v for k, v in procedures.items() if k.startswith(key + ".")}
                self.assertGreaterEqual(len(children), 2)
                self.assertEqual({k: v for k, v in part.items() if "." in k}, children)
                self.assertEqual(part, {k: full["checks"][k] for k in part})
                if book != "engineering":
                    self.assertEqual(set(part), {key, *children})
            self.assertCountEqual(partition, full["checks"].keys())
            self.assertEqual(set(capabilities), {k for k in partition if "capability" in full["checks"][k]})
            self.assertEqual({k for k in partition if "." in k}, set(procedures))
            with self.assertRaisesRegex(ValueError, "Unknown chapters"):
                plan([1, len(parents) + 1], book)

    def test_same_version_and_revision_do_not_make_books_interchangeable(self):
        work = plan(sample_chapters("agent-platforms"), "agent-platforms")
        report = dict(version=work["version"], revision="abc", checks=SAMPLES["measurement-adoption"])
        with self.assertRaisesRegex(ValueError, "Missing checks: PLT-01"):
            validate(report, work, "abc")
        report = sample_report("agent-platforms", work)
        self.assertEqual(validate(dict(report, book="agent-platforms"), work, "abc")["met"],
                         sum(k.startswith("PLT-03") for k in work["checks"]))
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
                    incomplete = sample_report(book, work)["checks"]
                    incomplete[key]["next"] = " "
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
                data = sample_report(book, work)
                result = subprocess.check_output([*audit, "check", *scope, "--revision", "abc"],
                                                 input=json.dumps(data), text=True)
                expected = dict(book=book, version=work["version"], revision="abc", scope=numbers,
                                coverage_only=True, discovery="declared_only",
                                met=0, gap=0, unverified=0, out_of_scope=0, population={},
                                excluded_checks=[], unresolved=True,
                                item_decisions=dict(met=0, gap=0, unverified=0, out_of_scope=0))
                for key, row in data["checks"].items():
                    expected[row["status"]] += 1
                    if "." in key:
                        expected["item_decisions"][row["status"]] += 1
                for key, row in checks.items():
                    expected["population"][key] = dict(status=row["status"], coverage="complete", discovered=1,
                                                       unresolved=row["status"] == "unverified", with_exclusion=0,
                                                       with_gap=int(row["status"] == "gap"),
                                                       with_unknown=int(row["status"] == "unverified"))
                self.assertEqual(json.loads(result), expected)
                # Add an unmatched item without updating any verdict in the package.
                key = next(iter(checks))
                data["checks"][key]["sources"]["trace"].append("new")
                failed = subprocess.run([*audit, "check", *scope, "--revision", "abc"],
                                        input=json.dumps(data), text=True, capture_output=True)
                self.assertNotEqual(failed.returncode, 0)
                self.assertIn(f"{key}.A missing items", failed.stderr)


class PopulationTests(unittest.TestCase):
    def setUp(self):
        self.work = plan([5], "agent-platforms")
        self.rows = {key: dict(status="met", ids=["qa", "release"],
                               evidence="Host decisions 14 and 15 identify the caller and grant.")
                     for key in self.work["checks"]}
        self.rows["PLT-01"] = dict(status="met", coverage="complete",
                                   evidence="Both accounts matched. Release is a manual trigger.",
                                   sources={"scheduled": ["qa"], "host": ["qa", "release"]})

    def check(self):
        return validate(dict(self.work, revision="abc", checks=self.rows), self.work, "abc")

    def test_one_proof_for_several_paths(self):
        result = self.check()
        self.assertFalse(result["unresolved"])
        self.assertEqual(result["population"]["PLT-01"]["discovered"], 2)
        for ids in ([["qa"]], ["qa", "qa"], ["qa"], [], ["qa", "release", "third"], "all", [1]):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                self.rows["PLT-01.A"]["ids"] = ids
                self.check()

    def test_missing_or_malformed_discovery(self):
        for sources in (None, {}, {" ": ["qa"]}, {"host": None}, {"host": "qa"},
                        {"host": ["qa", "release", "qa"]}, {"host": [False]}, {"host": [" "]}):
            with self.subTest(sources=sources), self.assertRaises(ValueError):
                self.rows["PLT-01"]["sources"] = sources
                self.check()
        self.rows["PLT-01"].pop("sources")
        self.rows["PLT-01"].pop("coverage")
        with self.assertRaisesRegex(ValueError, "coverage and sources"):
            self.check()

    def test_exclusions_need_a_reason_and_remain_visible(self):
        for key, row in self.rows.items():
            row.update(status="out_of_scope", evidence="Neither account writes to this service.")
        result = self.check()
        self.assertEqual(result["excluded_checks"], list(self.rows))
        self.assertEqual(result["population"]["PLT-01"]["with_exclusion"], 2)
        self.rows["PLT-01.A"]["evidence"] = " "
        with self.assertRaisesRegex(ValueError, "needs evidence"):
            self.check()

    def test_known_empty_distinct_from_unavailable(self):
        for row in self.rows.values():
            row.pop("ids", None)
            row.update(status="out_of_scope", evidence="No assigned or deployed workers.")
        parent = self.rows["PLT-01"]
        parent["sources"] = {"registry": [], "grants": []}
        self.assertEqual(self.check()["population"]["PLT-01"]["discovered"], 0)
        self.rows["PLT-01.A"]["status"] = "met"
        with self.assertRaisesRegex(ValueError, "no discovered items"):
            self.check()
        for row in self.rows.values():
            row.update(status="unverified", evidence="No host export.", next="Inspect issued grants.")
        parent.update(coverage="partial", sources={"registry": [], "grants": None})
        self.assertTrue(self.check()["unresolved"])
        self.assertEqual(self.check()["population"]["PLT-01"]["discovered"], 0)
        parent["sources"]["registry"] = None
        self.assertIsNone(self.check()["population"]["PLT-01"]["discovered"])
        del parent["coverage"], parent["sources"]
        self.assertIsNone(self.check()["population"]["PLT-01"]["discovered"])

    def test_gap_does_not_hide_missing_records(self):
        unknown = dict(status="unverified", evidence="No release decision visible.",
                       ids=["release"], next="Inspect the destination for request 9.")
        failure = dict(status="gap", evidence="Host accepted QA merge 8.", ids=["qa"],
                       next="Drop the common grant. Check QA denial and authorized merge.")
        for key in ("PLT-01", "PLT-01.B"):
            self.rows[key].update(status="gap", evidence=failure["evidence"], next=failure["next"])
        row = self.rows["PLT-01.B"]
        row["items"] = [failure, unknown]
        with self.assertRaisesRegex(ValueError, "either ids or items"):
            self.check()
        del row["ids"]
        summary = self.check()
        self.assertEqual(summary["unverified"], 0)
        self.assertTrue(summary["unresolved"])
        self.assertEqual(summary["population"]["PLT-01"]["with_unknown"], 1)
        for changed in (dict(unknown, next=None), dict(unknown, evidence=" "), dict(unknown, ids=[]),
                        dict(unknown, ids=["qa"]), dict(unknown, items=[failure]), None):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                row["items"] = [failure, changed]
                self.check()

    def test_derived_summary_needs_the_same_evidence_and_all_items(self):
        from copy import deepcopy

        gap = dict(status="gap", evidence="Host allowed QA merge 4.", next="Check a denied QA merge.")
        self.rows["PLT-01"].update(gap)
        groups = [dict(gap, ids=["qa"]), dict(ids=["release"], status="unverified",
                  evidence="Missing release receipt.", next="Read release 5.")]
        self.rows["PLT-01.B"] = dict(gap, items=groups)
        expected = self.check()
        self.assertEqual(expected["item_decisions"]["unverified"], 1)
        self.assertEqual(expected["item_decisions"]["gap"], 1)
        self.rows["PLT-01.B"] = dict(items=groups)
        self.assertEqual(self.check(), expected)
        self.assertEqual(set(self.rows["PLT-01.B"]), {"items"})
        for bad in ([], groups[:-1], groups * 2, None, "all"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.rows["PLT-01.B"] = dict(items=bad)
                self.check()
        for field in ("ids", "evidence", "status", "next"):
            bad = deepcopy(groups)
            del bad[0][field]
            self.rows["PLT-01.B"] = dict(items=bad)
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.check()
        self.rows["PLT-01.B"] = dict(items=groups, status="gap")
        with self.assertRaisesRegex(ValueError, "needs evidence"):
            self.check()
        self.rows["PLT-01.B"] = dict(items=groups)
        self.rows["PLT-01"]["status"] = "unverified"
        with self.assertRaisesRegex(ValueError, "must report gap"):
            self.check()

    def test_gap_and_open_question_on_the_same_item(self):
        gap = dict(status="gap", evidence="QA merged without approval.", next="Check denial after repair.")
        self.rows["PLT-01"].update(gap)
        self.rows["PLT-01.B"] = dict(items=[
            dict(gap, ids=["qa"]), dict(status="met", ids=["release"], evidence="Release event 3 approved.")])
        self.assertFalse(self.check()["unresolved"])
        group = self.rows["PLT-01.B"]["items"][0]
        group["open"] = "Check whether QA could also publish via the previous grant."
        result = self.check()
        self.assertTrue(result["unresolved"])
        self.assertEqual(result["item_decisions"]["gap"], 1)
        chapter = result["population"]["PLT-01"]
        self.assertEqual((chapter["status"], chapter["with_gap"], chapter["with_unknown"]), ("gap", 1, 1))
        group["open"] = " "
        with self.assertRaisesRegex(ValueError, "needs open"):
            self.check()
        self.rows["PLT-01.B"] = dict(gap, ids=["qa", "release"], open="Check inherited grants.")
        self.assertEqual(self.check()["population"]["PLT-01"]["with_unknown"], 2)
        self.rows["PLT-01.B"]["status"] = "met"
        with self.assertRaisesRegex(ValueError, "only alongside a gap"):
            self.check()

    def test_one_combined_export_does_not_prove_discovery(self):
        self.rows["PLT-01"]["sources"] = {"profiles matched to destination log": ["qa", "release"]}
        result = self.check()
        self.assertEqual(result["discovery"], "declared_only")
        self.assertFalse(result["unresolved"])

    def test_partial_population_blocks_a_positive_chapter(self):
        parent = self.rows["PLT-01"]
        parent["sources"]["other teams"] = None
        with self.assertRaisesRegex(ValueError, "cannot claim complete"):
            self.check()
        parent["coverage"] = "partial"
        with self.assertRaisesRegex(ValueError, "must report unverified"):
            self.check()
        parent.update(status="unverified", next="Request the remaining grants.")
        self.assertTrue(self.check()["unresolved"])

    def test_mechanism_gap_rolls_up_when_chapter_is_inventoried(self):
        work = plan([2])
        checks = {key: dict(status="unverified", evidence="No second caller.", next="Check the worker.")
                  for key in work["checks"]}
        for key, row in checks.items():
            if "." in key:
                row.update(ids=["delivery"])
        checks["CH-02"].update(coverage="sample", sources={"routes": ["delivery"]})
        checks["ENG-M11"] = dict(status="gap", evidence="The route owns delivery and billing.",
                                 next="Separate delivery. Check both caller boundaries.",
                                 features=[dict(name="delivery", entry="routes.py", folder=None, test="test_cart.py")])
        report = dict(work, revision="r1", checks=checks)
        with self.assertRaisesRegex(ValueError, "CH-02 must report gap"):
            validate(report, work, "r1")
        checks["CH-02"].update(status="gap", evidence=checks["ENG-M11"]["evidence"])
        self.assertTrue(validate(report, work, "r1")["unresolved"])

    def test_shared_proof_with_single_exception_at_scale(self):
        paths = [f"service-{i}" for i in range(10_000)]
        parent = self.rows["PLT-01"]
        parent["sources"] = {"service register": paths[:-1], "grant export": paths[5000:]}
        for key, row in self.rows.items():
            if "." in key:
                row.update(ids=paths)
        failure = dict(status="gap", evidence="Last service inherited merge rights.",
                       next="Separate the grant. Repeat QA denial and release success.")
        parent.update(failure)
        self.rows["PLT-01.B"] = dict(failure, items=[
            dict(status="met", ids=paths[:-1], evidence="Policy test report by service, no failed probes."),
            dict(failure, ids=paths[-1:]),
        ])
        summary = self.check()["population"]["PLT-01"]
        self.assertEqual((summary["discovered"], summary["with_gap"]), (10_000, 1))
        self.rows["PLT-01.B"]["items"].pop()
        with self.assertRaisesRegex(ValueError, "missing items.*service-9999"):
            self.check()

    def test_chapter_counts_standalone_mechanism_faults_and_retains_uncertainty(self):
        work = plan([2])
        checks = {key: dict(status="unverified", evidence="Only a patch visible.", next="Compare the full tree.")
                  for key in work["checks"]}
        checks["ENG-M11"] = dict(status="gap", evidence="Handler owns unrelated features.",
                                 next="Extract the decision and test both callers.",
                                 features=[dict(name="delivery", entry="checkout.py", folder=None, test="test_cart.py")])
        report = dict(work, revision="r1", checks=checks)
        for status in ("unverified", "gap"):
            checks["CH-02"]["status"] = status
            result = validate(report, work, "r1")
            self.assertEqual(result["gap"], 2)
            self.assertEqual(result["population"]["CH-02"]["status"], "gap")
            self.assertTrue(result["unresolved"])

    def test_feature_names_reconcile_to_design_inventory(self):
        work = plan([2])
        checks = {key: dict(status="unverified", evidence="Missing history.", next="Inspect the base.")
                  for key in work["checks"]}
        population = ["feature:delivery/web", "feature:delivery/jobs", "port:mail"]
        checks["CH-02"].update(coverage="complete", sources={"routes": population[:1], "jobs": population[1:]})
        for key, row in checks.items():
            if "." in key:
                row["ids"] = population
        features = [dict(name=f"delivery/{zone}", entry=f"{zone}/checkout.py",
                         folder=f"{zone}/delivery", test=f"{zone}/delivery/test_public.py")
                    for zone in ("web", "jobs")]
        checks["ENG-M11"] = dict(status="met", features=features, evidence="Both owners have boundary tests.")
        report = dict(work, revision="r1", checks=checks)
        self.assertEqual(validate(report, work, "r1")["met"], 1)
        for broken in (features[:1], features + [dict(features[0], name="extra")], features * 2):
            checks["ENG-M11"]["features"] = broken
            with self.assertRaisesRegex(ValueError, "ENG-M11"):
                validate(report, work, "r1")

        checks["ENG-M11"] = dict(status="out_of_scope", evidence="No known features.")
        with self.assertRaisesRegex(ValueError, "cannot exclude"):
            validate(report, work, "r1")

    def test_only_explicit_nonfeatures_or_empty_inventories_allow_exclusion(self):
        work = plan([2])
        for ids in ([], ["port:mail"], ["delivery"], ["feature:delivery"],
                    ["port:mail", "delivery"], ["feature:delivery", "delivery"]):
            with self.subTest(ids=ids):
                rows = {k: dict(status="out_of_scope", evidence="Only a shared port is in scope.")
                        for k in work["checks"]}
                rows["CH-02"].update(coverage="complete", sources={"export": ids})
                for key in rows:
                    if "." in key and ids:
                        rows[key].update(ids=ids)
                report = dict(work, revision="r", checks=rows)
                if ids in ([], ["port:mail"]):
                    self.assertEqual(validate(report, work, "r")["out_of_scope"], len(rows))
                else:
                    with self.assertRaisesRegex(ValueError, "ENG-M11"):
                        validate(report, work, "r")

    def test_feature_absence_and_inaccessible_owner_can_coexist(self):
        work = plan([2])
        rows = {key: dict(status="met", evidence="Caller tests ran.") for key in work["checks"]}
        for key, row in rows.items():
            if "." in key:
                row["ids"] = ["delivery", "billing"]
        gap = dict(status="gap", evidence="Delivery split across handlers.", next="Test a single owner.")
        rows["CH-02"] = dict(gap, coverage="complete", sources={"routes": ["delivery", "billing"]})
        delivery = dict(name="delivery", entry="order.py", folder=None, test="test_order.py")
        billing = dict(name="billing", entry="bill.py", open="Inspect the inaccessible package and tests.")
        rows["ENG-M11"] = dict(gap, features=[delivery, billing])
        report = dict(work, revision="r", checks=rows)
        result = validate(report, work, "r")
        chapter = result["population"]["CH-02"]
        self.assertTrue(result["unresolved"])
        self.assertEqual((chapter["status"], chapter["with_gap"], chapter["with_unknown"]), ("gap", 1, 1))
        billing["open"] = " "
        with self.assertRaisesRegex(ValueError, "needs open"):
            validate(report, work, "r")
        del billing["open"]
        billing.update(folder="billing/", test="test_bill.py")
        rows["ENG-M11"]["status"] = "unverified"
        with self.assertRaisesRegex(ValueError, "needs folder"):
            validate(report, work, "r")
        rows["ENG-M11"].update(gap, evidence="A caller bypasses the known owner.")
        delivery["folder"] = "delivery/"
        self.assertFalse(validate(report, work, "r")["unresolved"])
        rows["ENG-M11"]["status"] = "met"
        billing["open"] = "Find proof the second caller uses the package."
        del billing["test"]
        with self.assertRaisesRegex(ValueError, "cannot pass with open"):
            validate(report, work, "r")

    def test_assessment_examples_match_their_selected_plan(self):
        for book, reading in (("engineering", 8), ("agent-platforms", 5), ("measurement-adoption", 2)):
            skill = publication.ROOT / ".agents/skills" / f"audit-{book}"
            guide = (skill / "references/assessment.md").read_text(encoding="utf8")
            excerpt = guide.split("```json\n", 1)[1].split("```", 1)[0]
            checks = json.loads(excerpt, object_pairs_hook=unique)
            parent = next(key for key in checks if "." not in key)
            found = sorted({item for ids in checks[parent]["sources"].values() for item in ids or []})
            work = plan([reading], book)
            for key in work["checks"].keys() - checks.keys():
                row = dict(status="unverified", evidence="Outside this excerpt.", next="Request the trace.")
                if "." in key:
                    row.update(ids=found)
                checks[key] = row
            summary = validate(dict(work, revision="abc", checks=checks), work, "abc")
            self.assertTrue(summary["unresolved"])
            self.assertEqual(summary["population"][parent]["with_gap"], 1)
