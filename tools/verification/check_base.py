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
        base_tests(sys.argv[1])
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
    except (OSError, ValueError) as error:
        sys.exit(f"{CATALOGUE}: {error}")


if __name__ == "__main__":
    main()
