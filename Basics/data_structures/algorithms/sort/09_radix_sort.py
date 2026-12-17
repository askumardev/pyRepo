# Radix sort for non-negative integers


def counting_pass(values, place):
    counts = [0] * 10
    for value in values:
        counts[(value // place) % 10] += 1

    for index in range(1, 10):
        counts[index] += counts[index - 1]

    result = [0] * len(values)
    for value in reversed(values):
        digit = (value // place) % 10
        counts[digit] -= 1
        result[counts[digit]] = value
    return result


def radix_sort(values):
    if not values:
        return values

    place = 1
    maximum = max(values)
    while maximum // place > 0:
        values = counting_pass(values, place)
        place *= 10
    return values


print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))

# python3 Basics/data_structures/algorithms/sort/09_radix_sort.py
