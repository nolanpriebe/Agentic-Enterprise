"""Replay each wire format through the real reader and vote counter."""
import base64
import json
import os
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from tools.inbox import arena, video


class AdapterTests(unittest.TestCase):
    def replay(self, name, raw, frames=(), code=0):
        def cli(args, cwd, input, **kwargs):
            if not frames:
                self.assertIn("proposal", args if name == "neon" else input)
                output = raw
            elif name == "fable":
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

    def test_all_reviewers_share_text_and_frame_contracts(self):
        self.assertEqual(set(arena.VOTERS), {"astra", "fable", "neon"})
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

    def test_verification_blocks_indirect_model_calls(self):
        for flag in ("CI", "HANDBOOK_OFFLINE"):
            with self.subTest(flag=flag), patch.dict(os.environ, {flag: "1"}, clear=True), \
                    patch.object(subprocess, "run") as cli:
                self.assertEqual(arena.compare({"target": "example"})["status"], "incomplete")
                with self.assertRaises(video.MissingEvidence):
                    video.watch("https://example.org/clip.mp4")
                cli.assert_not_called()
