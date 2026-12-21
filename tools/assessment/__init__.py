"""Select audit work from one handbook and account for each result."""
import argparse
import json
from pathlib import Path
import sys

from .. import publication


def plan(chapters=(), book="engineering"):
    questions = publication.book_audits(book)
    if book == "engineering":
        questions = {"CH-" + n: fields for n, fields in questions.items()}
    by_chapter = {f"{n:02}": key for n, key in enumerate(questions, 1)}
    requested = {str(c).zfill(2) for c in chapters} or set(by_chapter)
    if unknown := requested - by_chapter.keys():
        raise ValueError(f"Unknown chapters: {sorted(unknown)}")
    items = publication.mechanisms() if book == "engineering" else {}
    work = {}
    for number in sorted(requested):
        chapter = by_chapter[number]
        work[chapter] = questions[chapter]
        for key, item in items.items():
            if item["chapter"] == number:
                work[key] = {"title": item["title"], "audit": item["audit"]}
    result = {"version": publication.version(publication.book_path(book)), "checks": work}
    if book != "engineering":
        result["book"] = book
    return result


def required(record, field, key):
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} needs {field}")
    return value


def validate(report, expected, revision):
    """Completeness and traceability only. A reader still has to check the evidence."""
    if not isinstance(report, dict) or report.get("version") != expected["version"]:
        raise ValueError("Supply the current handbook version")
    if "book" in report and report["book"] != expected.get("book", "engineering"):
        raise ValueError("Report book must match the selected handbook")
    if not revision.strip() or report.get("revision") != revision:
        raise ValueError("Results must cover the requested target revision")
    rows = report.get("checks")
    if not isinstance(rows, dict):
        raise ValueError("Supply checks keyed by the IDs in the plan")
    if missed := expected["checks"].keys() - rows.keys():
        raise ValueError(f"Missing checks: {', '.join(sorted(missed))}")
    if extra := rows.keys() - expected["checks"].keys():
        raise ValueError(f"Unexpected checks: {', '.join(sorted(extra))}")
    counts = dict(met=0, gap=0, unverified=0, out_of_scope=0)
    for key, row in rows.items():
        if not isinstance(row, dict) or row.get("status") not in tuple(counts):
            raise ValueError(f"{key} needs a valid status")
        status = row["status"]
        counts[status] += 1
        required(row, "evidence", key)
        if status in ("gap", "unverified"):
            required(row, "next", key)
        if key == "ENG-M11" and status in ("met", "gap"):
            features = row.get("features")
            if not isinstance(features, list) or not features:
                raise ValueError("ENG-M11 needs a feature inventory")
            for feature in features:
                if not isinstance(feature, dict):
                    raise ValueError("ENG-M11 needs named features")
                for field in ("name", "entry", "test"):
                    required(feature, field, key)
                if status == "met" or feature.get("folder", "") is not None:
                    required(feature, "folder", key)
    return counts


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
    layout = commands.add_parser("plan", description="Print JSON with the handbook version and checks by ID.")
    check = commands.add_parser("check", description=(
        "Read JSON with version, revision and checks by plan ID. An optional book must match --book. "
        "Each check needs status and evidence. Include next for gap and unverified. "
        "Print coverage counts only. Review the evidence separately."))
    for cmd in (layout, check):
        cmd.add_argument("--book", choices=publication.BOOKS, default="engineering", help="Defaults to engineering.")
        cmd.add_argument("--chapter", action="append", default=[], help="Limit to a chapter. Repeatable.")
    check.add_argument("--revision", required=True)
    check.add_argument("file", nargs="?", default="-", help="JSON file, or stdin by default")
    args = parser.parse_args()
    try:
        expected = plan(args.chapter, book=args.book)
        if args.command == "plan":
            print(json.dumps(expected, indent=2))
            return
        data = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf8")
        counts = validate(json.loads(data, object_pairs_hook=unique), expected, args.revision)
        summary = {"scope": args.chapter or "full", "coverage_only": True, **counts}
        if "book" in expected:
            summary["book"] = expected["book"]
        print(json.dumps(summary))
    except (ValueError, OSError) as error:
        parser.error(str(error))
