"""Wrap markdown prose to a fixed width and leave fenced code blocks alone."""

import argparse
import sys
import textwrap
from pathlib import Path

from blocks import split_blocks

MIN_WIDTH = 20
DEFAULT_WIDTH = 88


def wrap_paragraph(text, width):
    """Collapse one paragraph onto wrapped lines."""
    words = text.split()
    if not words:
        return ""
    return textwrap.fill(
        " ".join(words),
        width=width,
        break_long_words=False,
        break_on_hyphens=False,
    )


def wrap_prose(block, width):
    """Wrap every paragraph inside a prose block, keeping blank lines."""
    paragraphs = block.split("\n\n")
    out = []
    for para in paragraphs:
        if not para.strip():
            out.append(para)
            continue
        out.append(wrap_paragraph(para, width))
    result = "\n\n".join(out)
    if block.endswith("\n") and not result.endswith("\n"):
        result += "\n"
    return result


def wrap_document(text, width):
    """Return the document with prose wrapped and code blocks untouched."""
    parts = []
    for kind, body in split_blocks(text):
        if kind == "code":
            parts.append(body)
        else:
            parts.append(wrap_prose(body, width))
    return "".join(parts)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="wrapdoc",
        description="Wrap markdown paragraphs to a fixed width.",
    )
    parser.add_argument("path", nargs="?", help="file to read, or - for stdin")
    parser.add_argument(
        "--width",
        type=int,
        default=DEFAULT_WIDTH,
        help="target column width (default: %d)" % DEFAULT_WIDTH,
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="rewrite the file instead of printing to stdout",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 when the file is not wrapped yet",
    )
    return parser


def read_input(path):
    if path in (None, "-"):
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.width < MIN_WIDTH:
        print("wrapdoc: width must be at least %d" % MIN_WIDTH, file=sys.stderr)
        return 2

    text = read_input(args.path)
    wrapped = wrap_document(text, args.width)

    if args.check:
        return 0 if wrapped == text else 1

    if args.in_place:
        if args.path in (None, "-"):
            print("wrapdoc: --in-place needs a file path", file=sys.stderr)
            return 2
        Path(args.path).write_text(wrapped, encoding="utf-8")
        return 0

    sys.stdout.write(wrapped)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
