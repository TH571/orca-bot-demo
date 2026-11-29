"""Tests for the ``python -m textstat`` command-line entry point."""

from __future__ import annotations

import io
import pathlib
import sys

import pytest

from textstat.__main__ import main


def test_reads_words_from_file(tmp_path: pathlib.Path, capsys: pytest.CaptureFixture[str]) -> None:
    path = tmp_path / "words.txt"
    path.write_text("a a b b c c d d e e\n", encoding="utf-8")

    assert main([str(path)]) == 0

    # Default --limit is 3, and top_words returns exactly `limit` items.
    assert capsys.readouterr().out == "a\t2\nb\t2\nc\t2\n"


def test_reads_stdin_when_file_is_dash(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "stdin", io.StringIO("a b a\n"))

    assert main(["-"]) == 0
    assert capsys.readouterr().out == "a\t2\nb\t1\n"


def test_explicit_limit(capsys: pytest.CaptureFixture[str], tmp_path: pathlib.Path) -> None:
    path = tmp_path / "words.txt"
    path.write_text("a a b b c c d\n", encoding="utf-8")

    assert main([str(path), "--limit", "4"]) == 0
    assert capsys.readouterr().out == "a\t2\nb\t2\nc\t2\nd\t1\n"


def test_missing_argument_exits_two(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main([])

    assert excinfo.value.code == 2
    assert capsys.readouterr().err.startswith("usage:")
