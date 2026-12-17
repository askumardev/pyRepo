# Set elements must be hashable

valid_elements = {
    10,
    3.14,
    "Python",
    (1, 2, 3),
    None,
}
print("Valid elements:", valid_elements)

# Lists, dictionaries, and mutable sets are unhashable.
# invalid_set = {[1, 2, 3]}  # TypeError

# Tuples are hashable only when their contents are hashable.
print("Hashable tuple:", {(1, 2, 3)})
# print({([1, 2], [3, 4])})  # TypeError

# python3 Basics/data_structures/set/03_set_elements.py
