import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from blocks import split_blocks


class SplitBlocksTest(unittest.TestCase):
    def test_plain_prose_is_one_block(self):
        self.assertEqual(split_blocks("hello there\n"), [("prose", "hello there\n")])

    def test_fence_is_kept_whole(self):
        text = "intro\n\n```\ncode line\n```\n\noutro\n"
        kinds = [kind for kind, _ in split_blocks(text)]
        self.assertEqual(kinds, ["prose", "code", "prose"])

    def test_unclosed_fence_stays_code(self):
        blocks = split_blocks("```\nstill code\n")
        self.assertEqual(blocks[-1][0], "code")

    def test_empty_text(self):
        self.assertEqual(split_blocks(""), [])


if __name__ == "__main__":
    unittest.main()
