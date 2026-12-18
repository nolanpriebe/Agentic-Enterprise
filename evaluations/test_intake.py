from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest
from unittest.mock import Mock

from tools import arena, intake

EXAMPLE = {"target": "ENG-M11", "current": "Folder boundaries",
           "change": "Check scheduled callers too.", "evidence": "A second job disagreed.",
           "test": "Replay the eligibility boundary at exactly 100."}


class IntakeTests(unittest.TestCase):
    def test_one_parallel_vote_on_one_edit(self):
        prompts = {}
        barrier = Barrier(3)

        def run(name, brief):
            if "Independent read-only critic" in brief:
                self.assertEqual(name, "neon")
                return {"note": "Disagree"}
            self.assertNotIn(name, prompts)
            prompts[name] = brief
            barrier.wait(timeout=5)
            return {"vote": "no" if name == "fable" else "yes", "reason": "scope"}

        self.assertEqual(arena.compare(EXAMPLE, run)["status"], "proposed")
        self.assertEqual(set(prompts), {"astra", "neon", "fable"})
        self.assertEqual(len(set(prompts.values())), 1)

    def test_invalid_vote_and_missing_model_do_not_grant_permission(self):
        def run(name, brief):
            if name == "neon":
                raise TimeoutError()
            return {"vote": "yes" if name == "astra" else "yes if narrowed", "reason": "scope"}
        self.assertEqual(arena.compare(EXAMPLE, run)["status"], "incomplete")
        self.assertEqual(arena.compare(EXAMPLE, lambda *_: {"vote": "no", "reason": "weak"})["status"],
                         "dropped")

    def test_replay_and_concurrent_aliases_only_vote_once(self):
        prepare = Mock(return_value=EXAMPLE)
        vote = Mock(return_value={"status": "proposed"})
        with TemporaryDirectory() as folder:
            state = Path(folder)
            urls = ["https://youtu.be/12345678901", "https://youtube.com/watch?v=12345678901"]
            with ThreadPoolExecutor(2) as workers:
                outcomes = list(workers.map(lambda url: intake.process(url, state, prepare, vote), urls))
            self.assertCountEqual(outcomes, ["proposed", "duplicate"])
            self.assertEqual(intake.process(urls[0], state, prepare, vote), "duplicate")
            self.assertEqual(json.loads(next(state.glob("*.json")).read_text())["proposal"], EXAMPLE)
        prepare.assert_called_once()
        vote.assert_called_once_with(EXAMPLE)

    def test_inbox_ignores_known_links_and_unreadable_input(self):
        with TemporaryDirectory() as folder:
            state = Path(folder)
            (state / "item.url").write_text("[InternetShortcut]\nURL=https://youtu.be/O_zcc6Xl12g")
            (state / "links.txt").write_text("noise\nhttps://example.org/two\n")
            prepare = Mock(return_value={"status": "unreadable"})
            vote = Mock()
            self.assertCountEqual([intake.process(url, state, prepare, vote)
                                   for url in intake.links(state)], ["duplicate", "unreadable"])
            prepare.assert_called_once()
            vote.assert_not_called()

    def test_private_inputs(self):
        for url in ("https://127.0.0.1/a", "https://someone:secret@example.com/",
                    "https://test.internal/a", "http://localhost", "https://example.org/?token=a"):
            with self.assertRaises(ValueError):
                intake.identity(url)
