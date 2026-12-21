"""Map votes to exact handbook paragraphs. Model output never selects a file path."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re
from . import diagrams, recovery, routing
from .recovery import write

from .. import publication as handbook


@dataclass(frozen=True)
class Spot:
    path: Path
    line: int
    current: str
    section: str
    revision: str
    prefix: str = ""
    figure_end: int | None = None


def locations():
    """Offer only standalone prose in chapters and additions after catalogue proofs."""
    spots = {}
    for path in routing.chapters():
        chapter = path.name[:2]
        raw = path.read_bytes()
        revision = sha256(raw).hexdigest()
        text = raw.decode("utf8")
        lines = text.splitlines()
        if path.parent != handbook.BOOK or chapter != "11":
            for owner, title, fields in handbook.audit_sections(path, text):
                if not title:
                    chapter = owner
                for field, (i, value) in fields.items():
                    key = f"{owner}:{field}"
                    if key in spots:
                        raise ValueError(f"Duplicate audit target {key}")
                    spots[key] = Spot(path, i, value, title or "Audit", revision, f"**{field.title()}.** ")
            # Never offer an audit paragraph or procedure heading as ordinary prose.
            lines = lines[:lines.index("## Audit")]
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
            if chapter == "11":
                if not mechanism or not line.startswith("**Proof.**"):
                    continue
                key = mechanism
            else:
                if not line[0].isalpha() or (i and lines[i-1]) or (i+1 < len(lines) and lines[i+1]):
                    continue
                key = f"{chapter}:{i+1}"
            # The generated reference, image, caption and table travel with the lead.
            last = None
            lead = lines[i+2] if i + 2 < len(lines) else ""
            if re.fullmatch(r"\*See \[.+\]\(figures/intake-[0-9a-f]{16}\.svg\)\*", lead):
                last = i + 8  # Table header after the reference, image and caption.
            elif lead.startswith("!["):
                last = i + 6  # Authored figures can omit the generated reference.
            if last is not None:
                if last >= len(lines) or not lines[last].startswith("|"):
                    raise ValueError("Missing figure table")
                while last + 1 < len(lines) and lines[last+1].startswith("|"):
                    last += 1
            spots[key] = Spot(path, i, line, section, revision, figure_end=last)
    return spots


def validate(spot, edit):
    if not spot or edit.get("current") != spot.current or edit.get("revision") != spot.revision:
        raise ValueError("Unknown or changed handbook paragraph")
    kind, operation, change = edit.get("kind"), edit.get("operation"), edit.get("change")
    if kind not in ("new", "clarify", "narrow", "verify", "supersede", "retire"):
        raise ValueError("Unknown decision type")
    if spot.figure_end is not None and (operation == "remove" or (operation == "replace" and "diagram" in edit)):
        raise ValueError("Keep the existing figure with its explanation. Replace only the prose or add after it.")
    if operation == "remove" or kind == "retire":
        if (kind != "retire" or operation != "remove" or change != ""
                or spot.prefix or edit["target"].startswith("ENG-M")):
            raise ValueError("Only standalone chapter prose can be retired")
        return
    if spot.prefix and kind == "new":
        raise ValueError("A new decision cannot replace an existing audit field")
    if change == spot.current:
        raise ValueError("Paragraph already present")
    if operation == "after" and (spot.prefix or kind != "new"):
        raise ValueError("Only a distinct decision can add a paragraph outside the chapter audit")
    if operation not in ("after", "replace") or (
            operation == "replace" and edit["target"].startswith("ENG-M")):
        raise ValueError("Invalid paragraph operation")
    limit = 1 if spot.prefix or edit["target"].startswith("ENG-M") else 3
    parts = change.split("\n\n") if isinstance(change, str) else []
    if (not parts or len(parts) > limit or len(change) > 1000
            or any(not p or not p[0].isalpha() or not p.isprintable() for p in parts)
            or (spot.prefix and "**" in change)
            or re.search(r"[<>\[\]|;]|```|://", change)):
        raise ValueError(f"Expected up to {limit} plain paragraphs separated by blank lines")


def reviewed_edits(proposal):
    return _review(proposal)[0]


def _review(proposal):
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
    figure = None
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
        if "diagram" in item or "figure_hash" in item:
            if (related or spot.prefix or key.startswith("ENG-M") or item["operation"] == "remove"
                    or not isinstance(item.get("diagram"), dict)):
                raise ValueError("A diagram needs a single standalone prose addition or replacement")
            figure = diagrams.build(item["diagram"])
            if item.get("figure_hash") != diagrams.digest(figure):
                raise ValueError("Missing or changed reviewed figure. Review the proposal again.")
            path = recovery.figure_path(spot.path.parent, figure.name)
            if path.exists():
                recovery.check_figure(path, figure.svg)
        selected[key] = (spot, item)
    return list(selected.values()), figure


def action(edit):
    return edit["operation"], edit["change"], edit.get("figure_hash")


def preview(proposal):
    """Compare the same excerpts we publish, including retained text, field labels and figures."""
    edits, figure = _review(proposal)
    excerpts = {}
    for spot, edit in edits:
        if edit["operation"] == "remove":
            excerpts[edit["target"]] = ""
            continue
        original = spot.path.read_bytes()
        lines = render(original, [(spot, edit, figure)]).decode("utf8").splitlines()
        tail = len(original.splitlines()) - (spot.figure_end or spot.line) - 1
        excerpts[edit["target"]] = "\n".join(lines[spot.line:len(lines) - tail])
    return excerpts


def render(original, edits):
    lines = original.decode("utf8").splitlines(keepends=True)
    for spot, edit, figure in sorted(edits, key=lambda pair: pair[0].line, reverse=True):
        if edit["operation"] == "remove":
            end = spot.line + 1
            if end < len(lines) and not lines[end].strip():
                end += 1
            del lines[spot.line:end]
            continue
        change = edit["change"]
        parts = change.split("\n\n")
        if len(set(parts)) != len(parts) or set(parts).intersection(line.rstrip("\r\n") for line in lines):
            raise ValueError("Paragraph already present")
        after = edit["operation"] == "after"
        index = spot.figure_end if after and spot.figure_end is not None else spot.line
        current = lines[index].rstrip("\r\n")
        end = lines[index][len(current):]
        newline = end or "\n"
        prefix = current + newline * 2 if after else spot.prefix
        change = change.replace("\n", newline)
        if figure:
            change += newline * 2 + figure.markdown.replace("\n", newline)
        lines[index] = prefix + change + end
    return "".join(lines).encode("utf8")


def apply(proposal, pending=None, receipt=None):
    return apply_all([proposal], pending, receipt)


def apply_all(proposals, pending, receipt):
    """Validate all destinations against one revision and write each chapter once."""
    files, targets, figures = {}, {}, {}
    for proposal in proposals:
        edits, figure = _review(proposal)
        for spot, edit in edits:
            if spot in targets:
                if targets[spot] != action(edit):
                    raise ValueError("Conflicting changes to the same paragraph")
                continue
            targets[spot] = action(edit)
            if figure:
                path = spot.path.parent / "figures" / figure.name
                if figures.setdefault(path, figure.svg) != figure.svg:
                    raise ValueError("Conflicting figure contents")
            files.setdefault(spot.path, []).append((spot, edit, figure))

    prepared = {}
    for path, edits in files.items():
        original = path.read_bytes()
        if any(sha256(original).hexdigest() != spot.revision for spot, _, _ in edits):
            raise ValueError("The reviewed chapter has changed")
        prepared[path] = original, render(original, edits)

    with recovery.transaction(prepared, figures, pending, receipt) as written:
        for path, (original, updated) in prepared.items():
            if path.resolve() != path or path.read_bytes() != original:
                raise ValueError("The reviewed chapter has changed")
            written.append(path)
            write(path, updated)
        handbook.check()
        for path, data in figures.items():
            recovery.check_figure(path, data)
    return ", ".join(routing.name(path) for path in written)
