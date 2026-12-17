# Dictionary properties

student = {"id": 101, "name": "Asha", "age": 22}

print("Ordered:", student)
print("Length:", len(student))
print("Duplicate keys keep the last value:", {"a": 1, "a": 2})
print("Keys must be hashable:", {(1, 2): "point"})

# Lists cannot be dictionary keys.
# invalid = {[1, 2]: "value"}  # TypeError

# Values can be mutable or immutable.
nested_values = {"scores": [85, 90], "active": True}
print("Mixed values:", nested_values)

# python3 Basics/data_structures/dict/02_dictionary_properties.py
