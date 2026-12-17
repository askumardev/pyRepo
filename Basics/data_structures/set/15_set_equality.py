# Set equality and comparison

set_a = {1, 2, 3}
set_b = {3, 2, 1}
set_c = {1, 2, 3, 4}

print("A == B:", set_a == set_b)
print("A != C:", set_a != set_c)
print("Sets ignore insertion order:", set([3, 2, 1]) == set([1, 2, 3]))

# Sets cannot be ordered using < for sorting; < means strict subset.
print("Subset result:", set_a < set_c)

# python3 Basics/data_structures/set/15_set_equality.py
