"""Exercise the local inbox and replay against disposable copies, without network or models."""
import io
import json
from unittest.mock import Mock, patch
from zipfile import ZipFile

from tools import inbox, publication
from . import adoption, arena, article, recovery, replay, sources, video
from .test_intake import BookFixture, MAJORITY, YES


class ReplayTests(BookFixture):
    def setUp(self):
        super().setUp()
        self.state = publication.ROOT / ".intake"
        self.urls = replay.indexed()[:3]
        self.vote = Mock(return_value=MAJORITY)

    def run_batch(self, prepare, **kwargs):
        return replay.run(self.urls, self.state, prepare, self.vote, **kwargs)

    def second(self):
        key, spot = next((k, s) for k, s in adoption.locations().items()
                         if k.startswith("10:") and k[3:].isdigit() and k != self.target)
        return dict(self.edit, target=key, current=spot.current, change="Verify a second caller.")

    def test_plan_deduplicates_aliases_and_never_calls_reviewers(self):
        url = "https://youtu.be/O_zcc6Xl12g"
        with publication.RESEARCH.open("a", encoding="utf8") as stream:
            stream.write(f"\n| [copy]({url}) | duplicate |\n")
        self.assertEqual(replay.indexed(url), [self.urls[0]])
        self.assertEqual(replay.indexed().count(self.urls[0]), 1)
        with patch("sys.argv", ["intake.py", "--replay", "--plan"]), \
                patch.object(inbox, "STATE", self.state), patch.object(replay, "run") as run:
            inbox.main()
            run.assert_not_called()
            self.assertFalse(self.state.exists())
        with self.assertRaises(ValueError):
            replay.indexed("https://example.org/new")

    def test_resume_after_interruption_preserves_completed_votes_and_coalesces_edits(self):
        other = self.second()
        reader = Mock(side_effect=[self.edit, KeyboardInterrupt, other, self.edit])
        with self.assertRaises(KeyboardInterrupt):
            self.run_batch(reader)
        self.assertNotIn(self.edit["change"], publication.read(self.spot.path))
        self.assertEqual(self.run_batch(reader), {"applied": 3})
        text = publication.read(self.spot.path)
        for edit in [self.edit, other]:
            self.assertEqual(text.count(edit["change"]), 1)
        self.assertEqual(self.run_batch(reader), {"applied": 3})
        self.assertEqual(reader.call_count, 4)
        self.assertEqual(self.vote.call_count, 3)

    def test_same_target_disagreement_does_not_block_unrelated_change(self):
        other = self.second()
        results = self.run_batch(Mock(side_effect=[
            self.edit, dict(self.edit, change="Check a different input."), other]))
        self.assertEqual(results, {"conflict": 2, "applied": 1})
        text = publication.read(self.spot.path)
        self.assertIn(other["change"], text)
        self.assertNotIn(self.edit["change"], text)
        self.assertNotIn("Check a different input.", text)

    def test_edited_handbook_discards_stale_votes(self):
        def changed(_):
            self.spot.path.write_bytes(b"User change.\n\n" + self.spot.path.read_bytes())
            return {"status": "covered"}
        with self.assertRaisesRegex(ValueError, "changed during replay"):
            self.run_batch(lambda url: self.edit if url == self.urls[0] else changed(url))
        self.assertNotIn(self.edit["change"], publication.read(self.spot.path))
        reader = Mock(return_value={"status": "covered"})
        self.assertEqual(self.run_batch(reader), {"covered": 3})
        self.assertEqual(reader.call_count, 3)

    def test_resume_retries_only_missing_inputs_and_model_change_starts_over(self):
        reader = Mock(side_effect=[self.edit, video.MissingEvidence("Missing frames"),
                                   {"status": "covered"}, {"status": "research"}])
        self.assertEqual(self.run_batch(reader), {"applied": 1, "covered": 1, "incomplete": 1})
        self.assertEqual(self.run_batch(reader), {"applied": 1, "covered": 1, "research": 1})
        self.assertEqual(reader.call_count, 4)
        self.vote.assert_called_once()
        with patch.dict(arena.MODELS, astra="new-model"):
            self.assertEqual(self.run_batch(lambda _: {"status": "covered"}), {"covered": 3})

    def test_broken_checkout_spends_no_votes_and_does_not_claim_the_source(self):
        reader = Mock()
        with patch.object(publication, "check", side_effect=ValueError("broken link")):
            with self.assertRaisesRegex(RuntimeError, "broken link"):
                inbox.process("https://example.org/new", self.state, reader, self.vote)
            with self.assertRaisesRegex(ValueError, "broken link"):
                self.run_batch(reader)
        reader.assert_not_called()
        self.vote.assert_not_called()
        self.assertEqual(list(self.state.glob("*.json")), [])

    def test_failed_validation_restores_book_and_resumes_without_revote(self):
        reader = Mock(return_value=self.edit)
        original = self.spot.path.read_bytes()
        with patch.object(publication, "check", side_effect=[None, ValueError("broken")]):
            with self.assertRaisesRegex(ValueError, "broken"):
                self.run_batch(reader)
        self.assertEqual(self.spot.path.read_bytes(), original)
        self.assertEqual(self.vote.call_count, 3)
        self.assertFalse((self.state / "pending").exists())
        self.assertEqual(self.run_batch(reader), {"applied": 3})
        self.assertEqual(self.vote.call_count, 3)

    def test_crash_between_chapter_write_and_acknowledgment_keeps_decisions(self):
        reader = Mock(return_value=self.edit)
        def crash(path, result):
            if result.get("status") == "applied":
                raise KeyboardInterrupt
            inbox.save(path, result)
        with patch.object(replay, "save", crash), self.assertRaises(KeyboardInterrupt):
            self.run_batch(reader)
        self.assertTrue((self.state / "pending").exists())
        self.assertEqual(self.run_batch(reader), {"applied": 3})
        self.assertFalse((self.state / "pending").exists())
        self.assertEqual(publication.read(self.spot.path).count(self.edit["change"]), 1)
        self.assertEqual(self.vote.call_count, 3)

    def test_markdown_drop_retry_and_active_link_lock(self):
        url = "https://example.org/page"
        self.state.mkdir()
        (self.state / "list.md").write_text(f"- [article]({url})\n* <{url}>\nnotes {url}\n")
        self.assertEqual(list(inbox.links(self.state)), [url, url])
        reader = Mock(side_effect=[video.MissingEvidence("No article"), self.edit])
        def process(retry=False):
            return inbox.process(url, self.state, reader, self.vote, retry=retry)
        self.assertEqual(process(), "incomplete")
        self.assertEqual(process(), "unfinished")
        with recovery.exclusive(self.state / (inbox.identity(url) + ".lock")):
            self.assertEqual(process(True), "busy")
        self.assertEqual(process(True), "applied")
        self.assertEqual(process(True), "duplicate")
        self.vote.assert_called_once()

    def test_cli_never_claims_a_busy_or_interrupted_submission_is_a_duplicate(self):
        url = "https://example.org/busy"
        self.state.mkdir()
        receipt = self.state / (inbox.identity(url) + ".json")

        def unfinished(message):
            with patch.object(inbox, "STATE", self.state), patch.object(inbox, "INBOX", self.state), \
                    patch("sys.argv", ["intake", url]), patch("builtins.print") as output, \
                    self.assertRaises(SystemExit) as exit:
                inbox.main()
            self.assertEqual(exit.exception.code, 1)
            self.assertIn(message, str(output.call_args))
            self.assertNotIn("Skipped known link", str(output.call_args))

        with recovery.exclusive(receipt.with_suffix(".lock")):
            unfinished("in progress")
        for status in ("started", "incomplete"):
            inbox.save(receipt, dict(status=status, url=url))
            unfinished("--retry")
        inbox.save(receipt, dict(status="applied", url=url))
        self.assertEqual(inbox.process(url, self.state), "duplicate")

    def test_historical_receipt_remains_readable_but_an_old_target_cannot_be_reapplied(self):
        url = "https://example.org/previous-release"
        receipt = {"url": url, "version": "0.5.1", "status": "applied", "proposal": {"target": "07:decision"}}
        self.state.mkdir()
        path = self.state / (inbox.identity(url) + ".json")
        inbox.save(path, receipt)
        original = path.read_bytes()
        reader = Mock()
        self.assertEqual(inbox.process(url, self.state, reader, self.vote), "duplicate")
        self.assertEqual(path.read_bytes(), original)
        reader.assert_not_called()
        self.vote.assert_not_called()
        self.assertEqual(replay.resumable([receipt]), {url: receipt})

        # A pending edit, unlike a finished receipt, must still address the exact reviewed field.
        key, spot = "07:scope", adoption.locations()["07:scope"]
        edit = dict(self.edit, kind="verify", operation="replace", target=key,
                    revision=spot.revision, current=spot.current)
        pending = dict(self.checked(edit), url=url, consistency=dict(
            self.checker.return_value, passage=publication.read(next(publication.BOOK.glob("01 *.md"))).splitlines()[0]))
        self.assertEqual(replay.resumable([pending]), {url: pending})
        spot.path.write_bytes(b"New evidence.\n\n" + spot.path.read_bytes())
        self.assertEqual(replay.resumable([pending]), {})

    def test_invalid_target_is_repaired_before_voting(self):
        with patch.object(sources, "read", return_value=("Article", [])) as read, \
                patch.object(arena, "ask", side_effect=[dict(self.edit, target="wrong"), self.edit]):
            proposal = inbox.frame("https://example.org/page")
        read.assert_called_once()
        self.assertEqual(proposal["target"], self.target)
        self.assertEqual(proposal["source_text"][0]["text"], "Article")

    def test_reader_and_each_voter_receive_post_photos(self):
        link = "https://pbs.twimg.com/media/image.jpg?name=orig"
        post = {"tweet": {"id": "1", "text": "", "media": {"photos": [{"url": link}]}}}
        photo = b"\xff\xd8jpeg\xff\xd9"
        with patch.object(sources, "download", side_effect=[json.dumps(post), photo]), \
                patch.object(arena, "ask", return_value=self.edit) as ask:
            proposal = inbox.frame("https://x.com/test/status/1")
        self.assertEqual(ask.call_args.kwargs["images"], [photo])
        def reviewer(name, prompt, images=None):
            if images is None:
                return {}
            self.assertEqual(images, [photo])
            return dict(YES, visual="Photo 1 shows the figure.")
        self.assertEqual(arena.compare(proposal, reviewer)["status"], "accepted")
        self.assertEqual(arena.verdict(MAJORITY["votes"], arena.frame_times(proposal)), "incomplete")
        with self.assertRaises(video.MissingEvidence):
            sources.photo("https://example.org/image.jpg")

    def test_structured_observations_need_a_matching_label_and_detail(self):
        photo = {"label": "photo 1", "observation": "Table D-1 lists two success criteria."}
        clip = {"timestamp": "00:02", "observation": "Both criteria appear."}
        result = arena.ballot(dict(YES, visual=[photo, clip]), {"photo 1", "00:02"})
        self.assertIn("photo 1 Table D-1", result["visual"])
        for bad in ("photo 1", [clip], [dict(photo, observation="")], [dict(photo, label="photo 2")], []):
            with self.assertRaises(video.MissingEvidence):
                arena.ballot(dict(YES, visual=bad), {"photo 1"})

    def test_pinned_github_subtree_excludes_siblings(self):
        data = io.BytesIO()
        with ZipFile(data, "w") as archive:
            archive.writestr("repo-abc/code/SKILL.md", "Relevant instructions")
            archive.writestr("repo-abc/code2/README.md", "Other")
        with patch.object(sources, "download", return_value=data.getvalue()) as download:
            result, images = sources.read("https://github.com/org/repo/tree/abc/code")
        download.assert_called_once_with("https://codeload.github.com/org/repo/zip/abc", 36_000_000)
        self.assertIn("Relevant instructions", result)
        self.assertNotIn("Other", result)

    def test_static_article_figures_travel_with_text_without_following_other_domains(self):
        url = "https://example.org/article"
        body = (b"<main><script>secret</script>" + b"Evidence. " * 50
                + b'<figure><img src="/diagram.jpg"></figure></main>')
        jpeg = b"\xff\xd8diagram\xff\xd9"
        with patch.object(article, "fetch", side_effect=[body, jpeg]) as fetch:
            text, images = sources.read(url)
        self.assertNotIn("secret", text)
        self.assertEqual(images, [jpeg])
        self.assertEqual(fetch.call_args.args[0], "https://example.org/diagram.jpg")
        with patch.object(article, "fetch", return_value=body.replace(b"/diagram", b"//other.org/diagram")) as fetch:
            self.assertIsNone(article.read(url))
            fetch.assert_called_once()

    def test_offline_and_private_destinations_never_connect(self):
        with patch("socket.getaddrinfo", return_value=[(0, 0, 0, "", ("127.0.0.1", 443))]), \
                patch("socket.socket") as sock, patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(video.MissingEvidence):
                article.fetch("https://example.org/", 1000)
            sock.assert_not_called()
        with patch.dict("os.environ", {"HANDBOOK_OFFLINE": "1"}), patch("socket.getaddrinfo") as resolve:
            for fetch in (article.fetch, sources.download):
                with self.assertRaises(video.MissingEvidence):
                    fetch("https://example.org/", 1000)
            resolve.assert_not_called()

    def test_timeout_retries_only_the_missing_ballot(self):
        calls = []
        def run(name, prompt):
            calls.append(name)
            if name == "astra" and calls.count(name) == 1:
                raise TimeoutError()
            return YES
        self.assertEqual(arena.compare(self.edit, run)["status"], "accepted")
        self.assertCountEqual(calls, ["astra", "astra", "fable", "neon"])
