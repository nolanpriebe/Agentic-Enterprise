"""Exercise collection discovery with an unannounced navigation label and a mixed index."""
import json
import os
import unittest
from unittest.mock import Mock, patch

from tools import inbox
from . import article, arena, discovery, documents, video
from .test_intake import BookFixture

ROOT = "https://example.org/"
FIRST = ROOT + "unit.txt"
SECOND = ROOT + "lecture"
VIEW = "Field notes"


def resource(url, name="Reading"):
    return {"label": name, "url": url, "context": name}


def index():
    return [{"view": "initial", "links": [resource(ROOT, "Home"), resource(ROOT + "support")]},
            {"view": VIEW, "links": [resource(FIRST), resource(FIRST + "?utm_source=copy"),
                                     resource(SECOND), resource("http://example.org/"),
                                     resource("https://example.org/?token=secret")]}]


class DiscoveryTests(unittest.TestCase):
    def test_expand_validates_every_hop_without_guessing(self):
        with patch.object(article, "fetch", return_value=ROOT) as fetch:
            self.assertEqual(discovery.expand("https://t.co/example"), ROOT)
            fetch.assert_called_once_with("https://t.co/example", 0, location=True)
        for dest in ["http://example.org/", "https://localhost/", "https://user:pass@example.org/"]:
            with patch.object(article, "fetch", return_value=dest), self.assertRaises(ValueError):
                discovery.expand("https://t.co/example")

    def test_reader_selects_only_exposed_navigation(self):
        controls = [dict(i=7, label=VIEW, href=""), dict(i=8, label="Register", href=""),
                    dict(i=9, label="Outside", href="https://outside.example.org")]
        def choose(reply):
            with patch.object(arena, "ask", return_value=reply) as ask:
                result = discovery.choose_views("Public resources", "Browse", controls, "example.org")
                self.assertNotIn("Register", ask.call_args.args[1])
                return result
        self.assertIsNone(choose({"collection": False}))
        self.assertEqual(choose(dict(collection=True, views=["7"])), [controls[0]])
        for key in [8, 9, 10]:
            with self.assertRaises(video.MissingEvidence):
                choose(dict(collection=True, views=[key]))

    def test_catalogue_collapses_aliases_and_never_accepts_generated_links(self):
        rows = discovery.catalogue(ROOT, index())
        self.assertEqual([r["url"] for r in rows], [ROOT + "support", FIRST, SECOND])
        for response in [{"status": "incomplete"}, {"reviews": [{"id": 7}]},
                         {"reviews": [{"id": True}]}, {"reviews": [{"id": 1, "alternatives": [1]}]},
                         {"reviews": [{"id": 1}, {"id": 1}]}]:
            with patch.object(arena, "ask", return_value=response), self.assertRaises(video.MissingEvidence):
                discovery.select(rows)

    def test_offline_blocks_live_browser(self):
        with patch.dict(os.environ, HANDBOOK_OFFLINE="1"):
            with self.assertRaises(video.MissingEvidence):
                discovery.render(ROOT, b"<main>Course</main>")

    def test_public_material_and_ordinary_article_stay_separate(self):
        with patch.object(article, "fetch", return_value=b"Complete transcript.") as get:
            self.assertEqual(documents.read(FIRST), ("Complete transcript.", []))
            self.assertIsNone(documents.read(SECOND))
            self.assertEqual(get.call_count, 1)
        with patch.object(article, "fetch", return_value=b"%PDF-test") as get, \
                patch.object(documents, "pages", return_value=("deck", [b"slide"])):
            url = "https://docs.google.com/presentation/d/abc/edit?usp=sharing"
            self.assertEqual(documents.read(url), ("deck", [b"slide"]))
            self.assertEqual(get.call_args.args[0], "https://docs.google.com/presentation/d/abc/export/pdf")


