"""Day 4: Binary search.

Find a target in a sorted list by repeatedly halving the search
range, returning its index or -1 when absent.
"""


def binary_search(sorted_numbers, target):
    left = 0
    right = len(sorted_numbers) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    numbers = [1, 3, 4, 6, 8, 10, 13]
    assert binary_search(numbers, 6) == 3
    assert binary_search(numbers, 1) == 0
    assert binary_search(numbers, 13) == 6
    assert binary_search(numbers, 5) == -1
    assert binary_search([], 1) == -1
    print("Day 4 binary search: all tests passed")
