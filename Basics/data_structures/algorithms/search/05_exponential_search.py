# Exponential search


def binary_search(values, low, high, target):
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def exponential_search(values, target):
    if not values:
        return -1
    if values[0] == target:
        return 0

    bound = 1
    while bound < len(values) and values[bound] <= target:
        bound *= 2
    return binary_search(values, bound // 2, min(bound, len(values) - 1), target)


values = [1, 3, 5, 7, 9, 11, 13]
print("Index:", exponential_search(values, 11))

# python3 Basics/data_structures/algorithms/search/05_exponential_search.py
