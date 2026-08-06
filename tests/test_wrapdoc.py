import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from wrapdoc import main, wrap_document, wrap_paragraph


class WrapParagraphTest(unittest.TestCase):
    def test_wraps_at_width(self):
        out = wrap_paragraph("one two three four five six", 12)
        for line in out.splitlines():
            self.assertLessEqual(len(line), 12)

    def test_long_word_is_not_split(self):
        out = wrap_paragraph("abcdefghijklmnop qrs", 8)
        self.assertIn("abcdefghijklmnop", out)

    def test_empty_paragraph(self):
        self.assertEqual(wrap_paragraph("   \n", 20), "")


class WrapDocumentTest(unittest.TestCase):
    def test_code_block_untouched(self):
        text = "a b c d e f g h i j\n\n```\nkeep this line exactly as it is\n```\n"
        out = wrap_document(text, 10)
        self.assertIn("keep this line exactly as it is", out)

    def test_paragraphs_split_on_blank_line(self):
        text = "aaaa bbbb\n\ncccc dddd\n"
        self.assertEqual(wrap_document(text, 20), text)


class MainTest(unittest.TestCase):
    def test_width_floor(self):
        self.assertEqual(main(["notes.md", "--width", "5"]), 2)

    def test_check_reports_clean_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "note.md"
            path.write_text("short line\n", encoding="utf-8")
            self.assertEqual(main([str(path), "--check"]), 0)

    def test_in_place_rewrites_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "note.md"
            path.write_text("one two three four five six seven eight\n", encoding="utf-8")
            self.assertEqual(main([str(path), "--width", "20", "--in-place"]), 0)
            self.assertGreaterEqual(len(path.read_text(encoding="utf-8").splitlines()), 2)


if __name__ == "__main__":
    unittest.main()
