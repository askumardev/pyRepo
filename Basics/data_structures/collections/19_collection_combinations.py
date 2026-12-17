# Product and combination collection utilities

from itertools import combinations, permutations, product

letters = ["A", "B", "C"]

print("Combinations:", list(combinations(letters, 2)))
print("Permutations:", list(permutations(letters, 2)))
print("Product:", list(product([1, 2], ["x", "y"])))

# python3 Basics/data_structures/collections/19_collection_combinations.py
