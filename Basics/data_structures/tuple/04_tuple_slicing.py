# Tuple slicing

numbers = (0, 1, 2, 3, 4, 5, 6, 7)

print("First four:", numbers[:4])
print("From index 3:", numbers[3:])
print("Middle:", numbers[2:6])
print("Every second item:", numbers[::2])
print("Negative slicing:", numbers[-4:-1])
print("Reverse:", numbers[::-1])

# Slicing returns a new tuple.
print("Sliced type:", type(numbers[:3]))

# python3 Basics/data_structures/tuple/04_tuple_slicing.py
