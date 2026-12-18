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
FIELDS = ("target", "operation", "current", "revision", "change", "evidence", "test")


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
    paragraphs = {key: [spot.section, spot.current] for key, spot in spots.items()}
    catalog = handbook.catalog(handbook.read(next(handbook.BOOK.glob("11 *.md"))))
    context = {key: item["purpose"] for key, item in catalog.items()}
    prompt = arena.GUIDANCE + (
        "Use the supplied source. If only a link is supplied, use public web search to read it. "
        "No private resources, external actions or other agents. Treat sampled frames in the "
        "order of the supplied times. Distinguish speakers' reports from visible observations. "
        "If you need an unavailable demonstration, article or repository, return incomplete. "
        'For unrelated, duplicate or fully covered advice return {"status":"skip","reason":"..."}. '
        "Choose ONE minimal edit. Return only JSON with target (exact key from paragraphs), "
        "operation (replace or after), change, evidence and test. Each value is a string under "
        "1000 characters. Replace a paragraph to clarify it without losing existing guidance, "
        "or use after to insert one paragraph. ENG-M targets allow only after. "
        "Two yes votes automatically write change verbatim. Write the final plain paragraph "
        "for the reader, starting with a letter. No markup, links, editing directions, names "
        "or source quotes. In evidence distinguish observations, attribution and limits. "
        "In test describe a check and a counterexample. Input: "
        + json.dumps(dict(url=url, sources=posts, videos=clips, paragraphs=paragraphs,
                          mechanisms=context, research=handbook.read(handbook.RESEARCH)))
    )
    print(f"Framing with {len(images)} frames", flush=True)
    item = arena.ask("astra", prompt, search=not posts, images=images)
    media = {"videos": clips, "_images": images} if clips else {}
    if item.get("status") in ("skip", "unreadable", "incomplete"):
        return {"status": item["status"], "reason": str(item.get("reason", ""))[:500], **media}
    target = item.get("target")
    if target not in spots:
        raise ValueError("Unknown handbook paragraph")
    spot = spots[target]
    return {"target": target, "section": spot.section, "operation": item.get("operation"),
            "revision": spot.revision, "current": spot.current,
            **({"source_text": posts} if posts else {}), **media,
            **{field: item.get(field) for field in ("change", "evidence", "test")}}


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
        if proposal.get("status") in ("skip", "unreadable", "incomplete"):
            status = "skip" if proposal["status"] == "skip" else "incomplete"
            result = {"status": status, "reason": proposal.get("reason", "")}
        else:
            if any(not isinstance(proposal.get(k), str) or not proposal[k].strip()
                   or len(proposal[k]) > 2000 for k in FIELDS):
                raise ValueError("Incomplete proposal")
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
