"""Serialize approved edits and undo an interrupted write before the next scan."""
from contextlib import contextmanager
import errno
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from . import routing


def write(path, data):
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(data)
    try:
        if path.exists():
            temp.chmod(path.stat().st_mode & 0o777)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


class Busy(Exception):
    """Another intake owns this link or replay."""


@contextmanager
def exclusive(path, wait=False):
    # The OS releases this lock even when the process exits abnormally.
    with path.open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK if wait else msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX if wait else fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            if wait or exc.errno not in (errno.EAGAIN, errno.EACCES):
                raise
            raise Busy from exc
        yield


@contextmanager
def writer(state):
    with exclusive(state / "writer.lock", wait=True):
        pending = state / "pending"
        if pending.exists():
            recover(pending)
        yield pending


def journal(pending, receipt, prepared):
    files = {routing.name(path): [before.decode("utf8"), sha256(after).hexdigest()]
             for path, (before, after) in prepared.items()}
    write(pending, json.dumps({"receipt": receipt.name, "files": files}).encode())


def recover(pending):
    saved = json.loads(pending.read_bytes())
    if not re.fullmatch(r"[0-9a-f]{64}\.json", saved["receipt"]):
        raise ValueError("Invalid intake receipt name")
    receipt = pending.parent / saved["receipt"]
    result = json.loads(receipt.read_bytes())
    if result.get("status") != "applied":
        chapters = {routing.name(p): p for p in routing.chapters()}
        for name, (original, applied_hash) in saved["files"].items():
            # Legacy journals stored just the engineering basename.
            path = chapters.get(name if "/" in name else "engineering/" + name)
            if path is None:
                raise ValueError("Cannot recover missing or relocated chapter")
            if sha256(path.read_bytes()).hexdigest() == applied_hash:
                write(path, original.encode("utf8"))
        result["status"] = "incomplete"
        result.setdefault("reason", "Interrupted write. Restored unchanged destinations.")
        write(receipt, json.dumps(result).encode())
    pending.unlink()
