"""Apply the exact handbook edit approved by two independent reviewers."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.parse import urlsplit
from urllib.request import urlopen
from http.client import HTTPException

if __package__:
    from . import adoption, arena, handbook, video
else:
    import adoption
    import arena
    import handbook
    import video

INBOX = handbook.ROOT / "research/inbox"
STATE = handbook.ROOT / ".intake"
FIELDS = ("target", "kind", "operation", "current", "revision", "change", "evidence", "difference", "test")
NO_EDIT = ("skip", "covered", "research", "incomplete", "unreadable")


def links(folder):
    for path in sorted(folder.iterdir()):
        if (path.is_symlink() or not path.is_file() or path.suffix.lower() not in
                {".txt", ".url", ".md"} or path.stat().st_size > 131072):
            continue
        for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            url = line.strip().removeprefix("URL=").strip()
            if re.fullmatch(r"https://[^\s<>]+", url):
                yield url


def identity(url):
    u = urlsplit(url)
    if (u.scheme != "https" or u.username is not None or u.port not in (None, 443)
            or not re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]{2,}", u.hostname or "")
            or u.hostname.endswith((".local", ".localhost", ".internal", ".lan", ".home"))
            or re.search(r"(?i)(token|sig(nature)?|password|secret|api.?key|auth|credential)=", url)):
        raise ValueError("Only public HTTPS articles without credentials are eligible")
    return sha256(json.dumps(handbook.source_key(url)).encode()).hexdigest()


def public_post(url):
    """Read public X text and its quoted source. Never forward query parameters."""
    key = handbook.source_key(url)
    if key[0] != "post" or not re.fullmatch("[0-9]{1,20}", key[1]):
        return []
    try:
        with urlopen(f"https://api.fxtwitter.com/i/status/{key[1]}", timeout=15) as r:
            post = json.loads(r.read(512_000))["tweet"]
        if str(post["id"]) != key[1]:
            return []
        evidence = []
        for item in (post, post.get("quote")):
            if not isinstance(item, dict) or not re.fullmatch("[0-9]{1,20}", str(item.get("id"))):
                continue
            text = item.get("text")
            videos = video.post_videos(item.get("media"))
            if not isinstance(text, str) or (not text.strip() and not videos):
                raise video.MissingEvidence("Missing post content")
            evidence.append({"url": "https://x.com/i/status/" + str(item["id"]),
                             "text": text, "videos": videos})
        return evidence
    except (HTTPException, OSError, ValueError, TypeError, KeyError, AttributeError):
        return []


def frame(url):
    key = handbook.source_key(url)
    posts = public_post(url)
    if key[0] == "post":
        if not posts:
            raise video.MissingEvidence("Cannot verify the post and its attachments")
        url = posts[0]["url"]
    if key[0] == "video" or urlsplit(url).path.lower().endswith((".mp4", ".webm", ".mov")):
        posts = [{"url": url, "videos": [url]}]
    images, clips = [], []
    for post in posts:
        for source in post.pop("videos"):
            print("Reading video with watch", flush=True)
            clip, frames = video.watch(source)
            clips.append(dict(clip, source=post["url"]))
            images.extend(frames)

    spots = adoption.locations()
    # Preserve neighboring guidance, including tables that cannot themselves be edited.
    sections = {}
    for key, spot in spots.items():
        if spot.path not in sections:
            sections[spot.path] = handbook.read(spot.path).splitlines()
        sections[spot.path][spot.line] = f"[{key}] " + sections[spot.path][spot.line]
    catalog = handbook.catalog(handbook.read(next(handbook.BOOK.glob("11 *.md"))))
    context = {key: [item["audit"], item["purpose"], item["proof"]] for key, item in catalog.items()}
    chapters = "\n".join("\n".join(lines) for path, lines in sections.items() if not path.name.startswith("11 "))
    prompt = arena.GUIDANCE + (
        "Use the supplied source. If only a link is supplied, use public web search to read it. "
        "No private resources, external actions or other agents. Treat sampled frames in the "
        "order of the supplied times. Distinguish speakers' reports from visible observations. "
        "If you need an unavailable demonstration, article or repository, return incomplete. "
        "First find the closest existing guidance across chapters, audit checks and mechanisms. "
        "Compare the decision a team or auditor would make today with the one supported by the source. "
        "For no edit return a JSON object with status and reason only: skip for unrelated or recycled material, "
        "covered for the same guidance in different words, research for promising but unresolved ideas. "
        "Otherwise return JSON strings target, kind, operation, change, evidence, difference and test, "
        "each under 1000 characters. In difference identify the closest passage and the judgment that "
        "would change. In test give a realistic failure, evidence to inspect and a valid alternative "
        "to leave alone. Prefer a shorter replacement. Choose kind clarify, narrow or verify for an "
        "existing decision. Use kind new only for an independent decision no existing check covers. "
        "Use operation replace on one labeled paragraph or Audit field. Only new may instead use "
        "after on a prose paragraph or ENG-M proof. Target is the bracketed key without brackets, "
        "e.g. 02:inspect or 07:35, or an exact ENG-M key. Preserve other obligations. "
        "Two yes votes write change verbatim. Write one plain paragraph starting with a letter, "
        "without markup, label, links, editing directions or source quotes. Show how to tell when "
        "the recommendation applies and when an alternative works. Put attribution and limits in evidence. "
        + json.dumps(dict(url=url, sources=posts, videos=clips, mechanisms=context,
                          research=handbook.read(handbook.RESEARCH)), ensure_ascii=False)
        + "\nCurrent chapters (only bracketed keys are editable):\n" + chapters
    )
    print(f"Framing with {len(images)} frames", flush=True)
    item = arena.ask("astra", prompt, search=not posts, images=images)
    media = {"videos": clips, "_images": images} if clips else {}
    if item.get("status") in NO_EDIT:
        return {"status": item["status"], "reason": str(item.get("reason", ""))[:500], **media}
    target = item.get("target")
    if not isinstance(target, str) or target not in spots:
        raise ValueError("Unknown handbook paragraph")
    spot = spots[target]
    # Let voters check the complete destination and cross-chapter decisions themselves.
    chapter = "\n".join(sections[spot.path])
    if target in catalog:
        chapter = chapter.split(f'<a id="{target.lower()}"></a>')[1].split('<a id="eng-m')[0]
    return {"target": target, "section": spot.section, "operation": item.get("operation"),
            "chapter": chapter, "related": handbook.chapter_audits(),
            "revision": spot.revision, "current": spot.current,
            **({"source_text": posts} if posts else {}), **media,
            **{field: item.get(field) for field in ("kind", "change", "evidence", "difference", "test")}}


def apply_vote(result):
    result["status"] = arena.verdict(result["votes"])
    if result["status"] == "accepted":
        try:
            result["file"] = adoption.apply(result["proposal"])
            result["status"] = "applied"
        except (OSError, ValueError, RuntimeError) as exc:
            result.update(status="incomplete", reason=str(exc)[:300])


def process(url, state=STATE, prepare=frame, vote=arena.compare):
    key = identity(url)
    if handbook.lookup(url, handbook.read(handbook.RESEARCH)):
        return "duplicate"
    state.mkdir(exist_ok=True, parents=True)
    receipt = state / (key + ".json")
    try:
        with receipt.open("x", encoding="utf-8") as file:
            json.dump({"url": url, "status": "started"}, file)
    except FileExistsError:
        return "duplicate"
    try:
        proposal = prepare(url)
        if proposal.get("status") in NO_EDIT:
            status = "incomplete" if proposal["status"] == "unreadable" else proposal["status"]
            result = {"status": status, "reason": proposal.get("reason", "")}
        else:
            if any(not isinstance(proposal.get(k), str) or not proposal[k].strip()
                   or len(proposal[k]) > 2000 for k in FIELDS):
                raise ValueError("Incomplete proposal")
            if proposal["kind"] not in ("clarify", "narrow", "verify", "new"):
                raise ValueError("Unknown decision type")
            spot = adoption.locations().get(proposal["target"])
            if not spot:
                raise ValueError("Unknown handbook paragraph")
            adoption.validate(spot, proposal)
            print("Starting independent reviews", flush=True)
            result = vote(proposal)
            result["proposal"] = {k: proposal[k] for k in FIELDS}
            apply_vote(result)
        if proposal.get("videos"):
            result["videos"] = [{k: v for k, v in clip.items() if k != "transcript"}
                                for clip in proposal["videos"]]
    except video.MissingEvidence as exc:
        result = {"status": "incomplete", "reason": str(exc)}
    except ValueError as exc:
        result = {"status": "incomplete", "reason": str(exc)[:300]}
    except (OSError, KeyError, TypeError, RuntimeError, subprocess.SubprocessError) as exc:
        result = {"status": "incomplete", "error": type(exc).__name__}
    result.update(url=url, version=handbook.version())
    temp = receipt.with_suffix(".tmp")
    temp.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    temp.replace(receipt)
    print(result["status"], receipt, flush=True)
    return result["status"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch", action="store_true", help="Watch until .intake/STOP exists")
    args = parser.parse_args()
    INBOX.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(exist_ok=True)
    previous = processed = None
    while True:
        if args.watch and (STATE / "STOP").exists():
            return
        try:
            batch = list(links(INBOX))
            if not args.watch or (batch == previous and batch != processed):
                for url in batch:
                    if args.watch and (STATE / "STOP").exists():
                        return
                    try:
                        if process(url) == "duplicate":
                            print("Skipped known link", flush=True)
                    except ValueError:
                        print("Skipped invalid link", flush=True)
                processed = batch
                if not args.watch:
                    return
            previous = batch
        except OSError:
            if not args.watch:
                raise
        time.sleep(5)


if __name__ == "__main__":
    main()