class CollectionFlow(BookFixture):
    def setUp(self):
        super().setUp()
        self.state = inbox.handbook.ROOT / ".intake"
        self.state.mkdir()
        self.receipt = self.state / (inbox.identity(ROOT) + ".json")

    def test_refresh_skipped_index_then_resume_only_unfinished_children(self):
        inbox.save(self.receipt, dict(url=ROOT, status="skip"))
        child = Mock(side_effect=["covered", "incomplete"])
        with patch.object(discovery, "preview", return_value=b"<main/>"), \
                patch.object(discovery, "render", return_value=index()), \
                patch.object(discovery, "select", return_value=[{"id": 1}, {"id": 2}]), \
                patch.object(inbox, "process", child):
            # Keep the original parent entry point, replacing the recursive child call only.
            self.assertEqual(enter(ROOT, self.state, discover=True), "duplicate")
            self.assertEqual(enter(ROOT, self.state, discover=True, refresh=True), "incomplete")
            self.assertCountEqual([call.args[0] for call in child.call_args_list], [FIRST, SECOND])
        saved = json.loads(self.receipt.read_bytes())
        retry = next(r["url"] for r in saved["resources"] if r["status"] == "incomplete")
        with patch.object(inbox, "process", return_value="dropped") as child:
            self.assertEqual(enter(ROOT, self.state, retry=True, discover=True), "collection")
            child.assert_called_once_with(retry, self.state, retry=False)
        self.assertEqual(json.loads(self.receipt.read_bytes())["counts"], {"covered": 1, "dropped": 1})

    def test_fallback_only_on_missing_evidence(self):
        for status, missing in [("dropped", False), ("covered", False), ("incomplete", False),
                                ("incomplete", True)]:
            with self.subTest(status=status, missing=missing):
                inbox.save(self.state / (inbox.identity(FIRST) + ".json"),
                           dict(url=FIRST, status=status, source_unavailable=missing))
                batch = {"resources": [dict(url=FIRST, alternatives=[SECOND], status="queued"),
                                       dict(url=SECOND, status="alternate")]}
                process = Mock(side_effect=[status, "covered"])
                discovery.run(batch, self.state, Mock(), process)
                self.assertEqual(process.call_count, 2 if missing else 1)
                self.assertEqual(batch["counts"], {status: 1})
                self.assertEqual(batch["alternate_counts"], {"covered": 1} if missing else {})
                failed = status == "incomplete" and not missing
                self.assertEqual(batch["status"], "incomplete" if failed else "collection")

    def test_reader_failure_is_distinct_from_a_failed_editor_or_comparison(self):
        with patch.object(inbox, "read_evidence", side_effect=video.MissingEvidence("unreadable")):
            result = inbox.review(FIRST, inbox.frame, Mock())
            self.assertTrue(result["source_unavailable"])
        failed = Mock(side_effect=video.MissingEvidence("invalid chapter key"))
        self.assertNotIn("source_unavailable", inbox.review(FIRST, failed, Mock()))

    def test_an_alternate_cannot_hide_an_unfinished_vote_on_retry(self):
        batch = {"resources": [dict(url=FIRST, status="incomplete", outcome="covered", alternatives=[SECOND]),
                               dict(url=SECOND, status="covered")]}
        inbox.save(self.state / (inbox.identity(FIRST) + ".json"),
                   dict(url=FIRST, status="incomplete", reason="No usable majority"))
        process = Mock(return_value="research")
        discovery.run(batch, self.state, Mock(), process)
        process.assert_called_once_with(FIRST, self.state, retry=True)
        self.assertEqual(batch["counts"], {"research": 1})

    def test_revision_race_rechecks_only_the_stale_source(self):
        batch = {"resources": [dict(url=FIRST, alternatives=[SECOND], status="queued"),
                               dict(url=SECOND, status="alternate")]}
        inbox.save(self.state / (inbox.identity(FIRST) + ".json"),
                   dict(url=FIRST, status="incomplete", reason="Handbook changed during review. Use --retry."))
        process = Mock(side_effect=["incomplete", "covered"])
        discovery.run(batch, self.state, Mock(), process)
        self.assertEqual([c.args[0] for c in process.call_args_list], [FIRST, FIRST])
        self.assertEqual(batch["counts"], {"covered": 1})


enter = inbox.process
