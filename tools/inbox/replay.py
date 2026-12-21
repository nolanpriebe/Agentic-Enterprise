"""Re-read the source index, checkpoint each decision and commit compatible edits together."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
import re

from .routing import books, revision
from . import adoption, arena, consistency, figure_source, handbook, identity, recovery, report, resolve_vote, review, save


def indexed(requested=None):
    index = handbook.read(handbook.RESEARCH)
    urls = {}
    for url in re.findall(r"^\|\s*\[.*?\]\((https://[^)\s]+)\)", index, re.MULTILINE):
        urls.setdefault(identity(url), url)
    if not urls:
        raise ValueError("No indexed sources found")
    if requested:
        key = identity(requested)
        if key not in urls:
            raise ValueError("Replay needs an indexed source. Submit new links without --replay.")
        return [urls[key]]
    return list(urls.values())


def compatible(items):
    accepted = []
    for item in items:
        if item["status"] == "accepted":
            item["status"] = resolve_vote(item)
            if item["status"] == "accepted":
                accepted.append(item)
    targets = defaultdict(set)
    for item in accepted:
        proposal = item["proposal"]
        for edit in [proposal, *proposal.get("edits", [])]:
            targets[edit["target"]].add(adoption.action(edit))
    for item in accepted:
        proposal = item["proposal"]
        conflicts = [edit["target"] for edit in [proposal, *proposal.get("edits", [])]
                     if len(targets[edit["target"]]) > 1]
        if conflicts:
            item.update(status="conflict", reason="Competing edits at " + ", ".join(conflicts))
    return [item for item in accepted if item["status"] == "accepted"]


def resumable(items):
    """Reuse a pending vote only when its prior comparison still has an exact citation."""
    done, rows = {}, {}
    number = 0
    for item in items:
        if item["status"] == "incomplete":
            continue
        if item["status"] == "accepted":
            if resolve_vote(item) != "accepted":
                continue
            proposal = item["proposal"]
            if "diagram" in proposal or "figure_hash" in proposal:
                try:
                    adoption.reviewed_edits(proposal)
                    if proposal["diagram"]["source_url"] != figure_source(item["url"]):
                        continue
                except ValueError:
                    continue  # The renderer or reviewed output changed. Request a fresh review.
            check = item.get("consistency")
            if not rows:
                rows = dict(consistency.passages())
            if (not consistency.verified(check, rows) or check["status"] != "distinct"
                    or "passage" not in check):
                continue
            number += 1
            for key, edit in consistency.pending_changes(item["proposal"], number):
                if edit["change"]:
                    rows[key] = edit["change"]
        done[item["url"]] = item
    return done


def run(urls, state, prepare, vote, *, fresh=False):
    """Never reuse votes across a change of models, source set or handbook contents."""
    state.mkdir(parents=True, exist_ok=True)
    versions = {book.name: handbook.version(book) for book in books()}
    key = json.dumps(["replay", urls, arena.MODELS, versions], sort_keys=True)
    receipt = state / (sha256(key.encode()).hexdigest() + ".json")
    with recovery.exclusive(state / "replay.lock"):
        with recovery.writer(state):
            handbook.check()
            before = revision()
            previous = json.loads(receipt.read_bytes()) if receipt.exists() and not fresh else {}
            if previous.get("status") == "stale" or previous.get("after", previous.get("before")) != before:
                previous = {}
            done = resumable(previous.get("items", []))
            items = list(done.values())
            batch = dict(kind="replay", models=arena.MODELS, versions=versions,
                         before=before, status="running", items=items)
            save(receipt, batch)

        def check_revision():
            if revision() != before:
                batch.update(status="stale", reason="Handbook changed during replay. Run again.")
                save(receipt, batch)
                raise ValueError(batch["reason"])

        for number, url in enumerate(urls, 1):
            print(f"[{number}/{len(urls)}] {url}", flush=True)
            if url in done:
                print("Resumed", done[url]["status"], flush=True)
                continue
            check_revision()
            pending_edits = [i["proposal"] for i in items if i["status"] == "accepted"]
            item = review(url, prepare, vote, pending_edits)
            items.append(item)
            save(receipt, batch)
            report(item)

        with recovery.writer(state) as pending:
            check_revision()
            ready = compatible(items)
            if ready:
                try:
                    batch["files"] = adoption.apply_all([i["proposal"] for i in ready], pending, receipt)
                except (ValueError, OSError, RuntimeError) as exc:
                    if pending.exists():
                        recovery.recover(pending)
                    batch.update(status="incomplete", reason=str(exc)[:300])
                    save(receipt, batch)
                    raise
                for item in ready:
                    item["status"] = "applied"
            batch.update(status="applied" if ready else "complete", after=revision())
            save(receipt, batch)
            if pending.exists():
                recovery.recover(pending)
    for item in items:
        if item["status"] == "conflict":
            print(item["url"], item["reason"])
    counts = Counter(item["status"] for item in items)
    print("Replay results", dict(counts), f"({len(done)} resumed, {len(ready)} applied this run)", receipt, flush=True)
    return counts
