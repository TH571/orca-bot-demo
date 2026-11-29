# textstat usage

`textstat.wordcount` exposes three functions. All are pure: they take a `str`
and return a new value, and none of them mutate their input.

```python
from textstat.wordcount import counts, top_words, words
```

Run the examples from the repository root so that `textstat` is importable
(`pyproject.toml` sets `pythonpath = ["."]` for pytest; for a plain shell use
`PYTHONPATH=.` or a `pip install -e .`).

## `words(text)`

Splits `text` into word tokens and drops punctuation. A token is a run of ASCII
letters and apostrophes, so `"It's"` stays one token. Case is preserved: `"The
the"` yields two separate tokens, `"The"` and `"the"`.

```python
from textstat.wordcount import words

print(words("Hello, world! It's fine."))
```

Output:

```text
['Hello', 'world', "It's", 'fine']
```

## `counts(text)`

Counts how often each token from `words(text)` appears and returns a
`dict[str, int]` keyed by the token as it appeared in the text. There is no
case folding, so `"The"` and `"the"` are counted separately.

```python
from textstat.wordcount import counts

print(counts("a b a"))
```

Output:

```text
{'a': 2, 'b': 1}
```

## `top_words(text, limit=3)`

Returns the `limit` most frequent tokens as `(word, count)` pairs, sorted by
descending count. The default `limit` is `3`.

```python
from textstat.wordcount import top_words

print(top_words("b a c a b c"))
```

Output:

```text
[('a', 2), ('b', 2), ('c', 2)]
```

### Ties are broken alphabetically

Words with equal counts are ordered by ascending word order, which makes the
result deterministic regardless of the order the words first appear in the text:

```python
from textstat.wordcount import top_words

print(top_words("c b a"))
```

Output:

```text
[('a', 1), ('b', 1), ('c', 1)]
```

All three words occur once, so the ranking is purely alphabetical even though
the text lists them in reverse.

### `limit <= 0` returns `[]`

A non-positive `limit` yields an empty list, never a slice of the ranking:

```python
from textstat.wordcount import top_words

print(top_words("a a b", limit=0))
print(top_words("a a b", limit=-1))
```

Output:

```text
[]
[]
```

Do not rely on negative-limit slicing behaviour: `limit=-1` returns `[]` rather
than "everything but the last item".
