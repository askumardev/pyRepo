# Set unpacking and conversion

numbers = {10, 20, 30}
first, second, third = sorted(numbers)
print("Unpacked:", first, second, third)

combined = (*{1, 2}, *{3, 4})
print("Tuple unpacking:", combined)

letters = set("Python")
print("Set unpacked into list:", [*letters])

# Unpacking set values is possible, but order is not guaranteed.

# python3 Basics/data_structures/set/20_set_unpacking.py
