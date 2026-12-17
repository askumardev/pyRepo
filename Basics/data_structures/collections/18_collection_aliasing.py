# Aliasing, identity, and equality

first = [1, 2, 3]
aliased = first
copied = first.copy()

print("Aliased is first:", aliased is first)
print("Copied is first:", copied is first)
print("Equal values:", copied == first)

aliased.append(4)
print("Original after alias mutation:", first)
print("Independent copy:", copied)

# python3 Basics/data_structures/collections/18_collection_aliasing.py
