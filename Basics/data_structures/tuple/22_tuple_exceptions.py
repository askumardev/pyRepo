# Tuple unpacking and common exceptions

try:
    a, b = (1, 2, 3)
except ValueError as error:
    print("Too many values:", error)

try:
    print((1, 2, 3)[5])
except IndexError as error:
    print("Index error:", error)

try:
    (1, 2, 3)[0] = 10
except TypeError as error:
    print("Immutability error:", error)

# python3 Basics/data_structures/tuple/22_tuple_exceptions.py
