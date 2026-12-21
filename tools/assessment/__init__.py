"""Plan a read-only assessment and reconcile its reported evidence."""
import argparse
import json
from pathlib import Path
import sys

from .. import publication


def plan(chapters=(), book="engineering"):
    # Read each chapter once so its parent and procedures come from the same text.
    parents, procedures, capabilities = publication.audit_content(book)
    if book == "engineering":
        parents = {"CH-" + n: fields for n, fields in parents.items()}
    by_chapter = {f"{n:02}": key for n, key in enumerate(parents, 1)}
    requested = {str(c).zfill(2) for c in chapters} or set(by_chapter)
    if unknown := requested - by_chapter.keys():
        raise ValueError(f"Unknown chapters: {sorted(unknown)}")
    mechanisms = publication.mechanisms() if book == "engineering" else {}
    work = {}
    for number in sorted(requested):
        chapter = by_chapter[number]
        # Only the catalog retains the legacy decision/inspect/gap/accept labels.
        work[chapter] = {"capability": capabilities[chapter]}
        work[chapter].update((name, parents[chapter][alias]) for name, alias in publication.AUDIT_FIELDS.items())
        work.update((key, fields) for key, fields in procedures.items() if key.startswith(chapter + "."))
        for key, item in mechanisms.items():
            if item["chapter"] == number:
                work[key] = {"parent": chapter, "title": item["title"], "audit": item["audit"]}
    result = {"version": publication.version(publication.book_path(book)), "checks": work}
    if book != "engineering":
        result["book"] = book
    return result


def required(record, field, key):
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} needs {field}")
    return value


# A confirmed failure survives a missing record elsewhere. A success cannot
# cancel an unknown. An exclusion contributes no verdict about applicable work.
STATUSES = ("gap", "unverified", "met", "out_of_scope")


def verdict(row, key):
    if not isinstance(row, dict) or row.get("status") not in STATUSES:
        raise ValueError(f"{key} needs a valid status")
    status = row["status"]
    required(row, "evidence", key)
    if status in ("gap", "unverified"):
        required(row, "next", key)
    if "open" in row:
        if status != "gap":
            raise ValueError(f"{key} can add an open question only alongside a gap")
        required(row, "open", key)
    return status


def roll_up(row, key, statuses, blocked=False):
    expected = next(s for s in STATUSES if s in statuses)
    if row.keys() == {"items"}:
        return expected
    # Older reports can have a standalone mechanism gap and no chapter inventory.
    # Count the gap in the chapter verdict even when discovery was unverified.
    if row["status"] != expected and not (blocked and row["status"] == "unverified"):
        raise ValueError(f"{key} must report {expected} from its results and coverage")
    return expected


def feature_ids(population):
    """Plain IDs are features too. Only an explicit other kind denotes a nonfeature."""
    result = {}
    for item in population or ():
        kind, colon, name = item.partition(":")
        if colon and (not kind.strip() or not name.strip()):
            raise ValueError(f"ENG-M11 invalid inventory ID {item}")
        if colon and kind != "feature":
            continue
        name = name if colon else item
        if name in result:
            raise ValueError(f"ENG-M11 repeats feature {name}")
        result[name] = item
    return result


def check_features(row, population, affected):
    declared = feature_ids(population)
    if row["status"] == "out_of_scope" and (declared or "features" in row):
        raise ValueError("ENG-M11 cannot exclude a declared feature inventory")
    if row["status"] not in ("met", "gap") and "features" not in row:
        return
    features = row.get("features")
    if not isinstance(features, list) or not features:
        raise ValueError("ENG-M11 needs a feature inventory")
    names = []
    for feature in features:
        if not isinstance(feature, dict):
            raise ValueError("ENG-M11 needs named features")
        name = required(feature, "name", "ENG-M11")
        names.append(name)
        item = declared.get(name, name)
        if "open" in feature:
            required(feature, "open", "ENG-M11")
            if row["status"] == "met":
                raise ValueError("ENG-M11 cannot pass with open feature evidence")
            affected["unverified"].add(item)
        for field in ("entry", "test", "folder"):
            if field not in feature and "open" in feature:
                continue  # Explicitly unavailable, distinct from confirmed absence.
            if field == "folder" and feature.get(field, "") is None and row["status"] == "gap":
                affected["gap"].add(item)
            else:
                required(feature, field, "ENG-M11")
    found = identifiers(names, "ENG-M11")
    if population is not None:
        expected = declared.keys()
        if found - expected or (row["status"] != "unverified" and expected - found):
            raise ValueError(f"ENG-M11 missing features {sorted(expected - found)}, "
                             f"unexpected features {sorted(found - expected)}")


