# Tuple immutability

numbers = (10, 20, 30)
print("Tuple:", numbers)

# numbers[0] = 100  # TypeError: tuple does not support item assignment
# del numbers[1]  # TypeError: tuple does not support item deletion

# The tuple binding cannot change, but it can contain mutable objects.
record = ("Asha", [85, 90, 88])
record[1].append(92)
print("Mutated nested list:", record)

new_tuple = numbers + (40,)
print("Creating a new tuple:", new_tuple)

# python3 Basics/data_structures/tuple/02_tuple_immutability.py
