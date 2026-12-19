"""A proposed change must still satisfy the prior revision's checks."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class BaseTests(unittest.TestCase):
    def test_removed_or_weakened_expectations_still_run(self):
        source = Path(__file__).resolve().parents[2]
        # Pre-push can supply the real repository's Git paths. Isolate the fixture.
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        with TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root, env=env, text=True).strip()

            git("init", "-q")
            git("config", "core.autocrlf", "false")
            catalog = root / "handbooks/engineering/11 Reference A - Mechanism catalogue.md"
            catalog.parent.mkdir(parents=True)
            catalog.write_text('<a id="eng-m1"></a>\n### M1. Example\n')
            layout = root / "evaluations/test_layout.py"
            layout.parent.mkdir()
            layout.write_bytes((source / "evaluations/test_layout.py").read_bytes())
            benchmark = root / "evaluations/benchmark.py"
            benchmark.write_text("from pathlib import Path\n"
                                 "if Path('answer').read_text() != '42': raise SystemExit('wrong answer')\n")
            git("add", ".")
            base = git("write-tree")

            def check():
                return subprocess.run([sys.executable, "-I", source / "tools/verification/check_base.py", base],
                                      env=env, cwd=root, capture_output=True, text=True)

            layout.unlink()
            benchmark.write_text("pass\n")
            answer = root / "answer"
            answer.write_text("42")
            tools = root / "tools"
            tools.mkdir()
            good = check()
            self.assertEqual(good.returncode, 0, good.stderr)
            loose = tools / "loose.py"
            loose.write_text("def main(): pass\n")
            failure = check()
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn("loose.py", failure.stderr)
            loose.unlink()
            answer.write_text("43")
            failure = check()
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn("wrong answer", failure.stderr)
