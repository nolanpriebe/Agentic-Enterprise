"""Local watch adapter. Keep media temporary and never turn partial input into a vote."""
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit


class MissingEvidence(RuntimeError):
    """Safe explanation for a local receipt."""


def post_videos(media):
    if not media:
        return []
    if not isinstance(media, dict):
        raise MissingEvidence("Unknown post attachment")
    videos = media.get("videos") or []
    if not videos or media.get("photos") or len(media.get("all") or videos) != len(videos):
        raise MissingEvidence("Unreviewed post attachment")
    urls = []
    for item in videos:
        url = item.get("url", "") if isinstance(item, dict) else ""
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.netloc != "video.twimg.com" or not parts.path.endswith(".mp4"):
            raise MissingEvidence("Unsupported video source")
        urls.append(url)
    return urls


def watch(url):
    if os.getenv("CI") or os.getenv("HANDBOOK_OFFLINE"):
        raise MissingEvidence("Live video intake is disabled during verification")
    script = Path.home() / ".agents/skills/watch/scripts/watch.py"
    if not script.is_file():
        raise MissingEvidence("Install the shared watch skill for video intake")
    with TemporaryDirectory(prefix="intake-video-") as folder:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), url, "--engine", "local",
             "--detail", "balanced", "--fps", "1", "--max-frames", "12", "--no-dedup",
             "--resolution", "1024", "--out-dir", folder],
            cwd=folder, capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=1200, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        if result.returncode:
            raise MissingEvidence("Watch failed. Check the downloader and transcription setup.")
        return parse_report(result.stdout, Path(folder))


def parse_report(report, root):
    header, _, body = report.partition("\n## Frames\n")
    listing, _, speech = body.partition("\n## Transcript\n")
    if "## Unavailable evidence" in report or "**Result:** partial" in header:
        raise MissingEvidence("Watch reported partial evidence")
    frames = []
    times = []
    for filename, timestamp in re.findall(r"(?m)^- `([^`]+)` \(t=([\d:]+),", listing):
        path = Path(filename).resolve()
        if not path.is_relative_to(root.resolve()) or path.suffix.lower() != ".jpg":
            raise MissingEvidence("Invalid frame location")
        frames.append(path.read_bytes())
        times.append(timestamp)
    count = re.search(r"\*\*Frames:\*\* (\d+) selected", header)
    if not frames or not all(frames) or not count or int(count[1]) != len(frames):
        raise MissingEvidence("Missing video frames")
    info = re.search(r"\*\*Transcript:\*\* (.+)", header)
    duration = re.search(r"\*\*Duration:\*\* (.+)", header)
    if not info or not duration:
        raise MissingEvidence("Missing watch metadata")
    transcript = speech.partition("\n```\n")[2].rpartition("\n```")[0].strip()
    if not transcript and info[1] not in ("no speech", "no audio stream"):
        raise MissingEvidence("Missing transcript. Check the watch speech backend.")
    return {"duration": duration[1], "times": times, "audio": info[1],
            "transcript": transcript}, frames
