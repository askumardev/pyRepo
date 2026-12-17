# frozenset: immutable set

mutable = {1, 2, 3}
frozen = frozenset([1, 2, 3])

print("Frozen set:", frozen)
print("Type:", type(frozen))
print("Union:", frozen | frozenset([4, 5]))
print("Intersection:", frozen & frozenset([2, 3, 4]))

# frozen.add(4)  # AttributeError
# frozen.remove(1)  # AttributeError

# Frozensets can be dictionary keys or set elements.
lookup = {frozenset(["read", "write"]): "editor"}
print("Dictionary key:", lookup[frozenset(["write", "read"])])

# python3 Basics/data_structures/set/16_frozenset.py
