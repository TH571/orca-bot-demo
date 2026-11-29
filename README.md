# textstat

Tiny word-frequency helpers. Fixture project for an Orca bot demonstration.

```bash
python -m pytest -q
```

## Notes

`top_words` returns exactly `limit` items (issue #1 fixed). A non-positive
`limit` returns an empty list.
