"""Replay each wire format through the real reader and vote counter."""
import base64
import json
import os
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from tools import inbox, publication
from tools.inbox import adoption, arena, consistency, editorial, routing, sources, video


class AdapterTests(unittest.TestCase):
    def test_quota_cools_only_the_missing_provider_and_expires(self):
        error = 'AGY_ERROR: {"error_code":429,"short_error":"Resets in 1h2m3s."}'
        limited = subprocess.CompletedProcess([], 3, stderr=error)
        ok = subprocess.CompletedProcess([], 0, stdout='{"status":"ok"}')
        with patch.dict(arena.COOLDOWNS, clear=True), patch.object(arena.time, "time") as clock, \
                patch.object(arena, "launch", side_effect=[limited, ok, ok]) as launch:
            clock.return_value = 100
            with self.assertRaisesRegex(arena.QuotaExceeded, "Neon quota"):
                arena.ask("neon", "check")
            clock.return_value = 3822
            with self.assertRaises(arena.QuotaExceeded):
                arena.ask("neon", "check")
            self.assertEqual(launch.call_count, 1)
            self.assertEqual(arena.ask("opus", "check")["status"], "ok")
            clock.return_value = 3824
            self.assertEqual(arena.ask("neon", "check")["status"], "ok")

    def replay(self, name, raw, frames=(), code=0):
        def cli(args, cwd, input, **kwargs):
            if not frames:
                self.assertIn("proposal", args if name == "neon" else input)
                output = raw
            elif name == "opus":
                blocks = json.loads(input)["message"]["content"]
                self.assertEqual([base64.b64decode(b["source"]["data"]) for b in blocks[:-1]], list(frames))
                self.assertIn("proposal", blocks[-1]["text"])
                output = json.dumps({"type": "result", "is_error": False, "result": raw})
            else:
                files = sorted(Path(cwd).glob("*.jpg"))
                self.assertEqual([f.read_bytes() for f in files], list(frames))
                self.assertIn("proposal", input)
                if name == "astra":
                    self.assertEqual([a for a in args if a.startswith("--image=")],
                                     ["--image=" + f.name for f in files])
                    output = raw
                else:
                    reads = []
                    for f in files:
                        self.assertIn(f.name, input)
                        reads.append({"step_update": {"state": "DONE", "tool_name": "read_file",
                                      "tool_info": {"parameters": {"Path": f.name}}}})
                    reads.append({"event": "result", "result": {"status": "SUCCESS", "response": raw}})
                    output = "\n".join(map(json.dumps, reads))
            return subprocess.CompletedProcess(args, code, stdout=output)

        with patch.object(arena, "launch", cli):
            reply = arena.ask(name, "proposal", images=frames)
        return arena.ballot(reply, {"00:01", "00:02"} if frames else None)

    def test_opus_votes_and_checks_the_final_wording_at_high_effort(self):
        self.assertIn("opus", arena.VOTERS)
        self.assertEqual(set(editorial.CHECKERS), {"astra", "opus"})
        args = arena.command("opus", "proposal")
        self.assertEqual(args[0], "claude")
        self.assertEqual(args[args.index("--model") + 1], os.getenv("INTAKE_OPUS_MODEL", "claude-opus-5-6"))
        self.assertEqual(args[args.index("--effort") + 1], "high")

    def test_all_reviewers_share_text_and_frame_contracts(self):
        self.assertEqual(set(arena.VOTERS), {"astra", "opus", "neon"})
        for name in arena.VOTERS:
            for frames in ((), (b"first", b"second")):
                with self.subTest(provider=name, frames=len(frames)):
                    for vote in ("yes", "no"):
                        expected = dict(vote=vote, reason="Observed result")
                        if frames:
                            expected["visual"] = "00:02 second outcome"
                        self.assertEqual(self.replay(name, json.dumps(expected), frames), expected)
                    for bad in ("[]", "broken", '{"vote":"yes"}', '{"status":"failed","vote":"yes","reason":"x"}'):
                        with self.assertRaises(ValueError):
                            self.replay(name, bad, frames)
                    with self.assertRaises(RuntimeError):
                        self.replay(name, json.dumps(expected), frames, code=1)
                    with self.assertRaises(video.MissingEvidence):
                        self.replay(name, '{"status":"unreadable"}', frames)
                    if frames:
                        with self.assertRaises(video.MissingEvidence):
                            self.replay(name, json.dumps(dict(expected, visual="00:03 other")), frames)

    def test_stream_needs_valid_events_and_evidence_of_each_read(self):
        success = '{"event":"result","result":{"status":"SUCCESS","response":"{}"}}'
        for raw, error in (("[]", ValueError), ("null", ValueError), ('{"step_update":"bad"}', ValueError),
                           (success, video.MissingEvidence)):
            response = subprocess.CompletedProcess([], 0, stdout=raw)
            with patch.object(arena, "launch", return_value=response), self.assertRaises(error):
                arena.ask("neon", "proposal", images=[b"frame"])

    def test_full_books_reach_the_reader_and_consistency_check_without_truncation(self):
        """Use the installed books and real stdin encoding, but no source or model calls."""
        pages = [path for book in routing.books() for path in sorted(book.glob("[0-9][0-9] *.md"))]
        chapters = {path: publication.read(path).splitlines() for path in pages}
        spots = adoption.locations()
        for key, spot in spots.items():
            chapters[spot.path][spot.line] = f"[{key}] " + chapters[spot.path][spot.line]
        target = "CH-07.A:trace"
        source = "Opening observation. " + "Record. " * 13000 + "Final observation."
        item = dict(target=target, kind="verify", operation="replace", change="Read the revision first.",
                    difference="Compare ENG-M11 and PLT-01.A.", test="Compare both entries.", evidence="A record.")
        destination = routing.name(spots[target].path)
        scans, comparisons = [], []
        final = []

        def reader(args, input, **kwargs):
            self.assertEqual(args[-1], "-")
            self.assertLessEqual(len(input.encode("utf8")), arena.budget())
            if "Read-only consistency check" in input:
                comparisons.append(input)
                ref = input.split("Handbooks:\n[", 1)[1].split("]", 1)[0]
                reply = dict(status="distinct", reference=ref, reason="An additional check.")
            else:
                self.assertIn(source, input)
                if "Find relevant chapters" in input:
                    scans.append(input)
                    reply = {"chapters": [destination] if f"Document key {destination}\n" in input else []}
                else:
                    final.append(input)
                    reply = item
            return subprocess.CompletedProcess(args, 0, stdout=json.dumps(reply))

        with patch.object(sources, "read", return_value=(source, [])), patch.object(arena, "launch", reader):
            proposal = inbox.frame("https://example.org/large")
            consistency.check(proposal)
        self.assertEqual(len(final), 1)
        self.assertIn("\n".join(chapters[spots[target].path]), final[0])
        self.assertIn("[ENG-M11] **Proof.**", proposal["cited_mechanisms"]["ENG-M11"])
        self.assertEqual(proposal["cited_procedures"]["PLT-01.A"], publication.procedures("agent-platforms")["PLT-01.A"])
        for path in pages:
            # Includes teaching, figure references, captions, tables, tools and closing procedures.
            chapter = "\n".join(chapters[path])
            self.assertEqual(sum(chapter in scan for scan in (scans or final)), 1, path)
            numbered = "\n".join(f"[{consistency.line_key(path, n)}] {line}"
                                 for n, line in enumerate(publication.read(path).splitlines(), 1) if line.strip())
            self.assertEqual(sum(numbered in batch for batch in comparisons), 1, path)

        def voter(args, input, **kwargs):
            reply = json.dumps(dict(vote="yes", reason="Example only."))
            if "--print=" in args:
                input = json.loads(input)["message"]["content"][0]["text"]
                reply = json.dumps(dict(event="result", result=dict(status="SUCCESS", response=reply)))
            self.assertIn(source, input)
            self.assertIn(json.dumps(proposal["chapter"], ensure_ascii=False), input)
            self.assertIn("[ENG-M11] **Proof.**", input)
            self.assertIn("PLT-01.A", input)
            return subprocess.CompletedProcess(args, 0, stdout=reply)

        with patch.object(arena, "launch", voter):
            votes = arena.compare(proposal)["votes"]
        self.assertEqual([votes[name]["vote"] for name in arena.VOTERS], ["yes"] * 3)

    def test_oversized_input_fails_before_review(self):
        with patch.object(arena, "launch") as cli:
            with self.assertRaises(video.MissingEvidence):
                arena.ask("astra", "x" * (arena.budget() + 1))
            with self.assertRaises(video.MissingEvidence):
                list(arena.batches({"Oversized": "x" * 11}, 10))
            cli.assert_not_called()

    def test_verification_blocks_indirect_model_calls(self):
        for flag in ("CI", "HANDBOOK_OFFLINE"):
            with self.subTest(flag=flag), patch.dict(os.environ, {flag: "1"}, clear=True), \
                    patch.object(subprocess, "run") as cli:
                self.assertEqual(arena.compare({"target": "example"})["status"], "incomplete")
                with self.assertRaises(video.MissingEvidence):
                    video.watch("https://example.org/clip.mp4")
                cli.assert_not_called()
