# Shell sort


def shell_sort(values):
    gap = len(values) // 2
    while gap > 0:
        for index in range(gap, len(values)):
            current = values[index]
            previous = index
            while previous >= gap and values[previous - gap] > current:
                values[previous] = values[previous - gap]
                previous -= gap
            values[previous] = current
        gap //= 2
    return values


print(shell_sort([38, 27, 43, 3, 9, 82, 10]))

# python3 Basics/data_structures/algorithms/sort/07_shell_sort.py
