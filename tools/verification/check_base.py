"""Run prior expectations against the candidate tree, including on a guard edit."""
import os
from pathlib import Path
import re
import subprocess
import sys

CATALOGUE = "handbooks/engineering/11 Reference A - Mechanism catalogue.md"


def entries(text):
    return dict(re.findall(
        r'(?m)^<a id="eng-m([0-9]+)"></a>\s+### M\1\. (.+)$', text
    ))


def check(before, after):
    old, new = entries(before), entries(after)
    if not old:
        raise ValueError("No mechanism IDs found at base")
    for number, title in old.items():
        if number not in new:
            raise ValueError(f"Restore ENG-M{number} and its matching heading")
        if new[number] != title and title in new.values() and list(old.values()).count(title) == 1:
            raise ValueError(f"Keep '{title}' at ENG-M{number}. Never reassign a permanent ID")


def chapter_ids(chapters):
    ids = {}
    for path, text in chapters:
        for anchor in re.findall(r'<a id="([a-z]+-\d+)"></a>', text):
            key = anchor.upper()
            if key in ids:
                raise ValueError(f"{path}: duplicate {key}")
            title = re.search(r"(?m)^# (?:\d+\. )?(.+)$", text)
            decision = re.search(r"(?m)^\*\*Decision\.\*\* (.+)$", text)
            ids[key] = (path.name[:2], title[1] if title else path.stem[3:],
                        decision[1] if decision else "")
    return ids


def check_owners(book, chapters):
    old = chapter_ids(chapters)
    new = chapter_ids((p, p.read_text(encoding="utf-8")) for p in book.glob("[0-9][0-9] *.md"))
    for key, prior in old.items():
        if key not in new:
            raise ValueError(f"{book}: restore {key}")
        # Moving a chapter requires its original decision as evidence of identity.
        # Revise that decision separately, where the chapter number still matches.
        if prior[0] != new[key][0] and (not prior[2] or prior[2] != new[key][2]):
            raise ValueError(f"{book}: restore the decision for {key} before moving it")
        # Allow rewrites. Catch a title or decision moved intact to another ID.
        for i in (1, 2):
            value = prior[i]
            if (value and value != new[key][i] and [v[i] for v in old.values()].count(value) == 1
                    and any(value == v[i] for v in new.values())):
                raise ValueError(f"{book}: keep '{value}' at {key}. Never reassign a permanent ID")


def check_chapters(base):
    # Discover prior owners from Git, independent of the candidate's book registry.
    names = subprocess.check_output(
        ["git", "ls-tree", "-rz", "--name-only", "--end-of-options", base, "--", "handbooks"],
        encoding="utf-8").split("\0")
    books = {}
    for path in map(Path, names):
        if path.match("handbooks/*/[0-9][0-9] *.md"):
            text = subprocess.check_output(
                ["git", "show", "--end-of-options", f"{base}:{path.as_posix()}"], encoding="utf-8")
            books.setdefault(path.parent, []).append((path, text))
    for book, chapters in books.items():
        check_owners(book, chapters)


def base_tests(base):
    # Run each historical test as a separate program. Resolve its paths against
    # this checkout, even if the candidate renamed or deleted the test file.
    paths = ("evaluations/test_layout.py", "evaluations/benchmark.py", "evaluations/test_cli.py")
    available = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "--end-of-options", base, "--", *paths], text=True).splitlines()
    for path in paths:
        if path not in available:
            continue  # The first version predates this check.
        source = subprocess.check_output(["git", "show", "--end-of-options", f"{base}:{path}"])
        program = f"__file__ = {path!r}\n".encode() + source
        if path.startswith("evaluations/test_"):
            program += b"\nimport unittest\nunittest.main()\n"
        print(f"Base check {base[:12]} {path}", flush=True)
        subprocess.run([sys.executable, "-I", "-"], input=program, check=True,
                       env=dict(os.environ, HANDBOOK_OFFLINE="1"))


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python tools/verification/check_base.py BASE")
    try:
        before = subprocess.check_output(
            ["git", "show", "--end-of-options", f"{sys.argv[1]}:{CATALOGUE}"],
            encoding="utf-8",
        )
        check(before, Path(CATALOGUE).read_text(encoding="utf-8"))
        check_chapters(sys.argv[1])
        base_tests(sys.argv[1])
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except (OSError, ValueError) as error:
        sys.exit(f"Handbook base check: {error}")


if __name__ == "__main__":
    main()
