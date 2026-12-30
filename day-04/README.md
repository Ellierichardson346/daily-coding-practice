# Day 4: Binary Search

Find a target in a sorted list, returning its index or -1.

## Approach

Compare the target with the middle element and discard the half
that cannot contain it. Runs in O(log n).

## Run

```bash
python3 day-04/binary_search.py
```

The script runs `assert` self-tests covering hits at both ends,
a miss and an empty list.
