# Day 7: Stack

Implement a stack (last-in, first-out) backed by a Python list.

## Approach

`push` appends to the end of the list, `pop` removes from the
end, and `peek` reads the last element without removing it.
All operations are O(1); popping or peeking an empty stack
raises `IndexError`.

## Run

```bash
python3 day-07/stack.py
```

The script runs `assert` self-tests covering push, peek, pop
and size.
