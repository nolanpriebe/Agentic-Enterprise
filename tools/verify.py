"""Run the same checks locally and in CI."""

import argparse
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Git revision to compare against")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    checks = [
        ["tools/handbook.py", "check"],
        ["evaluations/benchmark.py"],
        ["-m", "unittest", "discover", "-s", "tools", "-t", "."],
        ["-m", "unittest", "discover", "-s", "evaluations"],
    ]
    if args.base:
        # Use the previous ID guard even if this change edits or deletes it.
        path = f"{args.base}:tools/check_base.py"
        if subprocess.run(["git", "cat-file", "-e", path], cwd=root, stderr=subprocess.DEVNULL).returncode == 0:
            guard = subprocess.check_output(["git", "show", path], cwd=root)
            result = subprocess.run([sys.executable, "-I", "-", args.base], input=guard, cwd=root)
            if result.returncode:
                return result.returncode
        checks.append(["tools/check_base.py", args.base])

    for check in checks:
        result = subprocess.run([sys.executable, *check], cwd=root)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
