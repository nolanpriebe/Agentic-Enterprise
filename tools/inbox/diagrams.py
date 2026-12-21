"""Render optional intake figures offline from the same rows as the text alternative."""
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from pathlib import Path
import re

from .. import publication


GUIDE = (
    "For the optional top-level diagram object give kind branches for paths through one decision "
    "or sequence for ordered handoffs. Give rows as 2-4 arrays of three short strings each "
    "(Condition, Action, Outcome or From, Action, To respectively), no header. Use consistent "
    "participant names and distinct endpoints. Teach one relationship at a time. Keep system "
    "boundaries separate from individual incidents. Avoid invented IDs and unexplained shorthand. "
    "For sequence actions, use an active verb and name what the sender passes to the receiver, "
    "as in 'Send draft for review'. If the response matters, "
    "name who responds in alt or title, or show a separate reverse arrow. "
    "Use short words, at most 26 characters per cell. Give title "
    "(specific takeaway, 60 characters max), alt (describe the result, 240), why (what can "
    "readers infer faster than with prose or a table alone, 240), source_label (named "
    "source, 64) and scope (assumptions or limits, 120). Plain text only, no paths, "
    "markup, URLs or other fields. "
)
_LIMITS = {"title": 60, "alt": 240, "why": 240, "source_label": 64, "scope": 120}
_HEADERS = {"branches": ("Condition", "Action", "Outcome"), "sequence": ("From", "Action", "To")}
_INK, _TEAL, _RULE = "#192f45", "#006e68", "#c5d1d9"


@dataclass(frozen=True)
class Figure:
    name: str
    svg: bytes
    markdown: str


def digest(fig):
    return sha256(fig.svg + b"\0" + fig.markdown.encode("utf-8")).hexdigest()


def _plain(value, field, limit):
    if (not isinstance(value, str) or len(value) > limit or value != " ".join(value.split())
            or not re.search(r"\w", value) or not value.isprintable()
            or re.search(r"[<>|*_`~\[\]\\/;@$]|\w\.[a-zA-Z]|[a-zA-Z]:\S", value)):
        raise ValueError(f"Use plain diagram {field} without paths or markup, up to {limit} characters")


def build(diagram):
    from . import identity

    if not isinstance(diagram, dict) or diagram.keys() != _LIMITS.keys() | {"kind", "rows", "source_url"}:
        raise ValueError("Expected only the specified diagram fields and a bound source URL")
    kind, rows, url = diagram["kind"], diagram["rows"], diagram["source_url"]
    if not isinstance(kind, str) or kind not in _HEADERS:
        raise ValueError("Use branches or sequence for diagram kind")
    if not isinstance(url, str) or not url.isprintable() or re.search(r"""[()\[\]"'`]""", url):
        raise ValueError("Expected an HTTPS article URL safe for a Markdown link")
    identity(url)
    for field, limit in _LIMITS.items():
        _plain(diagram[field], field, limit)
    if (not isinstance(rows, list) or not 2 <= len(rows) <= 4
            or not all(isinstance(row, list) and len(row) == 3 for row in rows)):
        raise ValueError("Expected 2-4 diagram rows with three cells each")
    for row in rows:
        for cell in row:
            _plain(cell, "cell", 26)

    title, alt = diagram["title"], diagram["alt"]
    svg = _svg(title, alt, kind, rows)
    name = f"intake-{sha256(svg).hexdigest()[:16]}.svg"
    table = "\n".join("| " + " | ".join(row) + " |" for row in (_HEADERS[kind], ["---"] * 3, *rows))
    markdown = (f"*See [{title}](figures/{name})*\n\n"
                f"![{alt}](figures/{name})\n\n"
                f"<sub>Source · [{diagram['source_label']}]({url}) · {diagram['scope']}</sub>\n\n{table}")
    publication._check_figures(Path(name), markdown)
    return Figure(name, svg, markdown)


def _wrap(value, width, size=26, limit=3):
    # Budget glyph advances in hundredths of an em, rounding up for Arial Bold.
    def advance(c):
        if c in " .,ilI'!:’":
            return 34
        if c in "frt()-":
            return 42
        if c in "abcdefghjknopqsuvxyz0123456789":
            return 64
        if c in "ABCDEFGHJKLNOPQRSTUVXYZw&":
            return 80
        return 105

    def width_of(text):
        return sum(map(advance, text)) * size

    lines = [""]
    for word in value.split():
        candidate = (lines[-1] + " " + word).strip()
        if width_of(candidate) <= width * 100:
            lines[-1] = candidate
        elif len(lines) == limit or width_of(word) > width * 100:
            raise ValueError(f"Shorten diagram text to fit or omit the figure: {value}")
        else:
            lines.append(word)
    if len(lines) == 2:
        # Balance short phrases so a trailing number rarely sits on its own.
        splits = ((value[:i], value[i+1:]) for i, char in enumerate(value) if char == " ")
        return min(splits, key=lambda pair: max(map(width_of, pair)))
    return lines


