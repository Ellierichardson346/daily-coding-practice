"""Day 2: Palindrome check.

A palindrome reads the same forwards and backwards, ignoring case
and non-alphanumeric characters.
"""


def is_palindrome(text):
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("ab")
    print("Day 2 palindrome check: all tests passed")
