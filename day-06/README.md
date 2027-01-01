# Day 6: Dictionary Stats

Count word frequencies in a text and find the most common word.

## Approach

Normalise each word (lower-case, strip punctuation) and tally it
in a dictionary with `counts.get(word, 0) + 1`. Runs in O(n).

## Run

```bash
python3 day-06/word_count.py
```

The script runs `assert` self-tests covering counting, case and
punctuation handling, and the most-common lookup.
