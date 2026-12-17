# Set union: combine unique elements

set_a = {1, 2, 3}
set_b = {3, 4, 5}

print("Union with operator:", set_a | set_b)
print("Union with method:", set_a.union(set_b))
print("Union with multiple sets:", set_a.union(set_b, {6, 7}))

set_a.update(set_b)
print("Update union:", set_a)

# union(), |, and |= do not require equal set types.

# python3 Basics/data_structures/set/09_union.py
