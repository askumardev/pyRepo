# Set properties: unordered, duplicate-free, and hash-based

numbers = {5, 1, 9, 3}

print("Set:", numbers)
print("Length:", len(numbers))
print("Duplicates are removed:", {1, 1, 2, 2, 3})

# Sets are not indexed or sliced.
# print(numbers[0])  # TypeError

# Items must be hashable.
valid = {1, 2.5, "Python", True, (4, 5)}
print("Hashable items:", valid)

# invalid = {[1, 2], [3, 4]}  # TypeError: unhashable list

# python3 Basics/data_structures/set/02_set_properties.py
