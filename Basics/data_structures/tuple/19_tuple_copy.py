# Tuple copying and identity

original = (1, 2, 3)
copied = tuple(original)
aliased = original

print("Equal:", original == copied)
print("tuple() may reuse the original:", copied is original)
print("Aliased:", aliased is original)

# Tuples cannot change, so copying is usually unnecessary.
print("Slicing identity behavior:", original[:] is original)

nested = ([1, 2], [3, 4])
shallow_copy = tuple(nested)
nested[0].append(99)
print("Nested mutable item changed:", shallow_copy)

# python3 Basics/data_structures/tuple/19_tuple_copy.py
