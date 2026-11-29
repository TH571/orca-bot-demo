# textstat

Tiny word-frequency helpers. Fixture project for an Orca bot demonstration.

```bash
python -m pytest -q
```

## Known issue

`top_words` returns one item more than the limit asked for (tracked as issue #1).
The fix is a one-line change; `tests/test_wordcount.py` pins current behaviour,
so a fix has to update that test too.
