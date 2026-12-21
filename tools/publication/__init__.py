"""Read and check handbooks using only the Python standard library."""
import argparse
from collections import deque
import json
from pathlib import Path
import re
from string import ascii_uppercase
from tempfile import TemporaryDirectory
from urllib.parse import parse_qsl, quote, unquote, urlsplit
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


def version(book=None, *, load=read):
    book = book or BOOK
    value = load(book / "VERSION").strip()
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
    skill = SKILL if slug == "engineering" else ROOT / ".agents/skills" / f"audit-{slug}" / "SKILL.md"
    scripts.extend([skill, skill.parent / "references/assessment.md"])
    if slug == "engineering":
        apply = ROOT / ".agents/skills/apply-engineering"
        scripts.extend([apply / "SKILL.md", apply / "agents/openai.yaml"])
    return sorted([p for p in book.rglob("*") if p.is_file() and
                   (p.suffix in {".md", ".png", ".svg"} or p.name == "VERSION")] + [RESEARCH] + scripts)


# Keep the existing chapter JSON contract for consumers of earlier catalogs.
AUDIT_FIELDS = {"scope": "decision", "inventory": "inspect", "gaps": "gap", "coverage": "accept"}
PROCEDURE_FIELDS = ("trace", "flag", "keep", "fix")


def chapter_audits():
    """Read Engineering coverage parents by permanent CH suffix in reading order."""
    return book_audits()


def audit_key(path, text):
    """Read the stable anchor. File numbers describe only the current reading order."""
    prefix = PREFIXES.get(path.parent.name, "CH")
    anchors = re.findall(r'<a id="([^"]+)"></a>', text)
    if len(anchors) != 1 or not re.fullmatch(prefix.lower() + r"-[0-9]{2}", anchors[0]):
        raise ValueError(f"{path.name}: expected one {prefix} audit anchor")
    return anchors[0][-2:] if prefix == "CH" else anchors[0].upper()


def audit_sections(path, text):
    """Yield each owner, title and its exact editable fields in the closing Audit."""
    chapter = audit_key(path, text)
    parent = "CH-" + chapter if chapter.isdigit() else chapter
    lines = text.splitlines()
    if lines.count("## Audit") != 1:
        raise ValueError(f"{path.name}: expected one Audit section")
    start = lines.index("## Audit")
    if any(re.match(r"### [A-Z]+-\d+\.[A-Z]\b", line) for line in lines[:start]):
        raise ValueError(f"{path.name}: put every procedure under Audit")
    blocks = deque()
    for i in range(start + 1, len(lines)):
        if not lines[i].strip():
            continue
        if lines[i - 1].strip():
            raise ValueError(f"{path.name}:{i+1}: separate single-line Audit paragraphs with blank lines")
        blocks.append((i, lines[i]))

    def fields(owner, names):
        result = {}
        for name in names:
            prefix = f"**{name.title()}.** "
            if not blocks:
                raise ValueError(f"{owner}: missing {name} field")
            number, line = blocks.popleft()
            value = line.removeprefix(prefix).strip()
            if (not line.startswith(prefix) or not value
                    or re.search(r"\*\*(Scope|Inventory|Gaps|Coverage|Trace|Flag|Keep|Fix|Decision|Inspect|Gap|Accept)\.\*\*", value)):
                raise ValueError(f"{path.name}:{number+1}: expected one {name} field for {owner}")
            result[name] = (number, value)
        return result

    yield chapter, "", fields(parent, AUDIT_FIELDS)
    count = 0
    while blocks:
        number, line = blocks.popleft()
        heading = re.fullmatch(r"### ([A-Z]+-\d{2}\.[A-Z]) (\S.*)", line)
        if count >= len(ascii_uppercase):
            raise ValueError(f"{parent}: procedure suffixes must be A through Z")
        key = f"{parent}.{ascii_uppercase[count]}"
        if not heading or heading[1] != key:
            raise ValueError(f"{path.name}:{number+1}: expected ### {key} followed by a title")
        yield key, heading[2].strip(), fields(key, PROCEDURE_FIELDS)
        count += 1
    if count < 2:
        raise ValueError(f"{parent}: expected at least two procedures")


