"""Derive editable destinations and the revision from the installed handbooks."""
from hashlib import sha256

from .. import publication


def books():
    for slug in publication.BOOKS:
        book = publication.book_path(slug)
        if book.is_dir():
            if book.resolve() != publication.ROOT.resolve() / "handbooks" / slug:
                raise ValueError(f"Unexpected handbook location for {slug}")
            yield book


def chapters():
    for book in books():
        for path in sorted(book.glob("[0-9][0-9] *.md")):
            number = path.name[:2]
            if number == "00" or (book == publication.BOOK and number > "11"):
                continue
            if not path.is_symlink() and path.is_file():
                yield path


def name(path):
    return f"{path.parent.name}/{path.name}"


def no_edit(item):
    status = item.get("status")
    domain = item.get("domain")
    reason = item.get("reason")
    if status in ("skip", "covered", "research", "incomplete", "unreadable"):
        status = "incomplete" if status == "unreadable" else status
    elif "status" in item:
        raise ValueError("Unexpected decision status")
    elif "domain" in item and domain not in [book.name for book in books()]:
        status = "research"
        reason = "No matching handbook. " + str(reason or item.get("difference", ""))
    else:
        return None
    if status == "research" and not reason:
        reason = "Unresolved decision. Revisit when evidence changes."
    result = {"status": status, "reason": " ".join(str(reason or "").split())[:500]}
    if domain or status == "research":
        result["domain"] = " ".join(str(domain or "unknown").split())[:80]
    return result


def notes(item):
    """Keep secondary observations as evidence only, even if they contain edit fields."""
    raw = item.get("notes")
    if not isinstance(raw, list):
        return {}
    return {"notes": [{"domain": n["domain"][:80], "reason": n["reason"][:500]}
                      for n in raw[:3] if isinstance(n, dict)
                      and all(isinstance(n.get(k), str) for k in ("domain", "reason"))]}


def revision():
    digest = sha256()
    paths = set()
    for book in books():
        paths.update(publication.bundle(book.name))
    for path in sorted(paths):
        digest.update(path.relative_to(publication.ROOT).as_posix().encode() + b"\0")
        digest.update(sha256(path.read_bytes()).digest())
    return digest.hexdigest()
