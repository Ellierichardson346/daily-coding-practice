# Day 3: Prime Check

Test whether a number is prime.

## Approach

Handle numbers below 2 and even numbers first, then trial-divide
by odd divisors up to the square root. Runs in O(sqrt(n)).

## Run

```bash
python3 day-03/prime_check.py
```

The script runs `assert` self-tests covering small primes,
composites and edge cases.
