"""Map votes to exact handbook paragraphs. Model output never selects a file path."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

if __package__:
    from . import handbook
else:
    import handbook


@dataclass(frozen=True)
class Spot:
    path: Path
    line: int
    current: str
    section: str
    revision: str
    prefix: str = ""


def locations():
    """Offer only standalone prose in chapters and additions after catalogue proofs."""
    spots = {}
    for path in sorted(handbook.BOOK.glob("[0-9][0-9] *.md")):
        chapter = path.name[:2]
        if not "01" <= chapter <= "11" or path.resolve().parent != handbook.BOOK.resolve() or path.is_symlink():
            continue
        raw = path.read_bytes()
        revision = sha256(raw).hexdigest()
        lines = raw.decode("utf8").splitlines()
        section = path.stem
        mechanism = None
        fenced = False
        for i, line in enumerate(lines):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
            if fenced or not line:
                continue
            if line.startswith("#"):
                section = line.lstrip("# ")
                match = re.match(r"### M(\d+)\. ", line)
                mechanism = "ENG-M" + match[1] if match else None
                continue
            if section == "Audit" and chapter != "11":
                for field in handbook.AUDIT_FIELDS:
                    prefix = f"**{field.title()}.** "
                    if line.startswith(prefix):
                        spots[f"{chapter}:{field}"] = Spot(path, i, line[len(prefix):], section, revision, prefix)
                continue
            if chapter == "11":
                if not mechanism or not line.startswith("**Proof.**"):
                    continue
                key = mechanism
            else:
                if not line[0].isalpha() or (i and lines[i-1]) or (i+1 < len(lines) and lines[i+1]):
                    continue
                key = f"{chapter}:{i+1}"
            spots[key] = Spot(path, i, line, section, revision)
    return spots


def validate(spot, edit):
    change = edit["change"]
    if edit["operation"] == "after" and (spot.prefix or edit.get("kind") != "new"):
        raise ValueError("Only a distinct decision can add a paragraph outside the chapter audit")
    if edit["operation"] not in ("after", "replace") or (
            edit["operation"] == "replace" and edit["target"].startswith("ENG-M")):
        raise ValueError("Invalid paragraph operation")
    if edit["current"] != spot.current or edit["revision"] != spot.revision:
        raise ValueError("The reviewed chapter has changed")
    if (not change or not change[0].isalpha() or not change.isprintable()
            or len(change) > 1000 or re.search(r"[<>\[\]|]|```|://", change)):
        raise ValueError("Expected one plain prose paragraph")


def write(path, data):
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(data)
    try:
        temp.chmod(path.stat().st_mode & 0o777)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def apply(edit):
    spot = locations().get(edit["target"])
    if not spot:
        raise ValueError("Unknown handbook paragraph")
    validate(spot, edit)
    original = spot.path.read_bytes()
    if sha256(original).hexdigest() != spot.revision:
        raise ValueError("The reviewed chapter has changed")
    lines = original.decode("utf8").splitlines(keepends=True)
    change = edit["change"]
    if change == spot.current or change in original.decode("utf8").splitlines():
        raise ValueError("Paragraph already present")
    end = lines[spot.line][len(spot.prefix + spot.current):]
    separator = end or "\n"
    prefix = spot.current + separator * 2 if edit["operation"] == "after" else spot.prefix
    lines[spot.line] = prefix + change + end
    updated = "".join(lines).encode("utf8")
    write(spot.path, updated)
    try:
        handbook.check()
    except Exception:
        if spot.path.read_bytes() == updated:
            write(spot.path, original)
        raise
    return spot.path.name
