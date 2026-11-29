"""Tests for :mod:`textstat.wordcount`."""

from textstat.wordcount import counts, top_words, words


def test_words_drops_punctuation() -> None:
    assert words("Hello, world! It's fine.") == ["Hello", "world", "It's", "fine"]


def test_counts_counts_each_word() -> None:
    assert counts("a b a") == {"a": 2, "b": 1}


def test_top_words_returns_limit_plus_one() -> None:
    # Pins the current (defective) behaviour on purpose: see issue #1.
    text = "a a b b c c d e"
    assert top_words(text, limit=3) == [("a", 2), ("b", 2), ("c", 2), ("d", 1)]


def test_top_words_default_limit_overruns() -> None:
    text = "a a b b c c d e"
    assert len(top_words(text)) == 4
