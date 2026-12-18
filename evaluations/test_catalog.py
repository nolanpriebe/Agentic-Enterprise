import unittest

from tools import handbook as h


class CatalogTests(unittest.TestCase):
    def test_rename_requires_one_current_index_row(self):
        text = h.read(next(h.BOOK.glob("11 *.md")))
        row = next(line for line in text.splitlines() if line.startswith("| [M23](#eng-m23) |"))
        title = row.split("|")[2].strip()
        renamed = "Test through public interfaces"
        body = text.replace(f"### M23. {title}", f"### M23. {renamed}", 1)
        current = row.replace(title, renamed, 1)

        self.assertEqual(h.catalog(body.replace(row, current))["ENG-M23"]["title"], renamed)
        with self.assertRaises(ValueError):
            h.catalog(body)
        with self.assertRaises(ValueError):
            h.catalog(body.replace(row, current + "\n" + row))
