"""Day 3: Prime check.

Test whether a number is prime by trial division up to its
square root.
"""

import math


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, math.isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    assert is_prime(2)
    assert is_prime(3)
    assert is_prime(97)
    assert not is_prime(1)
    assert not is_prime(0)
    assert not is_prime(-7)
    assert not is_prime(91)
    print("Day 3 prime check: all tests passed")