def identifiers(values, key):
    if not isinstance(values, list):
        raise ValueError(f"{key} needs a list of item IDs")
    seen = set()
    for value in values:
        if not isinstance(value, str) or not value or value.strip() != value:
            raise ValueError(f"{key} needs nonblank item IDs without outer spaces")
        if value in seen:
            raise ValueError(f"{key} repeats item {value}")
        seen.add(value)
    return seen


def discover(row, key):
    sources = row.get("sources")
    mode = row.get("coverage")
    if mode not in ("complete", "sample", "partial"):
        raise ValueError(f"{key} needs coverage of complete, sample or partial")
    if not isinstance(sources, dict) or not sources:
        raise ValueError(f"{key} needs sources mapping record references to item IDs")
    population = set()
    for source, values in sources.items():
        if not isinstance(source, str) or not source.strip():
            raise ValueError(f"{key} needs a source reference")
        if values is None:
            if mode == "complete":
                raise ValueError(f"{key} cannot claim complete coverage without {source}")
        else:
            population.update(identifiers(values, f"{key} source {source}"))
    if mode == "sample" and not population:
        raise ValueError(f"{key} needs a nonempty sample")
    return population if any(values is not None for values in sources.values()) else None


def reconcile(row, key, population, affected):
    """One observation can cover several items when they share the same proof."""
    if not population:
        if "ids" in row or "items" in row or row["status"] in ("met", "gap"):
            raise ValueError(f"{key} has no discovered items")
        return {}
    if "ids" in row and "items" in row:
        raise ValueError(f"{key} needs either ids or items")
    groups = [row] if "ids" in row else row.get("items")
    if not isinstance(groups, list) or not groups:
        raise ValueError(f"{key} needs items or ids for the discovered population")
    results = {}
    for i, group in enumerate(groups):
        label = f"{key} items[{i}]"
        status = verdict(group, label)
        if group is not row and any(k in group for k in ("items", "sources", "coverage")):
            raise ValueError(f"{label} cannot nest another inventory or item group")
        ids = identifiers(group.get("ids"), label)
        if not ids:
            raise ValueError(f"{label} needs at least one item")
        if extra := ids - population:
            raise ValueError(f"{key} unknown items: {sorted(extra)}")
        if overlap := ids & results.keys():
            raise ValueError(f"{key} repeats items: {sorted(overlap)}")
        results.update(dict.fromkeys(ids, status))
        if status in affected:
            affected[status].update(ids)
        if "open" in group:
            affected["unverified"].update(ids)
    if missing := population - results.keys():
        raise ValueError(f"{key} missing items: {sorted(missing)}")
    return results


def chapter_summary(key, rows, checks, verdicts, item_counts):
    parent = rows[key]
    children = [k for k in checks if k.startswith(key + ".")]
    mechanisms = [k for k, rule in checks.items() if rule.get("parent") == key]
    # With no access an auditor can still return the next evidence needed.
    # Standalone mechanism findings do not establish chapter coverage.
    blocked = "coverage" not in parent and "sources" not in parent
    if blocked and (parent["status"] not in ("unverified", "gap") or
                    any(verdicts.get(k) != "unverified" for k in children)):
        raise ValueError(f"{key} needs coverage and sources")
    population = None if blocked else discover(parent, key)
    affected = {"gap": set(), "unverified": set(), "out_of_scope": set()}
    if "ENG-M11" in mechanisms:
        check_features(rows["ENG-M11"], population, affected)
    for child in children:
        results = reconcile(rows[child], child, population, affected)
        if results:
            verdicts[child] = roll_up(rows[child], child, set(results.values()))
        for status in results.values():
            item_counts[status] += 1
    statuses = {verdicts[k] for k in children + mechanisms}
    mode = parent.get("coverage", "unknown")
    if mode != "complete" or any("open" in rows[k] for k in [key, *children, *mechanisms]):
        statuses.add("unverified")
    status = roll_up(parent, key, statuses, blocked)
    return {"status": status, "coverage": mode, "discovered": None if population is None else len(population),
            "unresolved": "unverified" in statuses or bool(affected["unverified"]),
            "with_gap": len(affected["gap"]), "with_unknown": len(affected["unverified"]),
            "with_exclusion": len(affected["out_of_scope"])}