def _text(x, y, lines, color=_INK, size=26, weight=700, anchor="middle"):
    return "".join(f'<text x="{x}" y="{y + i * (size + 5)}" text-anchor="{anchor}" '
                   f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(line)}</text>\n'
                   for i, line in enumerate(lines))


def _arrow(start, end, y, lines):
    sign = 1 if start < end else -1
    return (_text((start + end) // 2, y - 16 - 31 * (len(lines) - 1), lines, weight=400)
            + f'<path d="M{start} {y}H{end - sign * 10}" stroke="{_TEAL}" stroke-width="3"/>'
            f'<circle cx="{start}" cy="{y}" r="5" fill="{_TEAL}"/>'
            f'<path d="M{end} {y}l{-sign * 17} -9v18Z" fill="{_TEAL}"/>\n')


def _branches(out, top, rows):
    for x, label, anchor in zip((88, 470, 644), _HEADERS["branches"], ("start", "middle", "start")):
        out.append(_text(x, top + 38, [label.upper()], "#495f72", 22, anchor=anchor))
    y = top + 54
    centers = []
    for condition, action, outcome in rows:
        left, middle, right = _wrap(condition, 222), _wrap(action, 282), _wrap(outcome, 224)
        height = max(len(left), len(middle), len(right)) * 31 + 56
        center = y + height // 2
        centers.append(center)
        out.append(_text(88, center + 9 - 15 * (len(left) - 1), left, anchor="start"))
        out.append(_arrow(324, 616, center + 20 + 15 * (len(middle) - 1), middle))
        out.append(_text(644, center + 9 - 15 * (len(right) - 1), right, _TEAL, anchor="start"))
        y += height
    first, last = centers[0], centers[-1]
    fork = f"M72 {first}H58q-12 0 -12 12V{last - 12}q0 12 12 12H72 M24 {(first + last) // 2}H46"
    fork += "".join(f" M46 {mid}H72" for mid in centers[1:-1])
    out.append(f'<path d="{fork}" stroke="#74889a" stroke-width="4" fill="none"/>\n')
    return y + 8


def _sequence(out, top, rows):
    actors = list(dict.fromkeys(actor for a, _, b in rows for actor in (a, b)))
    step = min(520, 780 // len(actors))
    lanes = {a: 476 + (2 * i + 1 - len(actors)) * step // 2 for i, a in enumerate(actors)}
    labels = [_wrap(a, min(310, step - 18)) for a in actors]
    y = top + 22 + 31 * max(map(len, labels))
    for x, lines in zip(lanes.values(), labels):
        out.append(_text(x, y - 31 * (len(lines) - 1), lines))
    start = y + 18
    for number, (a, action, b) in enumerate(rows, 1):
        if a == b:
            raise ValueError("Use distinct participants for each diagram handoff")
        left, right = lanes[a], lanes[b]
        lines = _wrap(action, abs(right - left) - 20)
        y += 64 + 31 * len(lines)
        center = y - 18 - 15 * (len(lines) - 1)
        out.append(f'<circle cx="48" cy="{center}" r="21" fill="{_INK}"/>')
        out.append(_text(48, center + 8, [str(number)], "white", 23))
        if abs(right - left) > step:  # Keep intervening lifelines out of the label.
            out.append(f'<rect x="{min(left, right) + 6}" y="{y - 31 * len(lines) - 10}" '
                       f'width="{abs(right - left) - 12}" height="{31 * len(lines) + 4}" fill="white"/>')
        out.append(_arrow(left, right, y, lines))
    for x in lanes.values():
        out.insert(0, f'<path d="M{x} {start}V{y + 22}" stroke="{_RULE}" stroke-width="3" '
                      'stroke-dasharray="7 6"/>\n')
    return y + 42


def _svg(title, alt, kind, rows):
    headline = _wrap(title, 836, 34, 2)
    top = 40 + 39 * len(headline)
    body = []
    layout = _branches if kind == "branches" else _sequence
    height = layout(body, top, rows)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" '
            f'viewBox="0 0 900 {height}" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(alt)}</desc>\n'
            f'<rect width="900" height="{height}" fill="white"/>\n'
            '<g font-family="Arial, Helvetica, sans-serif">\n'
            + _text(32, 53, headline, size=34, anchor="start")
            + f'<path d="M32 {top}H868" stroke="{_RULE}" stroke-width="2"/>\n'
            + "".join(body) + "</g>\n</svg>\n").encode("utf-8")
