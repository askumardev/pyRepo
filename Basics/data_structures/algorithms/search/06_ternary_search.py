# Ternary search for a sorted array


def ternary_search(values, target):
    low = 0
    high = len(values) - 1

    while low <= high:
        third = (high - low) // 3
        middle_one = low + third
        middle_two = high - third

        if values[middle_one] == target:
            return middle_one
        if values[middle_two] == target:
            return middle_two

        if target < values[middle_one]:
            high = middle_one - 1
        elif target > values[middle_two]:
            low = middle_two + 1
        else:
            low = middle_one + 1
            high = middle_two - 1
    return -1


values = [1, 3, 5, 7, 9, 11, 13]
print("Index:", ternary_search(values, 9))

# python3 Basics/data_structures/algorithms/search/06_ternary_search.py
