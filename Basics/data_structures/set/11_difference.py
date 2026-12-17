# Set difference: elements in one set but not another

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7}

print("A - B:", set_a - set_b)
print("A difference B:", set_a.difference(set_b))
print("B - A:", set_b - set_a)

set_a.difference_update(set_b)
print("A after difference update:", set_a)

# Difference is not symmetric.

# python3 Basics/data_structures/set/11_difference.py
