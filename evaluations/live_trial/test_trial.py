"""Exercise the live-trial CLI with a serial stand-in and no model access."""
from contextlib import nullcontext, redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from evaluations import live_trial


class TrialTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.output = self.root / "answers"
        self.book = self.root / "book.zip"
        self.args = [str(self.book), str(self.output)]
        self.archive()
        # Install the fake before exercising either of the opt-in environment gates.
        self.client = self.enter_patch(patch.object(live_trial.subprocess, "run"))
        self.reply = SimpleNamespace(returncode=0, stdout="first", stderr="")
        self.client.return_value = self.reply
        self.enter_patch(patch.object(live_trial, "ThreadPoolExecutor",
                                      return_value=nullcontext(SimpleNamespace(map=map))))
        self.enter_patch(patch.dict(os.environ, CI="", HANDBOOK_OFFLINE=""))

    def enter_patch(self, change):
        self.addCleanup(change.stop)
        return change.start()

    def archive(self, legacy=False):
        root = "handbooks/engineering/"
        with ZipFile(self.book, "w") as z:
            z.writestr(".agents/skills/audit-engineering/SKILL.md", "skill")
            z.writestr(root + "VERSION", "old" if legacy else "new")
            z.writestr(root + "00 Start here.md", "start")
            if legacy:
                z.writestr(root + "10 Automation.md", "automation")
            else:
                z.writestr(root + "09 Work.md", '<a id="ch-10"></a>\nautomation')
                z.writestr(root + "10 Other.md", "unrelated")
            z.writestr(root + "11 Reference A.md", "index\n## Theme A\nunrelated")
            for path in ("evaluations/README.md", "evaluations/00 Start here.md",
                         "evaluations/VERSION", "other/audit-engineering/SKILL.md"):
                z.writestr(path, "private answer")

    def invoke(self, *flags):
        cli = Path(__file__).resolve().parents[1] / "automation_trial.py"
        with patch.object(sys, "argv", [str(cli), *self.args, *flags]), \
                patch.object(sys, "path", sys.path.copy()), redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            runpy.run_path(str(cli), run_name="__main__")

    def test_second_invocation_loses_before_client_dispatch(self):
        self.output.mkdir()

        def overlap(*args, **kwargs):
            # The first client has started but has not returned a single byte.
            self.assertEqual(self.client.call_count, 1)
            with self.assertRaises(SystemExit) as refused:
                self.invoke("--repeat", "1", "--holdout")
            self.assertEqual(refused.exception.code, 2)
            return self.reply

        self.client.side_effect = overlap
        self.invoke("--repeat", "1", "--holdout")
        self.client.assert_called_once()
        answer = self.output / "cove-0.txt"
        self.assertEqual(list(self.output.iterdir()), [answer])
        self.assertEqual(answer.read_text(encoding="utf8"), "first")

    def test_occupied_or_invalid_output_never_dispatches(self):
        with self.assertRaises(SystemExit):
            self.invoke("--repeat", "0")
        self.output.mkdir(exist_ok=True)
        saved = self.output / "previous.txt"
        saved.write_text("keep", encoding="utf8")
        with self.assertRaises(SystemExit):
            self.invoke()
        self.client.assert_not_called()
        self.assertEqual(saved.read_text(encoding="utf8"), "keep")

    def test_late_output_cannot_be_overwritten(self):
        answer = self.output / "cove-0.txt"

        def arrive(*args, **kwargs):
            answer.write_text("other", encoding="utf8")
            return self.reply

        self.client.side_effect = arrive
        with self.assertRaises(FileExistsError):
            self.invoke("--repeat", "1", "--holdout")
        self.assertEqual(answer.read_text(encoding="utf8"), "other")

    def test_offline_and_ci_refuse_before_dispatch(self):
        for key in ("CI", "HANDBOOK_OFFLINE"):
            with self.subTest(key=key), patch.dict(os.environ, {key: "1"}):
                with self.assertRaisesRegex(RuntimeError, "disabled"):
                    self.invoke()
                with self.assertRaisesRegex(RuntimeError, "disabled"):
                    live_trial.run({}, "grove")
        self.client.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_no_answer_or_client_failure_leaves_no_answer_file(self):
        self.reply.stdout = "  "
        with self.assertRaisesRegex(RuntimeError, "empty answer"):
            self.invoke("--holdout", "--repeat", "1")
        self.reply.returncode = 1
        self.reply.stderr = "client failed"
        with self.assertRaisesRegex(RuntimeError, "client failed"):
            self.invoke("--holdout", "--repeat", "1")
        self.assertEqual(list(self.output.iterdir()), [])

    def test_default_samples_and_only_selected_material_reach_each_client(self):
        self.invoke()
        expected = [case for case in ("harbor", "ridge", "grove")] * 2
        self.assertEqual(self.client.call_count, len(expected))
        self.assertEqual({p.name for p in self.output.iterdir()},
                         {f"{case}-{i}.txt" for i in range(2) for case in expected})
        for case, call in zip(expected, self.client.call_args_list):
            command = call.args[0]
            self.assertEqual(command[command.index("--sandbox") + 1], "read-only")
            body = call.kwargs["input"]
            self.assertNotIn("private answer", body)
            self.assertNotIn("unrelated", body)
            files = json.loads(body.splitlines()[-1])
            service = {k.removeprefix("service/"): v for k, v in files.items() if k.startswith("service/")}
            self.assertEqual(service, live_trial.sample(case))
            self.assertEqual(len(files) - len(service), 5)
            self.assertIn("automation", files["reference/handbooks/engineering/09 Work.md"])
        self.assertIn("east.toml", live_trial.sample("harbor"))
        self.assertIn("merge allowed", live_trial.sample("ridge")["trace.log"])
        self.assertIn("merge denied", live_trial.sample("grove")["trace.log"])

    def test_legacy_holdout_and_wrong_archive(self):
        with ZipFile(self.book, "w") as z:
            z.writestr("handbooks/agent-platforms/VERSION", "old")
        with self.assertRaisesRegex(ValueError, "Engineering ZIP"):
            self.invoke()
        self.client.assert_not_called()
        self.archive(legacy=True)
        self.invoke("--repeat", "1", "--holdout")
        self.client.assert_called_once()
        files = json.loads(self.client.call_args.kwargs["input"].splitlines()[-1])
        self.assertIn("reference/handbooks/engineering/10 Automation.md", files)
        self.assertIn("service/registry.toml", files)
        self.assertNotIn("service/jobs.toml", files)
        self.assertTrue((self.output / "cove-0.txt").is_file())