def validate(report, expected, revision):
    """Check declared coverage. A reader must still verify discovery and evidence."""
    if not isinstance(report, dict) or report.get("version") != expected["version"]:
        raise ValueError("Supply the current handbook version")
    if "book" in report and report["book"] != expected.get("book", "engineering"):
        raise ValueError("Report book must match the selected handbook")
    if not revision.strip() or report.get("revision") != revision:
        raise ValueError("Results must cover the requested target revision")
    rows = report.get("checks")
    checks = expected["checks"]
    if not isinstance(rows, dict):
        raise ValueError("Supply checks keyed by the IDs in the plan")
    if missed := checks.keys() - rows.keys():
        raise ValueError(f"Missing checks: {', '.join(sorted(missed))}")
    if extra := rows.keys() - checks.keys():
        raise ValueError(f"Unexpected checks: {', '.join(sorted(extra))}")
    verdicts = {}
    parents = []
    for key, row in rows.items():
        # Only a procedure consisting solely of item observations omits its summary.
        # Validate every observation and the exact partition before deriving it.
        if "." in key and isinstance(row, dict) and row.keys() == {"items"}:
            continue
        verdicts[key] = verdict(row, key)
        if "." not in key and not key.startswith("ENG-M"):
            parents.append(key)
        elif "sources" in row or "coverage" in row:
            raise ValueError(f"{key} must use the chapter inventory")
        if "." not in key and ("items" in row or "ids" in row):
            raise ValueError(f"{key} needs item evidence under its procedures")
    item_counts = dict.fromkeys(STATUSES, 0)
    population = {key: chapter_summary(key, rows, checks, verdicts, item_counts) for key in parents}
    counts = dict.fromkeys(STATUSES, 0)
    for key in checks:
        status = population[key]["status"] if key in population else verdicts[key]
        counts[status] += 1
    excluded = [key for key in checks if verdicts[key] == "out_of_scope"]
    return {"version": expected["version"], "revision": revision, "book": expected.get("book", "engineering"),
            "discovery": "declared_only", **counts, "item_decisions": item_counts,
            "population": population, "excluded_checks": excluded,
            "unresolved": any(summary["unresolved"] for summary in population.values())}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    guide = commands.add_parser("guide", help="Browse capabilities and implementation examples.")
    guide.add_argument("id", nargs="?", help="Permanent chapter, procedure or mechanism ID")
    layout = commands.add_parser("plan", description=(
        "List the capabilities and checks for a read-only audit. Compare each capability "
        "with current practice and propose an ordered transformation roadmap."))
    check = commands.add_parser("check", description=(
        "Read JSON with version, revision and checks by plan ID. An optional book must match --book. "
        "Give status and evidence once per judgment. Include next for gap and unverified. "
        "Report coverage and sources on each chapter, then ids or items on each procedure. "
        "A procedure with only items gets its verdict from the groups. See the audit skill for examples."))
    for cmd in (layout, check):
        cmd.add_argument("--book", choices=publication.BOOKS, default="engineering", help="Defaults to engineering.")
        cmd.add_argument("--chapter", action="append", default=[], help="Limit to a reading number. Repeatable.")
    check.add_argument("--revision", required=True)
    check.add_argument("file", nargs="?", default="-", help="JSON file, or stdin by default")
    args = parser.parse_args()
    try:
        if args.command == "guide":
            print(publication.guide(args.id))
            return
        expected = plan(args.chapter, book=args.book)
        if args.command == "plan":
            print(json.dumps(expected, indent=2))
            return
        data = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf8")
        counts = validate(json.loads(data, object_pairs_hook=unique), expected, args.revision)
        summary = {"scope": args.chapter or "all_chapters", "coverage_only": True, **counts}
        print(json.dumps(summary))
    except (ValueError, OSError) as error:
        parser.error(str(error))
