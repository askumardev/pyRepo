# Fibonacci search


def fibonacci_search(values, target):
    length = len(values)
    fibonacci_two = 0
    fibonacci_one = 1
    fibonacci = fibonacci_two + fibonacci_one

    while fibonacci < length:
        fibonacci_two = fibonacci_one
        fibonacci_one = fibonacci
        fibonacci = fibonacci_two + fibonacci_one

    offset = -1
    while fibonacci > 1:
        index = min(offset + fibonacci_two, length - 1)
        if values[index] < target:
            fibonacci = fibonacci_one
            fibonacci_one = fibonacci_two
            fibonacci_two = fibonacci - fibonacci_one
            offset = index
        elif values[index] > target:
            fibonacci = fibonacci_two
            fibonacci_one = fibonacci_one - fibonacci_two
            fibonacci_two = fibonacci - fibonacci_one
        else:
            return index

    if fibonacci_one and offset + 1 < length and values[offset + 1] == target:
        return offset + 1
    return -1


values = [1, 3, 5, 7, 9, 11, 13]
print("Index:", fibonacci_search(values, 13))

# python3 Basics/data_structures/algorithms/search/07_fibonacci_search.py