def audit_content(slug="engineering"):
    """Read outcomes and evidence requirements from the same chapter snapshot."""
    return _parse_audits(slug, sorted(book_path(slug).glob("[0-9][0-9]*.md")), read)


def audits(slug="engineering"):
    """Preserve the evidence-only interface used by research intake."""
    chapters, procedures, _ = audit_content(slug)
    return chapters, procedures


def _capability(path, text):
    lines = text.splitlines()
    marker = "**Capability.** "
    indices = [i for i, line in enumerate(lines) if line.startswith(marker)]
    if len(indices) == 1:
        i = indices[0]
        value = lines[i][len(marker):].strip()
        if value and i and not lines[i - 1].strip() and lines[i + 1:i + 3] == ["", "## Audit"]:
            return value
    raise ValueError(f"{path.name}: give one **Capability.** paragraph immediately before ## Audit")


def _parse_audits(slug, chapters, load):
    id_prefix = PREFIXES.get(slug)
    # Engineering has four numbered appendices. In the other books every chapter owns a check.
    if id_prefix and len(chapters) < 2:
        raise ValueError(f"{slug}: expected Start here and at least one audit chapter")
    last = len(chapters) - 1 if id_prefix else 14
    chapter_count = last if id_prefix else 10
    if [p.name[:3] for p in chapters] != [f"{n:02} " for n in range(last + 1)]:
        raise ValueError(f"{slug}: expected one numbered file each from 00 to {last:02}")
    if id_prefix and chapters[0].name != "00 Start here.md":
        raise ValueError(f"{slug}: expected 00 Start here.md")
    result, tests, capabilities = {}, {}, {}
    for path in chapters[1:chapter_count + 1]:
        text = load(path)
        for owner, title, fields in audit_sections(path, text):
            if owner in result or owner in tests:
                raise ValueError(f"{path.name}: duplicate audit ID {owner}")
            if title:
                tests[owner] = {"title": title, **{k: v for k, (_, v) in fields.items()}}
            else:
                key = f"CH-{owner}" if slug == "engineering" else owner
                capabilities[key] = _capability(path, text)
                result[owner] = {AUDIT_FIELDS[k]: v for k, (_, v) in fields.items()}
    prefix = f"{id_prefix}-" if id_prefix else ""
    if set(result) != {f"{prefix}{n:02}" for n in range(1, chapter_count + 1)}:
        raise ValueError(f"{slug}: restore the uninterrupted set of permanent audit IDs")
    return result, tests, capabilities


def book_audits(slug="engineering"):
    """Read coverage parents with the established JSON keys in reading order."""
    return audits(slug)[0]


def procedures(slug="engineering"):
    """Read independently testable procedures in chapter and paragraph order."""
    return audits(slug)[1]


def _snapshot(slug, paths):
    files = {}
    for path in paths:
        if not path.is_file():
            raise ValueError(f"{slug}: missing {path}")
        files[path] = path.read_bytes()
    return files


