"""Verify the outgoing commit without including local edits or private inbox files."""
import io
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def main(head, base):
    archive = subprocess.check_output(["git", "archive", "--format=zip", head])
    git = subprocess.check_output(["git", "rev-parse", "--absolute-git-dir"], text=True).strip()
    with TemporaryDirectory() as folder:
        with ZipFile(io.BytesIO(archive)) as contents:
            contents.extractall(folder)
        env = dict(os.environ, GIT_DIR=git, GIT_WORK_TREE=folder)
        command = [sys.executable, "tools/verify.py"]
        if base:
            command.extend(["--base", base])
        return subprocess.run(command, cwd=Path(folder), env=env).returncode


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
