"""Day 6: Dictionary stats.

Count word frequencies in a text using a dictionary, and find
the most common word.
"""


def word_count(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(text):
    counts = word_count(text)
    if not counts:
        return None
    return max(counts, key=counts.get)


if __name__ == "__main__":
    assert word_count("the cat and the dog") == {"the": 2, "cat": 1, "and": 1, "dog": 1}
    assert word_count("") == {}
    assert word_count("Hello, hello! HELLO.") == {"hello": 3}
    assert most_common("a b b c c c") == "c"
    assert most_common("") is None
    print("Day 6 dictionary stats: all tests passed")
