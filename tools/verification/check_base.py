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
            audit = text.partition("\n## Audit\n")[2] or text
            decision = re.search(r"(?m)^\*\*(?:Decision|Scope)\.\*\* (.+)$", audit)
            ids[key] = (path.name[:2], title[1] if title else path.stem[3:],
                        decision[1] if decision else "")
    return ids


def procedure_ids(chapters):
    """Read IDs independently so a changed parser cannot hide a removed test."""
    ids = {}
    for path, text in chapters:
        audit = text.partition("\n## Audit\n")[2]
        for block in re.split(r"(?m)^### ", audit)[1:]:
            header = re.match(r"([A-Z]+-\d{2}\.[A-Z]) (.+)", block)
            if not header:
                continue
            key, title = header.groups()
            if f'<a id="{key.split(".")[0].lower()}"></a>' not in text:
                raise ValueError(f"{path}: restore {key} under its original chapter ID")
            if key in ids:
                raise ValueError(f"{path}: duplicate {key}")
            trace = re.search(r"(?m)^\*\*Trace\.\*\* (.+)$", block)
            ids[key] = (key.split(".")[0], title.strip(), trace[1].strip() if trace else "")
    return ids


def check_owners(book, chapters, version=None):
    chapters = list(chapters)
    current = [(p, p.read_text(encoding="utf-8")) for p in book.glob("[0-9][0-9] *.md")]
    old, new = chapter_ids(chapters), chapter_ids(current)
    tests, proposed = procedure_ids(chapters), procedure_ids(current)
    check_ids(book, old, new)
    check_ids(book, tests, proposed)
    if version and (new.keys() != old.keys() or proposed.keys() != tests.keys()):
        current_version = (book / "VERSION").read_text(encoding="utf-8").strip()
        if tuple(map(int, current_version.split("."))) <= tuple(map(int, version.split("."))):
            raise ValueError(f"{book}: bump VERSION when adding permanent audit IDs")


def check_ids(book, old, new):
    for key, prior in old.items():
        if key not in new:
            raise ValueError(f"{book}: restore {key}")
        # Moving a chapter requires its original decision as evidence of identity.
        # Revise that decision separately, where the chapter number still matches.
        if prior[0] != new[key][0] and (not prior[2] or prior[2] != new[key][2]):
            raise ValueError(f"{book}: restore the decision for {key} before moving it")
        # Allow rewrites. Catch a unique title, decision, scope or trace moved intact.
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
        version_path = (book / "VERSION").as_posix()
        version = None
        if version_path in names:
            version = subprocess.check_output(
                ["git", "show", "--end-of-options", f"{base}:{version_path}"], encoding="utf-8").strip()
        check_owners(book, chapters, version)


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
