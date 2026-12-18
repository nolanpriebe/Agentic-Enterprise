"""Check permanent mechanism IDs against Git without importing the proposed validator."""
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


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python tools/check_base.py BASE")
    try:
        before = subprocess.check_output(
            ["git", "show", "--end-of-options", f"{sys.argv[1]}:{CATALOGUE}"],
            encoding="utf-8",
        )
        check(before, Path(CATALOGUE).read_text(encoding="utf-8"))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"{CATALOGUE}: {error}")


if __name__ == "__main__":
    main()
