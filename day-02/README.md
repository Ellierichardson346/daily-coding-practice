# Day 2: Palindrome Check

Check whether a string reads the same forwards and backwards,
ignoring case and non-alphanumeric characters.

## Approach

Keep only alphanumeric characters, lower-case them, and compare
the list with its reverse. Runs in O(n).

## Run

```bash
python3 day-02/palindrome_check.py
```

The script runs `assert` self-tests covering phrases, empty and
single-character inputs, and non-palindromes.
