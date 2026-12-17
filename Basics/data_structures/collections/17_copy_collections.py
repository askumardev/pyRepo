# Copying collection objects

import copy

original = {"name": "Asha", "scores": [85, 90]}
shallow = copy.copy(original)
deep = copy.deepcopy(original)

shallow["scores"].append(95)
print("Original after shallow list mutation:", original)

deep["scores"].append(100)
print("Deep copy:", deep)
print("Original remains unchanged after deep mutation:", original)

# copy.copy() copies the outer container; deepcopy() copies nested objects too.

# python3 Basics/data_structures/collections/17_copy_collections.py
