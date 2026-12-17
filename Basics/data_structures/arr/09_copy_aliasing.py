# Aliasing and copying arrays

original = [1, 2, 3]
aliased = original
shallow_copy = original.copy()

aliased.append(4)
print("Original after alias changed:", original)
print("Shallow copy before other changes:", shallow_copy)

nested_original = [[1, 2], [3, 4]]
shallow = nested_original.copy()
import copy
deep = copy.deepcopy(nested_original)

shallow[0].append(99)
print("Nested shallow copy changed original:", nested_original)

nested_original[1].append(88)
print("Deep copy remains unchanged:", deep)

# python3 Basics/data_structures/arr/09_copy_aliasing.py
