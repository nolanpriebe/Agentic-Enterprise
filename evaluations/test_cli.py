import json
import os
from pathlib import Path
import subprocess
import sys
import shutil
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile


class CliTests(unittest.TestCase):
    def test_release_from_another_directory(self):
        root = Path(__file__).resolve().parents[1]
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        repo = Path(temp.name) / "copy"
        for folder in ("tools", "handbooks", ".agents", ".github", "research", "evaluations"):
            ignored = ("inbox",) if folder == "research" else ()
            shutil.copytree(root / folder, repo / folder, ignore=shutil.ignore_patterns("__pycache__", *ignored))

        for page in root.glob("*.md"):
            shutil.copyfile(page, repo / page.name)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        script = str(repo / "tools/handbook.py")

        def run(*args):
            return subprocess.check_output([sys.executable, script, *args], text=True).strip()

        version_file = "handbooks/engineering/VERSION"
        version = (repo / version_file).read_text(encoding="utf-8").strip()
        summary = run("check")
        catalog = json.loads(run("catalog"))
        self.assertEqual(catalog["version"], version)
        self.assertTrue(catalog["mechanisms"]["ENG-M11"]["audit"])
        self.assertEqual(len(catalog["chapters"]), 10)
        for chapter in catalog["chapters"].values():
            self.assertEqual(set(chapter), {"decision", "inspect", "gap", "accept"})
        for chapter in catalog["chapters"]:
            self.assertIn(f"CH-{chapter}.A", catalog["procedures"])
            self.assertIn(f"CH-{chapter}.B", catalog["procedures"])
        for fields in catalog["procedures"].values():
            self.assertEqual(set(fields), {"title", "trace", "flag", "keep", "fix"})
        self.assertIn(f"Engineering {version}: {len(catalog['mechanisms'])} IDs checked", summary)

        combined = repo / "dist" / "agentic-enterprise.zip"
        self.assertEqual(Path(run("pack", "--book", "all")), combined)
        with ZipFile(combined) as package:
            self.assertIn(".agents/skills/audit-enterprise/SKILL.md", package.namelist())
            shared = Path(temp.name) / "combined"
            package.extractall(shared)
        command = [sys.executable, "-I", "-X", "utf8", str(shared / "tools/audit.py"), "guide"]
        guide = subprocess.check_output(command, encoding="utf-8")
        for key in ("CH-07", "MEA-06", "PLT-09"):
            self.assertIn(f"**{key}**", guide)
        self.assertIn("#plt-09a-", subprocess.check_output([*command, "PLT-09.A"], encoding="utf-8"))

        archive = repo / "dist" / f"engineering-{version}.zip"
        self.assertEqual(Path(run("pack")), archive)
        with ZipFile(archive) as package:
            self.assertEqual(package.read(version_file), (repo / version_file).read_bytes())
            unpacked = Path(temp.name) / "portable"
            package.extractall(unpacked)
        audit = [sys.executable, str(unpacked / "tools/audit.py")]
        self.assertIn("#eng-m35", subprocess.check_output(
            [sys.executable, "-I", "-X", "utf8", audit[1], "guide", "ENG-M35"], encoding="utf-8"))
        unavailable = subprocess.run([*audit, "guide", "PLT-09"], capture_output=True)
        self.assertNotEqual(unavailable.returncode, 0)
        plan = json.loads(subprocess.check_output([*audit, "plan", "--chapter", "2"], text=True))
        self.assertIn("ENG-M11", plan["checks"])
        self.assertEqual(plan["checks"]["CH-02"]["capability"], catalog["capabilities"]["CH-02"])
        self.assertEqual(plan["checks"]["CH-02.A"], catalog["procedures"]["CH-02.A"])
        self.assertEqual(plan["checks"]["CH-02"]["inventory"], catalog["chapters"]["02"]["inspect"])
        self.assertNotIn("CH-01.A", plan["checks"])
        self.assertEqual(plan["version"], version)
        rows = {key: {"status": "unverified", "evidence": "No target", "next": "Read source"}
                for key in plan["checks"]}
        args = [*audit, "check", "--chapter", "2", "--revision", "abc"]
        data = dict(version=version, revision="abc", checks=rows)
        result = subprocess.check_output(args, input=json.dumps(data), text=True)
        summary = json.loads(result)
        self.assertEqual((summary["book"], summary["version"], summary["revision"]), ("engineering", version, "abc"))
        self.assertEqual(summary["unverified"], len(rows))
        self.assertEqual(summary["population"]["CH-02"]["coverage"], "unknown")
        child = rows.pop("CH-02.B")
        failed = subprocess.run(args, input=json.dumps(data), text=True, capture_output=True)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("Missing checks: CH-02.B", failed.stderr)
        rows["CH-02.B"] = child
        del rows["ENG-M11"]
        failed = subprocess.run(args, input=json.dumps(data), text=True, capture_output=True)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("Missing checks: ENG-M11", failed.stderr)
