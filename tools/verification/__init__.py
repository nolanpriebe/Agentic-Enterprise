"""One verification runner for the checkout, pre-push archive and CI.

The hook and CI can run this file from the base revision on stdin.
Keep it independent of imports from the tree being checked.
"""
import argparse
import io
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def git(*args, cwd, env=None):
    return subprocess.check_output(["git", *args], cwd=cwd, env=env)


def verify(root, base, env):
    def run(*args, source=None):
        result = subprocess.run([sys.executable, *args], input=source, cwd=root, env=env)
        if result.returncode:
            raise SystemExit(result.returncode)

    if base:
        path = "tools/verification/check_base.py"
        # The previous release kept the ID guard at the root of tools.
        old = git("ls-tree", "--name-only", "-r", "--end-of-options", base, "--", path, "tools/check_base.py",
                  cwd=root, env=env).decode().splitlines()
        guard = None
        if old:
            previous = path if path in old else old[0]
            guard = git("show", "--end-of-options", f"{base}:{previous}", cwd=root, env=env)
            run("-I", "-", base, source=guard)
        if guard != (root / path).read_bytes():
            run("-I", path, base)

    run("tools/handbook.py", "check")
    run("evaluations/benchmark.py")
    run("-m", "unittest", "discover", "-s", "tools", "-t", ".")
    run("-m", "unittest", "discover", "-s", "evaluations")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Git revision that supplies the prior expectations")
    parser.add_argument("--head", help="Verify this outgoing commit in a clean directory")
    args = parser.parse_args()
    root = Path.cwd() if __file__ == "<stdin>" else Path(__file__).resolve().parents[2]
    env = dict(os.environ, HANDBOOK_OFFLINE="1")
    if not args.head:
        return verify(root, args.base, env)

    archive = git("archive", "--format=zip", args.head, cwd=root)
    with TemporaryDirectory() as folder:
        with ZipFile(io.BytesIO(archive)) as contents:
            contents.extractall(folder)
        env.update(GIT_DIR=git("rev-parse", "--absolute-git-dir", cwd=root).decode().strip(),
                   GIT_WORK_TREE=folder)
        verify(Path(folder), args.base, env)


if __name__ == "__main__":
    main()
