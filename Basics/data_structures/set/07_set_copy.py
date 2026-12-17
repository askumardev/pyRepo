# Copying sets and aliasing

original = {1, 2, 3}
aliased = original
copied = original.copy()

aliased.add(4)
print("Original after alias changed:", original)
print("Copied set:", copied)

copied.clear()
print("Original unaffected:", original)
print("Copied set cleared:", copied)

# set.copy() is a shallow copy. Set elements are immutable at the set level.

# python3 Basics/data_structures/set/07_set_copy.py
