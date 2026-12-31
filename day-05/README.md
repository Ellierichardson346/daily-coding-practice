# Day 5: Merge Sort

Sort a list with merge sort.

## Approach

Split the list in half, sort each half recursively, then merge
the two sorted halves in linear time. Overall O(n log n), stable.

## Run

```bash
python3 day-05/merge_sort.py
```

The script runs `assert` self-tests covering unsorted, empty,
single-element and duplicate inputs.
