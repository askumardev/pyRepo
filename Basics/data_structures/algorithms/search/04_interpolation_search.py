# Interpolation search


def interpolation_search(values, target):
    low = 0
    high = len(values) - 1

    while low <= high and values[low] <= target <= values[high]:
        if low == high:
            return low if values[low] == target else -1

        position = low + int(((target - values[low]) * (high - low)) /
                             (values[high] - values[low]))

        if values[position] == target:
            return position
        if values[position] < target:
            low = position + 1
        else:
            high = position - 1

    return -1


values = [10, 20, 30, 40, 50, 60, 70]
print("Index:", interpolation_search(values, 50))

# python3 Basics/data_structures/algorithms/search/04_interpolation_search.py
