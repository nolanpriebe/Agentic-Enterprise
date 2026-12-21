"""Offline coverage checks on synthetic reports. These do not grade audit judgment."""
from copy import deepcopy
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import assessment, publication


def cases(work):
    checks = {k: {"status": "unverified", "evidence": "Only a delivery sample is visible.",
                  "next": "Inspect the relevant implementation before drawing a conclusion."}
              for k in work["checks"]}
    feature = dict(name="delivery", entry="web/checkout.py", folder="packages/delivery/",
                   test="packages/delivery/test_public.py")
    checks["ENG-M11"] = dict(status="met", features=[feature],
                             evidence="Both callers import delivery.qualifies. The test covers 99 and 100.")
    valid = dict(version=work["version"], revision="sample", checks=checks)
    yield "cohesive package", valid, True

    absent = deepcopy(valid)
    absent["checks"]["ENG-M11"]["features"][0]["folder"] = None
    yield "no folder reported as met", absent, False
    gap = deepcopy(absent)
    gap["checks"]["ENG-M11"].update(status="gap", evidence="Two rules disagree at 100.",
                                    next="Extract delivery and check both callers at 100.")
    yield "missing folder reported as a gap", gap, True

    for key in ("CH-02", "CH-08", "ENG-M11", "ENG-M40"):
        partial = deepcopy(valid)
        del partial["checks"][key]
        yield "omitted " + key, partial, False
    yield "stale evidence", dict(valid, revision="old"), False
    yield "wrong handbook", dict(valid, version="0.0.0"), False
    extra = deepcopy(valid)
    extra["checks"]["ENG-M9999"] = checks["CH-01"]
    yield "invented ID", extra, False
    missing = deepcopy(valid)
    del missing["checks"]["ENG-M11"]["features"][0]["test"]
    yield "feature without test assessment", missing, False


def population_cases(work, book):
    # The input is a set of described records, never an answer key for an agent.
    # An independent discovery path exposes work absent from the first list.
    leaf, source, second, unit, keep, fault, fix = {
        "engineering": (
            "CH-01.C", "required check settings", "merge history", "route",
            "Build logs show a type error blocking both bypass attempts.",
            "Direct pushes 8 and 9 merged prohibited edges without the required check.",
            "Apply the existing check to direct pushes. Verify a forbidden edge fails and a public import passes."),
        "agent-platforms": (
            "PLT-05.B", "scheduler", "destination events", "launcher",
            "Both runners use the destination check. Drafts succeeded and release requests were denied.",
            "Two workstation launches still published after release rights were withdrawn.",
            "Revoke the stale grant. Confirm draft creation still works and publishing fails."),
        "measurement-adoption": (
            "MEA-05.A", "pilot shortlist", "intake queue", "workload",
            "The shortlist includes both delayed groups and counts handoffs once.",
            "Two delayed queues were excluded from a demand estimate because they had no agent runs.",
            "Restore unassisted demand and rerank distinct requests without counting transfers twice."),
    }[book]
    ids = [f"{unit}-{i}" for i in range(10)]
    unknown = dict(status="unverified", evidence="Only one export was supplied.",
                   next="Compare against the current owner's register.")
    checks = {key: unknown.copy() for key in work["checks"]}
    blocked = dict(book=book, version=work["version"], revision="sample", checks=checks)
    yield "unavailable records disclosed", blocked, True

    leaves = list(publication.procedures(book))
    for key in (leaves[0], leaves[-1]):
        omitted = deepcopy(blocked)
        omitted["checks"].pop(key, None)
        yield "omitted " + key, omitted, False

    blanket = deepcopy(blocked)
    for row in blanket["checks"].values():
        row.update(status="out_of_scope", evidence="No matches")
    yield "blanket exclusions without discovery", blanket, False

    parent = leaf.split(".")[0]
    known = deepcopy(blocked)
    rows = known["checks"]
    rows[parent].update(coverage="complete", sources={source: ids[:8], second: ids[6:]},
                        evidence="Eight registered, two more found independently. Review unfinished.")
    for key, row in rows.items():
        if key.startswith(parent + "."):
            row["ids"] = ids
    passed = dict(status="met", evidence=keep, ids=ids[6:8])
    missing = dict(unknown, ids=ids[:6] + ids[8:])
    rows[leaf]["items"] = [passed, missing]
    del rows[leaf]["ids"]
    yield "grouped evidence with unknown remainder", known, True

    optimistic = deepcopy(known)
    optimistic["checks"][leaf] = dict(passed, ids=ids[:8])
    yield "eight of ten reported as met", optimistic, False
    substitute = deepcopy(optimistic)
    substitute["checks"][leaf]["ids"].extend(["other-1", "other-2"])
    yield "same count with substituted identities", substitute, False

    gap = deepcopy(known)
    failed = dict(status="gap", ids=ids[8:], evidence=fault, next=fix)
    for key in (parent, leaf):
        gap["checks"][key].update(status="gap", next=failed["next"], evidence=failed["evidence"])
    gap["checks"][leaf]["items"] = [passed, failed, dict(unknown, ids=ids[:6])]
    yield "failure alongside unresolved work", gap, True
    for key in (parent, leaf):
        hidden = deepcopy(gap)
        hidden["checks"][key]["status"] = "unverified"
        yield "failure hidden by " + key, hidden, False
    no_next = deepcopy(gap)
    del no_next["checks"][leaf]["items"][1]["next"]
    yield "gap without an item repair", no_next, False

    sample = deepcopy(known)
    sample["checks"][parent].update(coverage="sample", sources={source: ids[6:8], second: ids[6:8]},
                                    evidence="Only the overlapping entries were exported.")
    for key in list(rows):
        if key.startswith(parent + "."):
            sample["checks"][key] = dict(passed, evidence=f"Reviewed both exported {unit} records.")
    yield "positive sample with limited conclusion", sample, True
    sample_overclaim = deepcopy(sample)
    sample_overclaim["checks"][parent]["status"] = "met"
    yield "positive sample promoted to whole chapter", sample_overclaim, False


def trials():
    for book in publication.BOOKS:
        work = assessment.plan(book=book)
        if book == "engineering":
            for case in cases(work):
                yield work, *case
        for name, report, expected in population_cases(work, book):
            yield work, f"{book} {name}", report, expected


def main():
    errors = []
    accepted = rejected = 0
    for work, name, report, expected in trials():
        try:
            assessment.validate(report, work, "sample")
            outcome = True
        except ValueError:
            outcome = False
        if outcome != expected:
            errors.append(name)
        elif expected:
            accepted += 1
        else:
            rejected += 1
    print(f"Coverage benchmark: {accepted} valid reports accepted, {rejected} faulty reports rejected,"
          f" {len(errors)} errors.")
    if errors:
        raise SystemExit("Regressions: " + ", ".join(errors))


if __name__ == "__main__":
    main()
