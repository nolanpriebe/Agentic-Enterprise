import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from tools import publication as h


class CatalogTests(unittest.TestCase):
    def test_chapter_figures_need_descriptions_sources_and_data(self):
        image = "![A retry reuses the first request ID.](figures/retry.svg)"
        source = "<sub>Source · [Retry policy](#retry-policy) · One request per order.</sub>"
        table = "| Attempt | ID |\n|---|:---:|\n| First | A |\n| Retry | A |"
        block = f"{image}\n\n{source}\n\n{table}"
        with TemporaryDirectory() as tmp, patch.object(h, "ROOT", Path(tmp)):
            chapter = h.ROOT / "handbooks/engineering/01 Recovery.md"
            figures = chapter.parent / "figures"
            figures.mkdir(parents=True)
            research = h.ROOT / "research/README.md"
            research.parent.mkdir()
            research.write_text("## Retry evidence\n", encoding="utf-8")
            for suffix in ("png", "svg"):
                (figures / f"retry.{suffix}").touch()

            def check(text):
                chapter.write_text(f"## Retry policy\n\n{text}\n", encoding="utf-8")
                h._check_links([chapter], set(figures.iterdir()) | {chapter, research})

            check(block + "\n\n" + block.replace(".svg", ".png"))
            check(block.replace("#retry-policy", "../../research/README.md#retry-evidence"))
            check(block.replace("#retry-policy", "https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2"))
            with self.assertRaisesRegex(ValueError, "Missing section"):
                check("`[Retry policy](#missing)`")
            for old, new, error in [
                (image, "![](figures/retry.svg)", "alt"),
                (image, "![Figure 1](figures/retry.svg)", "alt"),
                (source + "\n\n", "", "Source"),
                ("<sub>Source ·", "<sub>Source:", "Source"),
                ("Retry policy](", "Source](", "Source"),
                ("#retry-policy", "#missing", "Missing section"),
                ("#retry-policy", "../../research/README.md#missing", "Missing section"),
                ("#retry-policy", "https:///missing-host", "Source"),
                ("#retry-policy", "http://example.org/data", "Source"),
                ("#retry-policy", "01%20Recovery.md", "Source"),
                ("One request per order.", " ", "Source"),
                ("\n\n<sub>", "\n<sub>", "Source"),
                ("</sub>\n\n", "</sub>\n", "table"),
                (table, "| Just prose |", "table"),
                ("|---|:---:|", "| Attempt | ID |", "table"),
                (table, "| Attempt | ID |\n|---|---|", "table"),
            ]:
                with self.subTest(old=old, new=new), self.assertRaisesRegex(ValueError, error):
                    check(block + "\n\n" + block.replace(old, new))

    def test_portable_books_include_svg_and_png(self):
        with TemporaryDirectory() as tmp, patch.object(h, "BOOK", Path(tmp) / "engineering"):
            for slug in h.BOOKS:
                figures = h.book_path(slug) / "figures"
                figures.mkdir(parents=True)
                for suffix in ("png", "svg"):
                    (figures / f"retry.{suffix}").touch()
                self.assertTrue(set(figures.iterdir()).issubset(h.bundle(slug)))

    def test_repository_check_reports_every_book(self):
        summary = subprocess.check_output([sys.executable, h.ROOT / "tools/handbook.py", "check"], text=True)
        for slug in h.BOOKS:
            self.assertIn(f"{slug} {h.version(h.book_path(slug))}:", summary.lower())

    def test_each_catalog_and_zip_stand_alone(self):
        for slug, prefix in (("agent-platforms", "PLT"), ("measurement-adoption", "MEA")):
            with self.subTest(book=slug), TemporaryDirectory() as tmp:
                root = Path(tmp)
                for path in [*h.bundle(slug), h.ROOT / "tools/handbook.py"]:
                    dest = root / path.relative_to(h.ROOT)
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(path, dest)

                def run(command):
                    return subprocess.check_output(
                        [sys.executable, "-I", root / "tools/handbook.py", command, "--book", slug],
                        text=True).strip()

                count = 9 if prefix == "PLT" else 7
                self.assertIn(f"{slug} {h.version(h.book_path(slug))}: {count} IDs checked", run("check"))
                data = json.loads(run("catalog"))
                self.assertEqual(data["book"], slug)
                self.assertEqual(sorted(data["chapters"]), [f"{prefix}-{n:02}" for n in range(1, count + 1)])
                for fields in data["chapters"].values():
                    self.assertEqual(set(fields), {"decision", "inspect", "gap", "accept"})
                archive = Path(run("pack"))
                self.assertEqual(archive, root / "dist" / f"{slug}-{data['version']}.zip")
                with ZipFile(archive) as package:
                    names = package.namelist()
                    self.assertEqual({n.split("/")[1] for n in names if n.startswith("handbooks/")}, {slug})
                    self.assertEqual([n for n in names if n.startswith(".agents/")],
                                     [f".agents/skills/audit-{slug}/SKILL.md"])
                    self.assertEqual([n for n in names if n.startswith("research/")], ["research/README.md"])
                    self.assertIn("tools/audit.py", names)
                other = root / "handbooks/engineering/VERSION"
                other.parent.mkdir()
                other.write_text("0.5.0")
                with (root / "research/README.md").open("a", encoding="utf-8") as index:
                    index.write("\n[Other book](../handbooks/engineering/VERSION)\n")
                with self.assertRaisesRegex(ValueError, "broken portable link"):
                    with patch.multiple(h, ROOT=root, BOOK=other.parent, RESEARCH=root / "research/README.md"):
                        h.check(slug)

    def test_bad_chapter_data_cannot_silently_change_a_plan(self):
        slug = "agent-platforms"
        with TemporaryDirectory() as tmp:
            book = shutil.copytree(h.book_path(slug), Path(tmp) / slug)
            chapter = next(book.glob("05 *.md"))
            original = h.read(chapter)
            with patch.object(h, "BOOK", book.parent / "engineering"):
                for broken in [original.replace("plt-01", "plt-02"),
                               original.replace("plt-01", "plt-99"),
                               original.replace("plt-01", "mea-01"),
                               original + '\n<a id="plt-01"></a>\n',
                               original.replace("**Inspect.** ", "**Inspect.** Read\n"),
                               original.replace("**Gap.** ", "**Accept.** ")]:
                    chapter.write_text(broken, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        h.book_audits(slug)
                chapter.write_text(original.replace("**Inspect.** ", "**Inspect.** Trace the caller. "),
                                   encoding="utf-8")
                self.assertTrue(h.book_audits(slug)["PLT-01"]["inspect"].startswith("Trace the caller."))

    def test_every_mechanism_has_a_chapter(self):
        text = h.read(next(h.BOOK.glob("11 *.md")))
        row = next(line for line in text.splitlines() if line.startswith("| [M11]("))
        with self.assertRaisesRegex(ValueError, "owning chapter"):
            h.catalog(text.replace(row, row[:-3] + "99 |"))

    def test_rename_requires_one_current_index_row(self):
        text = h.read(next(h.BOOK.glob("11 *.md")))
        row = next(line for line in text.splitlines() if line.startswith("| [M23](#eng-m23) |"))
        title = row.split("|")[2].strip()
        renamed = "Test through public interfaces"
        body = text.replace(f"### M23. {title}", f"### M23. {renamed}", 1)
        current = row.replace(title, renamed, 1)

        self.assertEqual(h.catalog(body.replace(row, current))["ENG-M23"]["title"], renamed)
        with self.assertRaises(ValueError):
            h.catalog(body)
        with self.assertRaises(ValueError):
            h.catalog(body.replace(row, current + "\n" + row))
