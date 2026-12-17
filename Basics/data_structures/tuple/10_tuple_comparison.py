# Tuple comparison

print("Equality:", (1, 2) == (1, 2))
print("Inequality:", (1, 2) != (2, 1))
print("Lexicographic comparison:", (1, 2) < (1, 3))
print("String tuple comparison:", ("a", "z") < ("b", "a"))

# Comparison stops at the first differing element.
print("Different lengths:", (1, 2) < (1, 2, 3))

# python3 Basics/data_structures/tuple/10_tuple_comparison.py
