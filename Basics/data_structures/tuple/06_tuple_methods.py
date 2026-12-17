# Tuple methods: count() and index()

numbers = (10, 20, 10, 30, 10)

print("Count of 10:", numbers.count(10))
print("Count of 40:", numbers.count(40))
print("Index of 20:", numbers.index(20))
print("Index after position:", numbers.index(10, 2))
print("Index within range:", numbers.index(10, 1, 5))

# numbers.append(40)  # AttributeError: tuples have no append method

# python3 Basics/data_structures/tuple/06_tuple_methods.py
