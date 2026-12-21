"""Read and check handbooks using only the Python standard library."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import parse_qsl, unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "handbooks" / "engineering"
SKILL = ROOT / ".agents" / "skills" / "audit-engineering" / "SKILL.md"
RESEARCH = ROOT / "research" / "README.md"
PREFIXES = {"agent-platforms": "PLT", "measurement-adoption": "MEA"}
BOOKS = ("engineering", *PREFIXES)


def book_path(slug="engineering"):
    if slug not in BOOKS:
        raise ValueError(f"Unknown handbook: {slug}")
    return BOOK if slug == "engineering" else BOOK.parent / slug


def read(path):
    return path.read_text(encoding="utf-8")


def version(book=None):
    book = book or BOOK
    value = read(book / "VERSION").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", value):
        raise ValueError(f"Use major.minor.patch for the {book.name} VERSION")
    return value


def mechanisms():
    path, = BOOK.glob("11 *.md")
    return catalog(read(path))


def catalog(text):
    """Derive audit targets from the owning paragraphs, never a second rules file."""
    items = {}
    for block in re.split(r'(?m)^<a id="eng-m', text)[1:]:
        number, _, body = block.partition('"></a>')
        key = "ENG-M" + number
        if not number.isdigit() or key in items:
            raise ValueError(f"Invalid or duplicate ID {key}")
        fields = {}
        for field, prefix in [
            ("title", f"### M{number}. "),
            ("audit", f"**{key} · Audit.** "),
            ("purpose", "**Purpose.** "),
            ("proof", "**Proof.** "),
        ]:
            values = [line[len(prefix):].strip() for line in body.splitlines()
                      if line.startswith(prefix)]
            if len(values) != 1 or not values[0]:
                raise ValueError(f"{key} needs one {field}")
            fields[field] = values[0]
        row = f"| [M{number}](#eng-m{number}) | {fields['title']} |"
        if text.count(row) != 1 or text.count(f"| [M{number}](") != 1:
            raise ValueError(f"{key} disagrees with its index")
        indexed = next(line for line in text.splitlines() if line.startswith(row))
        chapter = indexed.rstrip("|").rsplit("|", 1)[-1].strip()
        if chapter not in {str(n) for n in range(1, 11)}:
            raise ValueError(f"{key} needs a valid owning chapter")
        fields["chapter"] = chapter.zfill(2)
        items[key] = fields
    missing = {f"ENG-M{i}" for i in range(1, 41)} - items.keys()
    if missing or len(items) != len(re.findall(r"(?m)^### M\d+\. ", text)):
        raise ValueError(f"Check the ID register. Missing {sorted(missing)}")
    return items


def source_key(url):
    """Only collapse known aliases. Different uploads still need human review."""
    u = urlsplit(url)
    if u.scheme not in ("http", "https") or not u.hostname or u.username is not None:
        raise ValueError("Supply a public HTTP(S) URL without credentials")
    host = u.hostname.lower().removeprefix("www.")
    path = u.path.rstrip("/")
    query = [(k, v) for k, v in parse_qsl(u.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in {"gclid", "fbclid"}]
    if host in {"youtube.com", "m.youtube.com", "youtu.be"}:
        video = dict(query).get("v") if path == "/watch" else None
        match = re.fullmatch(r"/(?:shorts/|embed/|live/)?([\w-]{11})", path)
        if video or match:
            return ("video", video or match[1])
    if host in {"twitter.com", "x.com", "mobile.twitter.com"}:
        post = re.search(r"/status/(\d+)(?:/|$)", path)
        if post:
            return ("post", post[1])
    return ("page", host, u.port, path, tuple(sorted(query)))


def lookup(url, index):
    key = source_key(url)
    return [linked for linked in re.findall(r"\]\((https?://[^)\s]+)\)", index)
            if source_key(linked) == key]


def bundle(slug="engineering"):
    # The same read-only coverage tool runs in the checkout and in the portable copy.
    book = book_path(slug)
    scripts = [ROOT / "tools" / name for name in (
        "__init__.py", "audit.py", "assessment/__init__.py", "publication/__init__.py")]
    if slug == "engineering":
        apply = ROOT / ".agents/skills/apply-engineering"
        scripts.extend([SKILL, apply / "SKILL.md", apply / "agents/openai.yaml"])
    else:
        scripts.append(ROOT / ".agents/skills" / f"audit-{slug}" / "SKILL.md")
    return sorted([p for p in book.rglob("*") if p.is_file() and
                   (p.suffix in {".md", ".png", ".svg"} or p.name == "VERSION")] + [RESEARCH] + scripts)


AUDIT_FIELDS = ("decision", "inspect", "gap", "accept")


def chapter_audits():
    """Read the same four fields a person sees, keyed by permanent CH suffix in reading order."""
    return book_audits()


def audit_key(path, text):
    """Read the stable anchor. File numbers describe only the current reading order."""
    prefix = PREFIXES.get(path.parent.name, "CH")
    anchors = re.findall(r'<a id="([^"]+)"></a>', text)
    if len(anchors) != 1 or not re.fullmatch(prefix.lower() + r"-[0-9]{2}", anchors[0]):
        raise ValueError(f"{path.name}: expected one {prefix} audit anchor")
    return anchors[0][-2:] if prefix == "CH" else anchors[0].upper()


def book_audits(slug="engineering"):
    """Read the chapter checks directly from their owning handbook."""
    book = book_path(slug)
    id_prefix = PREFIXES.get(slug)
    chapters = sorted(book.glob("[0-9][0-9]*.md"))
    # Engineering has four numbered appendices. In the other books every chapter owns a check.
    if id_prefix and len(chapters) < 2:
        raise ValueError(f"{slug}: expected Start here and at least one audit chapter")
    last = len(chapters) - 1 if id_prefix else 14
    chapter_count = last if id_prefix else 10
    if [p.name[:3] for p in chapters] != [f"{n:02} " for n in range(last + 1)]:
        raise ValueError(f"{slug}: expected one numbered file each from 00 to {last:02}")
    if id_prefix and chapters[0].name != "00 Start here.md":
        raise ValueError(f"{slug}: expected 00 Start here.md")
    result = {}
    for path in chapters[1:chapter_count + 1]:
        text = read(path)
        chapter = audit_key(path, text)
        if chapter in result:
            raise ValueError(f"{path.name}: duplicate audit ID {chapter}")
        if text.count("\n## Audit\n") != 1:
            raise ValueError(f"{path.name}: expected one Audit section")
        block = text.split("\n## Audit\n")[1].split("\n## ")[0]
        fields = {}
        for key in AUDIT_FIELDS:
            prefix = f"**{key.title()}.** "
            matches = [line[len(prefix):].strip() for line in block.splitlines() if line.startswith(prefix)]
            if len(matches) != 1 or not matches[0]:
                raise ValueError(f"{path.name}: expected one {key} field")
            fields[key] = matches[0]
        if id_prefix and len([line for line in block.splitlines() if line.strip()]) != len(fields):
            raise ValueError(f"{path.name}: keep each Audit field on one line")
        result[chapter] = fields
    prefix = f"{id_prefix}-" if id_prefix else ""
    if set(result) != {f"{prefix}{n:02}" for n in range(1, chapter_count + 1)}:
        raise ValueError(f"{slug}: restore the uninterrupted set of permanent audit IDs")
    return result


def _checked_catalog(slug):
    book = book_path(slug)
    data = {"version": version(book)}
    if slug == "engineering":
        data["mechanisms"] = mechanisms()
    else:
        data["book"] = slug
        if not (book / "CHANGES.md").is_file():
            raise ValueError(f"{slug}: missing CHANGES.md")
    data["chapters"] = book_audits(slug)
    files = set(bundle(slug))
    for path in files:
        if not path.is_file():
            raise ValueError(f"{slug}: missing {path}")
    _check_links(files, files)
    return data


def _check_figures(path, text):
    lines = text.splitlines() + [""] * 6  # A truncated block should fail with the same guidance.
    for i, line in enumerate(lines):
        if "![" not in line and not re.search(r"<img\b", line, re.I):
            continue
        where = f"{path.name}:{i + 1}"
        image = re.fullmatch(r"!\[([^\]]*)\]\(figures/[^/\s)]+\.(?:svg|png)\)", line)
        alt = image[1].strip() if image else ""
        if (len(alt.split()) < 2 or not re.search(r"\w", alt)
                or re.fullmatch(r"(figure|diagram|image|chart)\s+\d+|alt text", alt, re.I)):
            raise ValueError(f"{where}: use ![descriptive alt text](figures/name.svg) or PNG")

        # Local citations resolve against the portable book in _check_links. Stay offline for HTTPS.
        caption = re.fullmatch(r"<sub>Source · \[([^\]]+)\]\(([^)\s]+)\) · ([^<>]+)</sub>", lines[i + 2])
        link = caption[2] if caption else ""
        section = re.fullmatch(r"(?:[^:#]+\.md)?#[^#]+", link)
        external = link.startswith("https://") and urlsplit(link).hostname
        if (not caption or lines[i + 1] or not re.search(r"\w", caption[1])
                or caption[1].strip().lower() in {"source", "link", "here"}
                or not re.search(r"\w", caption[3]) or not (section or external)):
            raise ValueError(f"{where}: add a blank line then <sub>Source · [label](link) · scope</sub> "
                             "with a local section or HTTPS URL")

        header, separator, data = lines[i + 4:i + 7]
        if (lines[i + 3] or not all(row.startswith("|") and row.strip("| ") for row in (header, data))
                or not re.fullmatch(r"(\|\s*:?-+:?\s*)+\|?", separator)
                or header.rstrip("| ").count("|") != separator.rstrip("| ").count("|")):
            raise ValueError(f"{where}: add a blank line then a text table with a header, separator and data")


def _check_links(paths, portable=None):
    for path in sorted(paths):
        if path.suffix != ".md":
            continue
        text = read(path)
        if path.match("[0-9][0-9] *.md"):
            _check_figures(path, text)
        links = re.findall(r"\]\(([^)\n]+)\)", text)
        links += re.findall(r'<(?:a|img|source)\b[^>]*?\b(?:href|src|srcset)="([^"]+)"', text)
        for link in links:
            if link.startswith(("https://", "http://")):
                continue
            name, _, fragment = link.partition("#")
            target = (path.parent / unquote(name)).resolve() if name else path
            if portable is not None and target not in portable:
                raise ValueError(f"{path.name} has a broken portable link to {link}")
            if not target.is_relative_to(ROOT) or not target.exists():
                raise ValueError(f"{path.relative_to(ROOT)} has a broken local link to {link}")
            if fragment:
                dest = read(target)
                anchors = re.findall(r'<a id="([^"]+)">', dest)
                anchors += [re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                            for title in re.findall(r"(?m)^#+ (.+)$", dest)]
                if fragment not in anchors:
                    raise ValueError(f"Missing section {link} in {path.name}")


def _check_all():
    checked = {slug: _checked_catalog(slug) for slug in BOOKS if book_path(slug).is_dir()}
    for book in sorted(BOOK.parent.iterdir()):
        if book.is_dir() and book != BOOK and book.name not in PREFIXES:
            version(book)
            _check_links(book.rglob("*.md"))
    _check_links(ROOT.glob("*.md"))
    _check_links((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    return checked


def check(slug=None):
    if slug is None:
        return _check_all().get("engineering", {}).get("mechanisms", {})
    data = _checked_catalog(slug)
    return data.get("mechanisms", data["chapters"])


def pack(path, slug="engineering"):
    check(slug)
    files = bundle(slug)
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w") as z:
        for src in files:
            name = src.relative_to(ROOT).as_posix()
            z.writestr(ZipInfo(name), src.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(path) as z:
        if z.testzip() is not None or len(z.namelist()) != len(files):
            raise ValueError("Package verification failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    verify = actions.add_parser("check", help="Check handbooks, IDs and local links")
    verify.add_argument("--book", choices=BOOKS, help="Limit checks to one portable handbook")
    export = actions.add_parser("catalog", help="Print JSON for an audit agent")
    release = actions.add_parser("pack", help="Build a portable ZIP in dist/")
    for command in (export, release):
        command.add_argument("--book", choices=BOOKS, default="engineering")
    actions.add_parser("source", help="Look for a known URL offline").add_argument("url")
    args = parser.parse_args()
    if args.action == "source":
        found = lookup(args.url, read(RESEARCH))
        if found:
            print("Known source. Skip duplicate:", *found)
        else:
            print("No URL match. Check for reuploads and review the evidence before adoption.")
    elif args.action == "pack":
        path = ROOT / "dist" / f"{args.book}-{version(book_path(args.book))}.zip"
        pack(path, args.book)
        print(path)
    elif args.action == "catalog":
        print(json.dumps(_checked_catalog(args.book), indent=2))
    else:
        checked = {args.book: _checked_catalog(args.book)} if args.book else _check_all()
        if not args.book and (missing := set(BOOKS) - checked.keys()):
            parser.error(f"Missing handbooks: {', '.join(sorted(missing))}")
        for slug, data in checked.items():
            name = "Engineering" if slug == "engineering" else slug
            count = len(data.get("mechanisms", data["chapters"]))
            print(f"{name} {data['version']}: {count} IDs checked. Portable links resolve.")


if __name__ == "__main__":
    main()
