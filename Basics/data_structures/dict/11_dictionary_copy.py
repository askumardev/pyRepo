# Dictionary copying and aliasing

original = {"name": "Asha", "scores": [85, 90]}
aliased = original
shallow = original.copy()

import copy
deep = copy.deepcopy(original)

aliased["name"] = "Ravi"
print("Original after alias changed:", original)

shallow["scores"].append(95)
print("Deep copy before deep change:", deep)
print("Shallow copy changed original list:", original)

deep["scores"].append(100)
print("Deep copy:", deep)
print("Original remains separate:", original)

# python3 Basics/data_structures/dict/11_dictionary_copy.py
