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


def bundle():
    # The same read-only coverage tool runs in the checkout and in the portable copy.
    scripts = [ROOT / "tools" / name for name in (
        "__init__.py", "audit.py", "assessment/__init__.py", "publication/__init__.py")]
    apply = ROOT / ".agents/skills/apply-engineering"
    scripts.extend([apply / "SKILL.md", apply / "agents/openai.yaml"])
    return sorted([p for p in BOOK.rglob("*") if p.is_file() and
                   (p.suffix in {".md", ".png"} or p.name == "VERSION")] + [SKILL, RESEARCH] + scripts)


AUDIT_FIELDS = ("decision", "inspect", "gap", "accept")


def chapter_audits():
    """Read the same four fields a person sees, keyed by chapter number."""
    result = {}
    for n in range(1, 11):
        chapter = f"{n:02}"
        path, = BOOK.glob(chapter + " *.md")
        text = read(path)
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
        result[chapter] = fields
    return result


def _check_engineering():
    version()
    chapters = sorted(BOOK.glob("[0-9][0-9] *.md"))
    if [p.name[:2] for p in chapters] != [f"{i:02}" for i in range(15)]:
        raise ValueError("Expected one file for each chapter or reference from 00 to 14")
    chapter_audits()
    items = mechanisms()
    files = set(bundle())
    _check_links(files, files)
    return items


def _check_links(paths, portable=None):
    for path in sorted(paths):
        if path.suffix != ".md":
            continue
        text = read(path)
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
        for image in re.findall(r"!\[.*?\]\((figures/[^)]+)\)", text):
            if not text.split(f"]({image})", 1)[1].lstrip().startswith("|"):
                raise ValueError(f"Missing text table for {image}")


def check():
    items = _check_engineering()
    for book in sorted(BOOK.parent.iterdir()):
        if book.is_dir() and book != BOOK:
            version(book)
            _check_links(book.rglob("*.md"))
    _check_links(ROOT.glob("*.md"))
    _check_links((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    return items


def pack(path):
    _check_engineering()
    files = bundle()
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
    actions.add_parser("check", help="Check handbooks, IDs and local links")
    actions.add_parser("catalog", help="Print JSON for an audit agent")
    actions.add_parser("pack", help="Build a portable ZIP in dist/")
    actions.add_parser("source", help="Look for a known URL offline").add_argument("url")
    args = parser.parse_args()
    if args.action == "source":
        found = lookup(args.url, read(RESEARCH))
        if found:
            print("Known source. Skip duplicate:", *found)
        else:
            print("No URL match. Check for reuploads and review the evidence before adoption.")
    elif args.action == "pack":
        path = ROOT / "dist" / f"engineering-{version()}.zip"
        pack(path)
        print(path)
    elif args.action == "catalog":
        print(json.dumps({"version": version(), "mechanisms": _check_engineering(), "chapters": chapter_audits()}, indent=2))
    else:
        print(f"Engineering {version()}: {len(check())} IDs checked. Portable links resolve.")


if __name__ == "__main__":
    main()
