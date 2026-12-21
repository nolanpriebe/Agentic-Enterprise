import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools import publication as h


class HandbookTests(unittest.TestCase):
    def test_questions_follow_the_source(self):
        text = h.read(next(h.BOOK.glob("11 *.md")))
        before = h.catalog(text)
        updated = text.replace(before["ENG-M11"]["audit"], "Follow a checkout route.", 1)
        after = h.catalog(updated)
        self.assertEqual(after["ENG-M11"]["audit"], "Follow a checkout route.")
        self.assertEqual(before["ENG-M12"], after["ENG-M12"])

    def test_missing_duplicate_and_mismatched_ids_fail(self):
        text = h.read(next(h.BOOK.glob("11 *.md")))
        for broken in [text.replace('id="eng-m11"', 'id="eng-m12"'),
                       text.replace("ENG-M11 · Audit.", "ENG-M12 · Audit."),
                       text.replace("**Proof.**", "Missing", 1),
                       text.replace("[M11](#eng-m11)", "[M11](#eng-m10)")]:
            with self.subTest():
                with self.assertRaises(ValueError):
                    h.catalog(broken)

    def test_source_identity(self):
        index = h.read(h.RESEARCH)
        for url in ["https://youtu.be/O_zcc6Xl12g?t=10",
                    "https://m.youtube.com/watch?v=O_zcc6Xl12g&utm_source=share",
                    "https://twitter.com/0xSoural/status/2121966479369212299?s=20"]:
            self.assertEqual(len(h.lookup(url, index)), 1)
        self.assertFalse(h.lookup("https://youtu.be/11111111111", index))
        self.assertNotEqual(h.source_key("https://example.org/watch?v=one"),
                            h.source_key("https://example.org/watch?v=two"))

    def test_package_matches_source_and_excludes_answer_key(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "release.zip"
            h.pack(path)
            first = path.read_bytes()
            h.pack(path)
            self.assertEqual(first, path.read_bytes())
            with ZipFile(path) as archive:
                names = archive.namelist()
                self.assertTrue(all(n.startswith(("handbooks/engineering/", ".agents/", "research/", "tools/"))
                                    for n in names))
                self.assertIn(".agents/skills/audit-engineering/SKILL.md", names)
                figures = {p.relative_to(h.ROOT).as_posix() for p in (h.BOOK / "figures").iterdir()
                           if p.suffix in {".png", ".svg"}}
                self.assertEqual({n for n in names if n.endswith((".png", ".svg"))}, figures)
                self.assertEqual(archive.read("handbooks/engineering/VERSION").decode().strip(),
                                 h.version())
                for name in names:
                    self.assertEqual(archive.read(name), (h.ROOT / name).read_bytes())

    def test_export_is_serializable(self):
        result = json.loads(json.dumps(h.check()))
        self.assertTrue(all(result[f"ENG-M{i}"]["proof"] for i in range(1, 41)))


if __name__ == "__main__":
    unittest.main()
