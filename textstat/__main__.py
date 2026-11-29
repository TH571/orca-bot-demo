"""Command-line entry point: ``python -m textstat FILE [--limit N]``."""

from __future__ import annotations

import argparse
import sys

from .wordcount import top_words


def _read_text(path: str) -> str:
    """Return the contents of ``path``, or stdin when ``path`` is ``-``."""
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m textstat",
        description="Print the most frequent words in a text file or on stdin.",
    )
    parser.add_argument("file", metavar="FILE", help="text file to read, or - for stdin")
    parser.add_argument(
        "--limit",
        type=int,
        default=3,
        metavar="N",
        help="number of words to print (default: 3)",
    )
    args = parser.parse_args(argv)
    for word, count in top_words(_read_text(args.file), args.limit):
        print(f"{word}\t{count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
