"""Offline audit benchmark. Exercise real decisions about coverage on every verification."""
from copy import deepcopy
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import assessment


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


def main():
    work = assessment.plan()
    errors = []
    accepted = rejected = 0
    for name, report, expected in cases(work):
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
