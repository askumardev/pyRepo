# Counting sort for non-negative integers


def counting_sort(values):
    if not values:
        return values

    maximum = max(values)
    counts = [0] * (maximum + 1)
    for value in values:
        counts[value] += 1

    result = []
    for value, count in enumerate(counts):
        result.extend([value] * count)
    return result


print(counting_sort([4, 2, 2, 8, 3, 3, 1]))

# python3 Basics/data_structures/algorithms/sort/08_counting_sort.py
