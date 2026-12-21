"""Serialize approved edits and undo an interrupted write before the next scan."""
from contextlib import contextmanager, ExitStack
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


def figure_path(book, name):
    if book not in routing.books() or not re.fullmatch(r"intake-[0-9a-f]{16}\.svg", name):
        raise ValueError("Invalid intake figure destination")
    path = book / "figures" / name
    if (path.parent.is_symlink() or path.is_symlink() or path.resolve() != path
            or (path.exists() and not path.is_file())):
        raise ValueError("Unexpected intake figure location")
    return path


def check_figure(path, data):
    figure_path(path.parent.parent, path.name)
    if path.read_bytes() != data:
        raise ValueError("Existing figure differs from reviewed contents")


def fingerprint(path):
    info = path.stat()
    return [info.st_dev, info.st_ino, sha256(path.read_bytes()).hexdigest()]


def remove_created(created):
    for path, expected in created.items():
        figure_path(path.parent.parent, path.name)
        if path.exists() and fingerprint(path) == expected:
            path.unlink()


@contextmanager
def transaction(prepared, figures, pending, receipt):
    """Publish complete SVGs without replacing a file that appeared after review."""
    created, staged, written = {}, {}, []
    with ExitStack() as cleanup:
        for path, data in figures.items():
            figure_path(path.parent.parent, path.name)
            if path.exists():
                check_figure(path, data)
                continue
            path.parent.mkdir(exist_ok=True)
            with NamedTemporaryFile(dir=pending.parent if pending else path.parent, delete=False) as stream:
                temp = Path(stream.name)
                cleanup.callback(temp.unlink, missing_ok=True)
                stream.write(data)
            staged[path] = temp
            # A hard link preserves the file identity recorded before publication.
            created[path] = fingerprint(temp)
        if pending is not None:
            journal(pending, receipt, prepared, created)
        try:
            for path, temp in staged.items():
                figure_path(path.parent.parent, path.name)
                path.hardlink_to(temp)
            yield written
        except BaseException as exc:
            if pending is not None and not isinstance(exc, Exception):
                raise  # The next writer will recover the interrupted transaction.
            for path in reversed(written):
                original, updated = prepared[path]
                if path.resolve() == path and path.is_file() and path.read_bytes() == updated:
                    write(path, original)
            remove_created(created)
            raise


def journal(pending, receipt, prepared, created=None):
    files = {routing.name(path): [before.decode("utf8"), sha256(after).hexdigest()]
             for path, (before, after) in prepared.items()}
    saved = {"receipt": receipt.name, "files": files}
    if created:
        saved["figures"] = {f"{p.parent.parent.name}/figures/{p.name}": stamp
                            for p, stamp in created.items()}
    write(pending, json.dumps(saved).encode())


def recover(pending):
    saved = json.loads(pending.read_bytes())
    if not re.fullmatch(r"[0-9a-f]{64}\.json", saved["receipt"]):
        raise ValueError("Invalid intake receipt name")
    receipt = pending.parent / saved["receipt"]
    result = json.loads(receipt.read_bytes())
    if result.get("status") != "applied":
        chapters = {routing.name(p): p for p in routing.chapters()}
        books = {p.parent.name: p.parent for p in chapters.values()}
        created = {}
        for key, stamp in saved.get("figures", {}).items():
            slug, _, name = key.partition("/figures/")
            if slug not in books:
                raise ValueError("Cannot recover missing or relocated handbook")
            created[figure_path(books[slug], name)] = stamp
        for name, (original, applied_hash) in saved["files"].items():
            # Legacy journals stored just the engineering basename.
            path = chapters.get(name if "/" in name else "engineering/" + name)
            if path is None:
                raise ValueError("Cannot recover missing or relocated chapter")
            if sha256(path.read_bytes()).hexdigest() == applied_hash:
                write(path, original.encode("utf8"))
        remove_created(created)
        result["status"] = "incomplete"
        result.setdefault("reason", "Interrupted write. Restored unchanged destinations.")
        write(receipt, json.dumps(result).encode())
    pending.unlink()
