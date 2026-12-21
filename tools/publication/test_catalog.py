import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from tools import publication as h
from tools.assessment import plan


class CatalogTests(unittest.TestCase):
    def test_overview_groups_mechanisms_by_owner_without_the_assessment(self):
        overview = h.guide()
        chapters = list(h._checked_catalog("engineering")["guide"])
        for code, rule in h.mechanisms().items():
            topic = f"{code} {rule['title']}"
            self.assertEqual(overview.count(topic), 1, code)
            owner = overview.split(topic)[0].rsplit("- **", 1)[-1].split("**")[0]
            self.assertEqual(owner, chapters[int(rule["chapter"]) - 1])
            self.assertNotIn(rule["proof"], overview)

    def test_guide_resolves_the_same_examples_as_start_here(self):
        overview = h.guide()
        for slug in h.BOOKS:
            data = h._checked_catalog(slug)
            self.assertEqual(data["guide"].keys(), data["capabilities"].keys())
            for chapter, item in data["guide"].items():
                target = f"{item['path']}#{item['section']}"
                self.assertIn(f"[{item['action']}]({target})", overview)
                self.assertIn(item["section"], item["headings"])
                self.assertIn(f"**{chapter}** {data['capabilities'][chapter]}", overview)
        self.assertIn("CH-07 · 3.", h.guide("CH-07"))
        self.assertIn("PLT-09 · 8.", h.guide("plt-09.a"))
        self.assertIn("MEA-01 · 3.", h.guide("MEA-01"))
        self.assertIn(h.mechanisms()["ENG-M35"]["proof"], h.guide("ENG-M35"))
        folder = h.guide("ENG-M11")
        self.assertIn(h.mechanisms()["ENG-M11"]["audit"], folder)
        self.assertIn("#eng-m11", folder)
        self.assertNotIn("Chapter example", folder)
        self.assertIn("Chapter example", h.guide("CH-02"))
        self.assertIn(h.procedures("agent-platforms")["PLT-09.A"]["keep"], h.guide("PLT-09.A"))
        for unavailable in ("3", "PLT-09.Z", "ENG-M41"):
            with self.assertRaisesRegex(ValueError, "permanent ID"):
                h.guide(unavailable)

    def test_guide_rejects_crossed_rows_and_links_back_to_the_checklist(self):
        slug = "agent-platforms"
        book = h.book_path(slug)
        paths = sorted(book.glob("[0-9][0-9]*.md"))
        intro = paths[0]
        original = h.read(intro)
        data = h._checked_catalog(slug)
        item = data["guide"]["PLT-05"]
        for old, new in [("[PLT-05]", "[PLT-06]"), ("#" + item["section"], "#audit"),
                         ("#" + item["section"], "#missing")]:
            bad = original.replace(old, new)
            self.assertNotEqual(original, bad)
            with self.assertRaisesRegex(ValueError, "PLT-05"):
                h._reading_guide(paths, data["capabilities"], lambda p: bad if p == intro else h.read(p))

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
                self.assertEqual(data["procedures"], h.procedures(slug))
                self.assertEqual(sorted(data["chapters"]), [f"{prefix}-{n:02}" for n in range(1, count + 1)])
                for fields in data["chapters"].values():
                    self.assertEqual(set(fields), {"decision", "inspect", "gap", "accept"})
                archive = Path(run("pack"))
                self.assertEqual(archive, root / "dist" / f"{slug}-{data['version']}.zip")
                with ZipFile(archive) as package:
                    names = package.namelist()
                    self.assertEqual({n.split("/")[1] for n in names if n.startswith("handbooks/")}, {slug})
                    self.assertEqual({n for n in names if n.startswith(".agents/")},
                                     {f".agents/skills/audit-{slug}/SKILL.md",
                                      f".agents/skills/audit-{slug}/references/assessment.md"})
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

    def test_combined_copy_uses_one_entry_and_each_books_own_plan(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = root / "enterprise.zip"
            h.pack(package, "all")
            received = root / "received"
            with ZipFile(package) as archive:
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                self.assertFalse(any(p.startswith(("evaluations/", "research/inbox/", ".git/")) for p in names))
                archive.extractall(received)
            skill = ".agents/skills/audit-enterprise/SKILL.md"
            self.assertIn(skill, h.read(received / "README.md"))
            instructions = h.read(received / skill)
            for slug in h.BOOKS:
                self.assertIn(f"../audit-{slug}/SKILL.md", instructions)
                directory = received / ".agents/skills" / f"audit-{slug}"
                self.assertIn("(references/assessment.md)", h.read(directory / "SKILL.md"))
                self.assertIn("tools/audit.py plan", h.read(directory / "references/assessment.md"))
                actual = subprocess.check_output(
                    [sys.executable, "-I", received / "tools/audit.py", "plan", "--book", slug], cwd=root)
                self.assertEqual(json.loads(actual), plan(book=slug))

    def test_unknown_book_cannot_skip_repository_checks(self):
        with TemporaryDirectory() as tmp, patch.object(h, "BOOK", Path(tmp) / "engineering"):
            book = h.BOOK.parent / "new-book"
            book.mkdir()
            (book / "VERSION").write_text("1.0.0")
            (book / "00 Start here.md").write_text("A new book.")
            with self.assertRaisesRegex(ValueError, "new-book"):
                h.check()

    def test_zip_keeps_checked_plan_even_if_source_changes_during_pack(self):
        slug = "agent-platforms"
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path in h.bundle(slug):
                copy = root / path.relative_to(h.ROOT)
                copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, copy)
            with patch.multiple(h, ROOT=root, BOOK=root / "handbooks/engineering",
                                RESEARCH=root / "research/README.md"):
                chapter = next(h.book_path(slug).glob("01 *.md"))
                expected = plan(book=slug)
                check = h._checked_catalog

                def edit_after_validation(*args, **kwargs):
                    result = check(*args, **kwargs)
                    chapter.write_text(h.read(chapter).replace("**Trace.** ", "**Trace.** Later edit. ", 1),
                                       encoding="utf8")
                    return result

                path = root / "book.zip"
                with patch.object(h, "_checked_catalog", side_effect=edit_after_validation):
                    h.pack(path, slug)
                self.assertNotEqual(plan(book=slug), expected)
                received = root / "received"
                with ZipFile(path) as package:
                    package.extractall(received)
                actual = subprocess.check_output(
                    [sys.executable, "-I", received / "tools/audit.py", "plan", "--book", slug], cwd=received)
                self.assertEqual(json.loads(actual), expected)

    def test_interrupted_build_preserves_last_good_zip(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "release.zip"
            h.pack(path)
            original = path.read_bytes()
            with patch.object(ZipFile, "writestr", side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
                h.pack(path)
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(list(path.parent.iterdir()), [path])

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
                               original.replace("**Inventory.** ", "**Inventory.** Read\n"),
                               original.replace("**Gaps.** ", "**Coverage.** ")]:
                    chapter.write_text(broken, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        h.book_audits(slug)
                chapter.write_text(original.replace("**Inventory.** ", "**Inventory.** Trace the caller. "),
                                   encoding="utf-8")
                self.assertTrue(h.book_audits(slug)["PLT-01"]["inspect"].startswith("Trace the caller."))

    def test_chapter_and_procedure_fields_are_read_in_anchor_order(self):
        for slug in h.BOOKS:
            with self.subTest(book=slug):
                data = h._checked_catalog(slug)
                with patch.object(h, "read", wraps=h.read) as read:
                    parents, tests = h.audits(slug)
                self.assertEqual(read.call_count, len(parents))
                self.assertEqual(parents, h.book_audits(slug))
                self.assertEqual(tests, h.procedures(slug))
                headings = {}
                for path in sorted(h.book_path(slug).glob("[0-9][0-9] *.md")):
                    for key, title in re.findall(r"(?m)^### ([A-Z]+-\d{2}\.[A-Z]) (.+)$", h.read(path)):
                        self.assertNotIn(key, headings)
                        headings[key] = title.strip()
                self.assertEqual(list(headings.items()), [(key, fields["title"]) for key, fields in tests.items()])
                self.assertEqual(list(data["procedures"].items()), list(tests.items()))
                self.assertEqual(list(data["chapters"].items()), list(parents.items()))
                owners = ["CH-" + key if slug == "engineering" else key for key in parents]
                self.assertEqual(list(dict.fromkeys(k.split(".")[0] for k in tests)), owners)
                for parent in owners:
                    self.assertIn(parent + ".A", tests)
                    self.assertIn(parent + ".B", tests)
                for fields in tests.values():
                    self.assertEqual(list(fields), ["title", "trace", "flag", "keep", "fix"])
                    self.assertTrue(all(isinstance(v, str) and v.strip() for v in fields.values()))
        self.assertEqual(list(h.chapter_audits())[2], "07")

    def test_outcome_belongs_to_one_chapter_and_survives_a_focused_export(self):
        slug = "agent-platforms"
        with TemporaryDirectory() as tmp:
            book = shutil.copytree(h.book_path(slug), Path(tmp) / slug)
            chapter = next(book.glob("01 *.md"))
            original = h.read(chapter)
            marker = next(line for line in original.splitlines() if line.startswith("**Capability.** "))
            with patch.object(h, "BOOK", book.parent / "engineering"):
                for bad in ("", marker + "\n\n" + marker, "**Capability.**   ", marker + "\nDetached."):
                    chapter.write_text(original.replace(marker, bad), encoding="utf8")
                    with self.assertRaisesRegex(ValueError, "Capability"):
                        plan(book=slug)
                chapter.write_text(original.replace(marker, "**Capability.** A colleague can resume work."),
                                   encoding="utf8")
                updated = plan([1], slug)["checks"]
                self.assertEqual(updated["PLT-05"]["capability"], "A colleague can resume work.")
                self.assertNotIn("PLT-06", updated)

    def test_malformed_audit_cannot_hide_or_detach_procedures(self):
        parent = ('# 3. Sample\n\n<a id="ch-07"></a>\n\n**Capability.** Both routes work.\n\n## Audit\n\n'
                  '**Scope.** Routes.\n\n**Inventory.** Compare jobs with callers.\n\n'
                  '**Gaps.** Missing route.\n\n**Coverage.** Explain each route.\n')
        a = ('\n### CH-07.A Check callers\n\n**Trace.** Read the route.\n\n'
             '**Flag.** Missing owner.\n\n**Keep.** Other names.\n\n**Fix.** Name an owner.\n')
        b = a.replace("CH-07.A Check callers", "CH-07.B Check jobs")
        with TemporaryDirectory() as tmp, patch.object(h, "BOOK", Path(tmp) / "engineering"):
            h.BOOK.mkdir()
            for n in range(15):
                text = (parent + a + b).replace("07", f"{n:02}")
                if n == 7:
                    text = text.replace("07", "03")
                (h.BOOK / f"{n:02} Sample.md").write_text(text)
            chapter = h.BOOK / "03 Sample.md"
            chapter.write_text(parent + a + b)
            self.assertEqual(h.procedures()["CH-07.A"]["title"], "Check callers")
            self.assertEqual(h.chapter_audits()["07"], dict(
                decision="Routes.", inspect="Compare jobs with callers.", gap="Missing route.",
                accept="Explain each route."))
            for broken in [
                parent, parent + a, parent + a + a, parent + b + a, parent + a + b.replace(".B ", ".C "),
                parent + a + b.replace("CH-07", "CH-03"), parent + a + b.replace("CH-", "PLT-"),
                parent + a + b.replace("Check jobs", ""), parent + a + b.split("**Fix.**")[0],
                parent + a + b.replace("Name an owner.", " "), parent + a + b + "\nAnother note.",
                parent + a + b.replace("\n\n**Flag", "\n**Flag"),
                parent + a + b.replace("Flag", "Keep").replace("Keep.** Other", "Flag.** Other"),
                parent + a + b + "\n**Decision.** Old summary.", parent + a + b + "\n**Fix.** Extra.",
                parent.replace("Scope", "Decision") + a + b, a + parent + a + b,
            ]:
                chapter.write_text(broken)
                with self.subTest(text=broken), self.assertRaises(ValueError):
                    h.book_audits()
                with self.assertRaises(ValueError):
                    h.procedures()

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
