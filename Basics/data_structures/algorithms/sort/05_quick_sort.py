# Quick sort

def quick_sort(values):
    if len(values) <= 1:
        return values

    pivot = values[len(values) // 2]
    lower = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    higher = [value for value in values if value > pivot]
    return quick_sort(lower) + equal + quick_sort(higher)


print(quick_sort([38, 27, 43, 3, 9, 82, 10]))

# python3 Basics/data_structures/algorithms/sort/05_quick_sort.py
