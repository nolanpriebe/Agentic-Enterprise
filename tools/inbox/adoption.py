"""Map votes to exact handbook paragraphs. Model output never selects a file path."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re
from . import routing
from .recovery import journal, write

from .. import publication as handbook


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
    for path in routing.chapters():
        chapter = path.name[:2]
        if path.parent != handbook.BOOK:
            chapter = f"{handbook.PREFIXES[path.parent.name]}-{chapter}"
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
    if not spot or edit.get("current") != spot.current or edit.get("revision") != spot.revision:
        raise ValueError("Unknown or changed handbook paragraph")
    kind, operation, change = edit.get("kind"), edit.get("operation"), edit.get("change")
    if kind not in ("new", "clarify", "narrow", "verify", "supersede", "retire"):
        raise ValueError("Unknown decision type")
    if operation == "remove" or kind == "retire":
        if (kind != "retire" or operation != "remove" or change != ""
                or spot.prefix or edit["target"].startswith("ENG-M")):
            raise ValueError("Only standalone chapter prose can be retired")
        return
    if change == spot.current:
        raise ValueError("Paragraph already present")
    if operation == "after" and (spot.prefix or kind != "new"):
        raise ValueError("Only a distinct decision can add a paragraph outside the chapter audit")
    if operation not in ("after", "replace") or (
            operation == "replace" and edit["target"].startswith("ENG-M")):
        raise ValueError("Invalid paragraph operation")
    if (not isinstance(change, str) or not change or not change[0].isalpha()
            or not change.isprintable() or len(change) > 1000 or re.search(r"[<>\[\]|;]|```|://", change)):
        raise ValueError("Expected one plain prose paragraph")


def reviewed_edits(proposal):
    """Bind each edit to the same copy of the text the reviewers saw."""
    related = proposal.get("edits", [])
    if not isinstance(related, list):
        raise ValueError("Expected a list of related edits")
    if proposal.get("kind") in ("supersede", "retire"):
        comparison = proposal.get("comparison")
        if not isinstance(comparison, dict) or any(
                not isinstance(comparison.get(k), str) or not comparison[k].strip()
                for k in ("before", "after", "controls")):
            raise ValueError("Supply measured before, after and control evidence")
    elif related:
        raise ValueError("Only supersession or retirement can include dependent edits")
    spots = locations()
    selected = {}
    domain = proposal.get("domain")
    for item in [proposal, *related]:
        if not isinstance(item, dict) or not isinstance(item.get("target"), str):
            raise ValueError("Unknown handbook paragraph")
        key = item["target"]
        if key in selected or (item is not proposal and item.get("kind") not in ("supersede", "retire")):
            raise ValueError("Repeated or unrelated edit")
        spot = spots.get(key)
        validate(spot, item)
        if domain is None:
            domain = spot.path.parent.name
        if domain != spot.path.parent.name or item.get("domain", domain) != domain:
            raise ValueError("All related edits must belong to one handbook")
        selected[key] = (spot, item)
    return list(selected.values())


def render(original, edits):
    lines = original.decode("utf8").splitlines(keepends=True)
    for spot, edit in sorted(edits, key=lambda pair: pair[0].line, reverse=True):
        if edit["operation"] == "remove":
            end = spot.line + 1
            if end < len(lines) and not lines[end].strip():
                end += 1
            del lines[spot.line:end]
            continue
        change = edit["change"]
        if change in (line.rstrip("\r\n") for line in lines):
            raise ValueError("Paragraph already present")
        end = lines[spot.line][len(spot.prefix + spot.current):]
        prefix = spot.current + (end or "\n") * 2 if edit["operation"] == "after" else spot.prefix
        lines[spot.line] = prefix + change + end
    return "".join(lines).encode("utf8")


def apply(proposal, pending=None, receipt=None):
    return apply_all([proposal], pending, receipt)


def apply_all(proposals, pending, receipt):
    """Validate all destinations against one revision and write each chapter once."""
    files, targets = {}, {}
    for proposal in proposals:
        for spot, edit in reviewed_edits(proposal):
            action = (edit["operation"], edit["change"])
            if spot in targets:
                if targets[spot] != action:
                    raise ValueError("Conflicting changes to the same paragraph")
                continue
            targets[spot] = action
            files.setdefault(spot.path, []).append((spot, edit))

    prepared = {}
    for path, edits in files.items():
        original = path.read_bytes()
        if any(sha256(original).hexdigest() != spot.revision for spot, _ in edits):
            raise ValueError("The reviewed chapter has changed")
        prepared[path] = original, render(original, edits)

    if pending is not None:
        journal(pending, receipt, prepared)
    written = []
    try:
        for path, (original, updated) in prepared.items():
            if path.read_bytes() != original:
                raise ValueError("The reviewed chapter has changed")
            write(path, updated)
            written.append(path)
        handbook.check()
    except Exception:
        for path in reversed(written):
            original, updated = prepared[path]
            if path.read_bytes() == updated:
                write(path, original)
        raise
    return ", ".join(routing.name(path) for path in written)
