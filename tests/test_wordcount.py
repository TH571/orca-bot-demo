"""Tests for :mod:`textstat.wordcount`."""

from textstat.wordcount import counts, top_words, words


def test_words_drops_punctuation() -> None:
    assert words("Hello, world! It's fine.") == ["Hello", "world", "It's", "fine"]


def test_counts_counts_each_word() -> None:
    assert counts("a b a") == {"a": 2, "b": 1}


def test_top_words_returns_exactly_limit() -> None:
    # Correct contract for issue #1: exactly `limit` items, no off-by-one.
    text = "a a b b c c d e"
    assert top_words(text, limit=3) == [("a", 2), ("b", 2), ("c", 2)]


def test_top_words_default_limit_returns_three() -> None:
    text = "a a b b c c d e"
    assert top_words(text) == [("a", 2), ("b", 2), ("c", 2)]


def test_top_words_ties_broken_alphabetically() -> None:
    text = "d c d c b a"
    assert top_words(text, limit=2) == [("c", 2), ("d", 2)]


def test_top_words_limit_zero_is_empty() -> None:
    assert top_words("a a b", limit=0) == []


def test_top_words_negative_limit_is_empty() -> None:
    # Guarded explicitly: ranked[:-1] would silently drop the tail.
    assert top_words("a a b", limit=-1) == []
