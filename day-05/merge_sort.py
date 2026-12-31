"""Day 5: Merge sort.

Sort a list by recursively sorting each half and merging the two
sorted halves. Runs in O(n log n) and is stable.
"""


def merge_sort(numbers):
    if len(numbers) <= 1:
        return list(numbers)
    mid = len(numbers) // 2
    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert merge_sort([]) == []
    assert merge_sort([3]) == [3]
    assert merge_sort([4, 4, -1, 0]) == [-1, 0, 4, 4]
    assert merge_sort([9, 8, 7]) == [7, 8, 9]
    print("Day 5 merge sort: all tests passed")
