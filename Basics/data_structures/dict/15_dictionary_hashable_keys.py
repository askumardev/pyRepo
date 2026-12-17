# Hashable dictionary keys

valid_keys = {
    101: "integer",
    "name": "string",
    (12.9716, 77.5946): "location",
}
print("Valid keys:", valid_keys)

# Tuple keys must contain only hashable values.
print("Location value:", valid_keys[(12.9716, 77.5946)])

# frozenset can also be used as a key.
permissions = {frozenset(["read", "write"]): "editor"}
print("Permission value:", permissions[frozenset(["write", "read"])])

# python3 Basics/data_structures/dict/15_dictionary_hashable_keys.py
