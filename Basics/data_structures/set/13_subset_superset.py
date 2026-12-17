# Subset and superset relationships

small = {1, 2}
large = {1, 2, 3, 4}

print("small <= large:", small <= large)
print("small.issubset(large):", small.issubset(large))
print("small < large:", small < large)
print("small is strict subset:", small < large)

print("large >= small:", large >= small)
print("large.issuperset(small):", large.issuperset(small))
print("large > small:", large > small)

print("Equal sets:", {1, 2}.issubset({1, 2}))
print("Equal strict subset:", {1, 2} < {1, 2})

# python3 Basics/data_structures/set/13_subset_superset.py
