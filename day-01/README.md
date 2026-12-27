# Day 1: FizzBuzz

Print numbers from 1 to n, replacing multiples of 3 with "Fizz",
multiples of 5 with "Buzz", and multiples of both with "FizzBuzz".

## Approach

Check divisibility by 15 first, then by 3, then by 5, so combined
multiples are labelled correctly.

## Run

```bash
python3 day-01/fizzbuzz.py
```

The script runs `assert` self-tests and prints FizzBuzz up to 15.
