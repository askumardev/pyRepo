# Jump search

import math


def jump_search(values, target):
    length = len(values)
    jump = int(math.sqrt(length))
    previous = 0

    while previous < length and values[min(jump, length) - 1] < target:
        previous = jump
        jump += int(math.sqrt(length))
        if previous >= length:
            return -1

    while previous < min(jump, length):
        if values[previous] == target:
            return previous
        previous += 1
    return -1


values = [1, 3, 5, 7, 9, 11, 13]
print("Index:", jump_search(values, 7))

# python3 Basics/data_structures/algorithms/search/03_jump_search.py
