from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import runpy
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile


class CliTests(unittest.TestCase):
    def test_release_from_another_directory(self):
        root = Path(__file__).resolve().parents[1]
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        repo = Path(temp.name) / "copy"
        for folder in ("tools", "handbooks", ".agents", "research"):
            shutil.copytree(root / folder, repo / folder, ignore=shutil.ignore_patterns("__pycache__", "inbox", ".intake"))

        shutil.copyfile(root / "AGENTS.md", repo / "AGENTS.md")
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        script = str(repo / "tools/handbook.py")

        def run(action):
            with patch("sys.argv", [script, action]), redirect_stdout(StringIO()) as output:
                runpy.run_path(script, run_name="__main__")
            return output.getvalue().strip()

        version_file = "handbooks/engineering/VERSION"
        version = (repo / version_file).read_text(encoding="utf-8").strip()
        summary = run("check")
        catalog = json.loads(run("catalog"))
        self.assertEqual(catalog["version"], version)
        self.assertTrue(catalog["mechanisms"]["ENG-M11"]["audit"])
        self.assertEqual(len(catalog["chapters"]), 10)
        for chapter in catalog["chapters"].values():
            self.assertEqual(set(chapter), {"decision", "inspect", "gap", "accept"})
        self.assertIn(f"Engineering {version}: {len(catalog['mechanisms'])} IDs checked", summary)

        archive = repo / "dist" / f"engineering-{version}.zip"
        self.assertEqual(Path(run("pack")), archive)
        with ZipFile(archive) as package:
            self.assertEqual(package.read(version_file), (repo / version_file).read_bytes())