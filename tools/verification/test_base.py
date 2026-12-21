"""A proposed change must still satisfy the prior revision's checks."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from tools.verification import check_base


class BaseTests(unittest.TestCase):
    def test_prior_chapter_owners_survive_a_rewrite_but_not_a_swap(self):
        for slug, prefix in (("agent-platforms", "plt"), ("measurement-adoption", "mea")):
            with self.subTest(book=slug), TemporaryDirectory() as tmp:
                book = Path(tmp) / "handbooks" / slug
                book.mkdir(parents=True)
                first, second = book / "01 First.md", book / "02 Second.md"
                one = f'# 1. First\n<a id="{prefix}-01"></a>\n**Decision.** Which task?\n'
                two = f'# 2. Second\n<a id="{prefix}-02"></a>\n**Decision.** Which result?\n'
                prior = [(first, one), (second, two)]

                first.write_text(one.replace("First", "Reworded").replace("task", "request"))
                second.write_text(two)
                check_base.check_owners(book, prior)
                first.write_text(one.replace("task", "result"))
                second.write_text(two.replace("result", "task"))
                with self.assertRaisesRegex(ValueError, "Never reassign"):
                    check_base.check_owners(book, prior)
                first.write_text(two.replace("# 2.", "# 1."))
                second.write_text(one.replace("# 1.", "# 2."))
                check_base.check_owners(book, prior)
                second.write_text(one.replace("task", "request"))
                with self.assertRaisesRegex(ValueError, "restore the decision"):
                    check_base.check_owners(book, prior)
                second.write_text(two)
                first.unlink()
                with self.assertRaisesRegex(ValueError, "restore " + prefix.upper() + "-01"):
                    check_base.check_owners(book, prior)

    def test_procedures_survive_rewording_and_chapter_moves_but_not_removal_or_reuse(self):
        with TemporaryDirectory() as tmp:
            book = Path(tmp)
            first = book / "01 First.md"
            one = '# 1. First\n<a id="ch-07"></a>\n## Audit\n\n**Scope.** Request paths.\n'
            a = '\n### CH-07.A Check callers\n\n**Trace.** Read the routes.\n'
            b = '\n### CH-07.B Check jobs\n\n**Trace.** Read the schedule.\n'
            prior = [(first, one + a + b)]
            first.write_text(one + a.replace("callers", "routes") + b)
            check_base.check_owners(book, prior)
            for broken, error in [
                (one + a, "restore CH-07.B"),
                (one + a + b + b, "duplicate CH-07.B"),
                (one + a + b.replace("CH-07", "CH-01"), "restore CH-01.B"),
                (one + a.replace("callers", "jobs") + b.replace("jobs", "callers"), "Never reassign"),
                (one + a.replace("routes", "schedule") + b.replace("schedule", "routes"), "Never reassign"),
            ]:
                first.write_text(broken)
                with self.assertRaisesRegex(ValueError, error):
                    check_base.check_owners(book, prior)
            first.write_text(one + a + b + b.replace("CH-07.B", "CH-07.C"))
            version = book / "VERSION"
            version.write_text("0.9.0")
            with self.assertRaisesRegex(ValueError, "bump VERSION"):
                check_base.check_owners(book, prior, "0.9.0")
            version.write_text("0.10.0")
            check_base.check_owners(book, prior, "0.9.0")
            first.unlink()
            second = book / "02 First.md"
            second.write_text(one + a + b)
            check_base.check_owners(book, prior)
            second.write_text(one.replace("paths", "types") + a + b)
            with self.assertRaisesRegex(ValueError, "restore the decision"):
                check_base.check_owners(book, prior)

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
