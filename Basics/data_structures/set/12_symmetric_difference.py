# Symmetric difference: elements present in exactly one set

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("Symmetric difference with operator:", set_a ^ set_b)
print("Symmetric difference with method:", set_a.symmetric_difference(set_b))

set_a.symmetric_difference_update(set_b)
print("After symmetric difference update:", set_a)

# It equals (A - B) union (B - A).

# python3 Basics/data_structures/set/12_symmetric_difference.py