def heading_id(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def _reading_guide(numbered, capabilities, load):
    """Use the examples readers see in Start here, keyed by the chapters' permanent IDs."""
    start = load(numbered[0]).split("## Chapters\n", 1)[-1].split("\n## ", 1)[0]
    rows = [re.findall(r"\[([^\]]+)\]\(([^)]+)\)", line)
            for line in start.splitlines() if re.match(r"\|\s*\[\d+\.", line)]
    if len(rows) != len(capabilities):
        raise ValueError(f"{numbered[0]}: link one example per chapter in the Chapters table")
    guide = {}
    for key, path, row in zip(capabilities, numbered[1:], rows):
        if len(row) != 3:
            raise ValueError(f"{key}: expected links to the chapter, a worked section and the audit")
        (title, href), (action, target), (owner, audit) = row
        text = load(path).split("\n## Audit\n", 1)[0]
        headings = {heading_id(t): t for t in re.findall(r"^#{2,3} (.+)$", text, re.M)}
        filename, _, fragment = target.partition("#")
        if (owner != key or unquote(href) != path.name or audit != href + "#audit"
                or filename != href or fragment not in headings):
            raise ValueError(f"{key}: link to an implementation section in {path.name} before Audit")
        guide[key] = {"title": title, "action": action, "section": fragment,
                      "path": f"handbooks/{path.parent.name}/{href}", "headings": headings}
    return guide


def _checked_catalog(slug, files=None):
    book = book_path(slug)
    if files is None:
        files = _snapshot(slug, bundle(slug))

    def load(path):
        if path not in files:
            raise ValueError(f"{slug}: missing {path.name}")
        return files[path].decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")

    numbered = sorted(p for p in files if p.parent == book and p.match("[0-9][0-9]*.md"))
    data = {"version": version(book, load=load)}
    chapters, tests, capabilities = _parse_audits(slug, numbered, load)
    data["capabilities"] = capabilities
    data["guide"] = _reading_guide(numbered, capabilities, load)
    if slug == "engineering":
        data["mechanisms"] = catalog(load(numbered[11]))
    else:
        data["book"] = slug
        if book / "CHANGES.md" not in files:
            raise ValueError(f"{slug}: missing CHANGES.md")
    data["chapters"], data["procedures"] = chapters, tests
    _check_links(files, files, load)
    return data


def guide(key=None):
    """Render a portable map or follow a stable ID without consulting a target."""
    key = key.upper() if key else None
    overview = []
    for slug in BOOKS:
        book = book_path(slug)
        if not book.is_dir():
            continue
        data = _checked_catalog(slug)
        if not key:
            overview.append(f"## {slug} {data['version']}")
            # Catalogue owners are reading numbers, independent of permanent chapter IDs.
            topics = {}
            for code, rule in data.get("mechanisms", {}).items():
                topics.setdefault(int(rule["chapter"]), []).append(f"{code} {rule['title']}")
            for number, (chapter, item) in enumerate(data["guide"].items(), start=1):
                link = f"[{item['action']}]({item['path']}#{item['section']})"
                overview.append(f"- **{chapter}** {data['capabilities'][chapter]} {link}")
                if number in topics:
                    overview.append("  - " + " · ".join(topics[number]))
            continue
        detail = []
        if key in data.get("mechanisms", {}):
            mechanism = data["mechanisms"][key]
            # The catalogue uses reading numbers, which can differ from permanent IDs.
            chapter = list(data["guide"])[int(mechanism["chapter"]) - 1]
            path = quote(next(book.glob("11 *.md")).relative_to(ROOT).as_posix())
            detail = [f"### [{key} · {mechanism['title']}]({path}#{key.lower()})",
                      mechanism["purpose"], mechanism["audit"], "Proof · " + mechanism["proof"]]
        elif key in data["procedures"]:
            chapter = key.split(".")[0]
            procedure = data["procedures"][key]
            title = f"{key} {procedure['title']}"
            path = data["guide"][chapter]["path"]
            detail = [f"### [{title}]({path}#{heading_id(title)})", procedure["trace"],
                      "Keep · " + procedure["keep"], "Apply · " + procedure["fix"]]
        elif key in data["guide"]:
            chapter = key
        else:
            continue
        item = data["guide"][chapter]
        path = item["path"]
        # A chapter's featured example may illustrate a different decision.
        # A specific ID opens its own instructions; the chapter remains available.
        if detail:
            return "\n\n".join([f"## {chapter} · {item['title']}", *detail,
                                 f"[Explore this chapter]({path})"])
        sections = [f"- [{title}]({path}#{anchor})" for anchor, title in item["headings"].items()
                    if anchor != item["section"]]
        return "\n\n".join([f"## {chapter} · {item['title']}", data["capabilities"][chapter],
                            f"Chapter example · [{item['action']}]({path}#{item['section']})",
                            "\n".join(sections)])
    if key or not overview:
        raise ValueError("Use a permanent ID from an available handbook, such as CH-07 or PLT-09.A")
    return "\n".join(overview)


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


def _check_links(paths, portable=None, load=read):
    for path in sorted(paths):
        if path.suffix != ".md":
            continue
        text = load(path)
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
                dest = load(target)
                anchors = re.findall(r'<a id="([^"]+)">', dest)
                anchors += [heading_id(title) for title in re.findall(r"(?m)^#+ (.+)$", dest)]
                if fragment not in anchors:
                    raise ValueError(f"Missing section {link} in {path.name}")


def _check_all():
    checked = {slug: _checked_catalog(slug) for slug in BOOKS if book_path(slug).is_dir()}
    for book in sorted(BOOK.parent.iterdir()):
        if book.is_dir() and book.name not in BOOKS:
            raise ValueError(f"Unregistered handbook: {book.name}")
    _check_links(ROOT.glob("*.md"))
    _check_links((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    return checked


def check(slug=None):
    if slug is None:
        return _check_all().get("engineering", {}).get("mechanisms", {})
    data = _checked_catalog(slug)
    return data.get("mechanisms", data["chapters"])


def pack(path=None, slug="engineering"):
    # Validate and publish the same bytes even if an editor saves during the build.
    books = BOOKS if slug == "all" else (slug,)
    bundles = {book: bundle(book) for book in books}
    paths = set().union(*bundles.values())
    if slug == "all":
        shared = [ROOT / name for name in (
            "README.md", ".agents/skills/audit-enterprise/SKILL.md", "tools/handbook.py",
            ".github/eng-m11.svg", ".github/enforcement-dark.svg")]
        paths.update(shared)
    files = _snapshot(slug, sorted(paths))
    # A link to another book must not mask a broken standalone edition.
    versions = {book: _checked_catalog(book, {p: files[p] for p in contents})["version"]
                for book, contents in bundles.items()}
    if slug == "all":
        _check_links(shared, files, lambda p: files[p].decode("utf-8"))
        name = "agentic-enterprise.zip"
    else:
        name = f"{slug}-{versions[slug]}.zip"
    if path is None:
        path = ROOT / "dist" / name
    members = {p.relative_to(ROOT).as_posix(): content for p, content in files.items()}
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as tmp:
        staged = Path(tmp) / "book.zip"
        with ZipFile(staged, "w") as z:
            for name, content in members.items():
                z.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
        with ZipFile(staged) as z:
            if z.namelist() != list(members) or any(z.read(k) != v for k, v in members.items()):
                raise ValueError("Package verification failed")
        staged.replace(path)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    verify = actions.add_parser("check", help="Check handbooks, IDs and local links")
    verify.add_argument("--book", choices=BOOKS, help="Limit checks to one portable handbook")
    export = actions.add_parser("catalog", help="Print JSON for an audit agent")
    release = actions.add_parser("pack", help="Build a portable ZIP in dist/")
    export.add_argument("--book", choices=BOOKS, default="engineering")
    release.add_argument("--book", choices=(*BOOKS, "all"), default="engineering",
                         help="Use all for the combined roadmap skill and all three handbooks.")
    actions.add_parser("source", help="Look for a known URL offline").add_argument("url")
    args = parser.parse_args()
    if args.action == "source":
        found = lookup(args.url, read(RESEARCH))
        if found:
            print("Known source. Skip duplicate:", *found)
        else:
            print("No URL match. Check for reuploads and review the evidence before adoption.")
    elif args.action == "pack":
        print(pack(slug=args.book))
    elif args.action == "catalog":
        print(json.dumps(_checked_catalog(args.book), indent=2))
    else:
        checked = {args.book: _checked_catalog(args.book)} if args.book else _check_all()
        if not args.book and (missing := set(BOOKS) - checked.keys()):
            parser.error(f"Missing handbooks: {', '.join(sorted(missing))}")
        for slug, data in checked.items():
            name = "Engineering" if slug == "engineering" else slug
            count = len(data.get("mechanisms", data["chapters"]))
            print(f"{name} {data['version']}: {count} IDs checked. "
                  f"{len(data['procedures'])} procedures checked. Portable links resolve.")


if __name__ == "__main__":
    main()
