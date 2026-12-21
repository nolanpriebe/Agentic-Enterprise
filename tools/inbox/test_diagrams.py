from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from tools import publication
from tools.inbox import adoption, diagrams, routing
from .test_intake import example_audit


SAMPLE = {
    "kind": "branches", "title": "A missing label can still mean a charge",
    "alt": "Wait for a pending order. Retry only after rejection.",
    "why": "The fork separates two cases with no visible label but different retry rules.",
    "source_label": "Orders & returns", "source_url": "https://example.org/orders?id=81&view=all",
    "scope": "Hypothetical carrier responses",
    "rows": [["Still pending", "Wait for the carrier", "No new order"],
             ["Order rejected", "Submit again", "New order"]],
}


class DiagramTests(unittest.TestCase):
    def test_published_block_has_one_source_and_no_editable_prose(self):
        fig = diagrams.build(SAMPLE)
        self.assertTrue(fig.markdown.startswith(f"*See [{SAMPLE['title']}](figures/{fig.name})*"))
        self.assertIn(f"![{SAMPLE['alt']}](figures/{fig.name})", fig.markdown)
        self.assertIn(f"<sub>Source · [Orders & returns]({SAMPLE['source_url']}) · {SAMPLE['scope']}</sub>",
                      fig.markdown)
        self.assertNotIn(SAMPLE["why"], fig.markdown)
        self.assertTrue(fig.markdown.endswith(
            "| Condition | Action | Outcome |\n| --- | --- | --- |\n"
            "| Still pending | Wait for the carrier | No new order |\n| Order rejected | Submit again | New order |"))
        with TemporaryDirectory() as tmp, patch.object(publication, "ROOT", Path(tmp)):
            chapter = Path(tmp) / "engineering" / "01 Orders.md"
            image = chapter.parent / "figures" / fig.name
            image.parent.mkdir(parents=True)
            image.write_bytes(fig.svg)
            chapter.write_text('<a id="ch-01"></a>\n\nCheck the order first.\n\n' + fig.markdown
                               + "\n\n" + example_audit("CH-01"), encoding="utf-8")
            publication._check_links([chapter], {chapter, image})
            with patch.object(publication, "BOOK", chapter.parent), \
                    patch.object(routing, "chapters", return_value=[chapter]):
                self.assertEqual([k for k, s in adoption.locations().items() if not s.prefix], ["01:3"])

    def test_authored_figure_stays_with_its_lead_when_prose_is_added(self):
        figure = diagrams.build(SAMPLE).markdown.split("\n\n", 1)[1]
        with TemporaryDirectory() as tmp:
            chapter = Path(tmp) / "engineering" / "01 Orders.md"
            chapter.parent.mkdir()
            chapter.write_text('<a id="ch-01"></a>\n\nCheck the order first.\n\n' + figure
                               + "\n\n" + example_audit("CH-01"), encoding="utf8")
            with patch.object(publication, "BOOK", chapter.parent), \
                    patch.object(routing, "chapters", return_value=[chapter]):
                spot = adoption.locations()["01:3"]
                edit = dict(target="01:3", revision=spot.revision, current=spot.current, kind="new",
                            operation="after", change="Check receipt age.")
                self.assertEqual(adoption.preview(edit)["01:3"],
                                 spot.current + "\n\n" + figure + "\n\nCheck receipt age.")
                with self.assertRaisesRegex(ValueError, "existing figure"):
                    adoption.validate(spot, dict(edit, operation="remove", kind="retire", change=""))

    def test_sequence_keeps_order_and_wraps_without_losing_text(self):
        rows = [["Laptop", "Orders a label", "Carrier"], ["Laptop", "Passes order 81", "Worker"],
                ["Worker", "Looks up order 81", "Carrier"], ["Carrier", "Returns the label", "Worker"]]
        spec = dict(SAMPLE, kind="sequence", title="Lookup & recovery", rows=rows,
                    alt="The worker recovers the first label by looking up order 81.")
        fig = diagrams.build(spec)
        root = ElementTree.fromstring(fig.svg)
        self.assertEqual(root.findtext("{*}title"), spec["title"])
        self.assertEqual(root.findtext("{*}desc"), spec["alt"])
        self.assertNotIn(b"https:", fig.svg)
        labels = [node.text for node in root.findall(".//{*}text")]
        self.assertEqual(labels[1:4], ["Laptop", "Carrier", "Worker"])
        self.assertNotIn("Looks up order 81", labels)
        self.assertIn("3 Looks up order 81 4 Returns the label", " ".join(labels))
        self.assertIn("| From | Action | To |", fig.markdown)
        self.assertEqual(fig.markdown.splitlines()[-4:], ["| " + " | ".join(row) + " |" for row in rows])

    def test_name_addresses_svg_and_review_covers_caption_too(self):
        fig = diagrams.build(SAMPLE)
        self.assertEqual(fig, diagrams.build(dict(reversed(list(SAMPLE.items())))))
        self.assertEqual(fig.name, f"intake-{sha256(fig.svg).hexdigest()[:16]}.svg")
        self.assertEqual(diagrams.digest(fig), sha256(fig.svg + b"\0" + fig.markdown.encode()).hexdigest())
        updated = diagrams.build(dict(SAMPLE, scope="A different pilot"))
        self.assertEqual(updated.name, fig.name)
        self.assertNotEqual(diagrams.digest(updated), diagrams.digest(fig))
        self.assertNotEqual(diagrams.build(dict(SAMPLE, rows=SAMPLE["rows"][::-1])).name, fig.name)

    def test_bad_shape_and_overflow_fail_before_review(self):
        rows = SAMPLE["rows"]
        for spec in (None, {}, dict(SAMPLE, path="other.svg"), dict(SAMPLE, kind=[]), dict(SAMPLE, kind="pie"),
                     dict(SAMPLE, why=" "), dict(SAMPLE, alt="Figure 1"), dict(SAMPLE, source_label="here"),
                     dict(SAMPLE, title="a" * 61), dict(SAMPLE, scope="a" * 121)):
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                diagrams.build(spec)
        with self.assertRaisesRegex(ValueError, "distinct participants"):
            diagrams.build(dict(SAMPLE, kind="sequence", rows=[["A", "Send", "B"], ["B", "Send", "B"]]))
        for invalid in (None, rows[:1], rows * 3, ["abc", "def"], [[], rows[0]],
                        [[None, "Wait", "Stop"], rows[0]], [["W" * 22, "Wait", "Stop"], rows[0]]):
            with self.subTest(rows=invalid), self.assertRaises(ValueError):
                diagrams.build(dict(SAMPLE, rows=invalid))

    def test_only_a_bound_public_link_can_add_a_destination(self):
        for url in (None, "http://example.org", "https://user@example.org/", "https://127.0.0.1/",
                    "https://example.org/)![x](bad", "https://example.org/?token=private"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                diagrams.build(dict(SAMPLE, source_url=url))
        for text in ("</text><script>", "A | B", "Go\nnow", "**Retry**", "[a](b)", "../other.svg",
                     "https://example.org", "www.example.org", "Bad\u202elabel"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                diagrams.build(dict(SAMPLE, rows=[["Pending", text, "Wait"], SAMPLE["rows"][1]]))
