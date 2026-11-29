"""Minimal word-frequency helpers.

Fixture project for an Orca bot demonstration: small enough to reason about,
with one deliberate defect tracked as issue #1.
"""

from __future__ import annotations

import re

_WORD = re.compile(r"[A-Za-z']+")


def words(text: str) -> list[str]:
    """Split ``text`` into word tokens, dropping punctuation.

    Case is preserved: ``"The the"`` yields two separate tokens.
    """
    return _WORD.findall(text)


def counts(text: str) -> dict[str, int]:
    """Count how often each word appears in ``text``."""
    out: dict[str, int] = {}
    for word in words(text):
        out[word] = out.get(word, 0) + 1
    return out


def top_words(text: str, limit: int = 3) -> list[tuple[str, int]]:
    """Return the ``limit`` most frequent words, ties broken alphabetically.

    A non-positive ``limit`` returns an empty list rather than a Python
    negative slice, which would silently drop items from the tail.
    """
    if limit <= 0:
        return []
    ranked = sorted(counts(text).items(), key=lambda item: (-item[1], item[0]))
    return ranked[:limit]
