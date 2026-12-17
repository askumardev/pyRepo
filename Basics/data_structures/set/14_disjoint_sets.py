# Disjoint sets: no shared elements

set_a = {1, 2, 3}
set_b = {4, 5, 6}
set_c = {3, 4, 5}

print("A and B disjoint:", set_a.isdisjoint(set_b))
print("A and C disjoint:", set_a.isdisjoint(set_c))
print("Shared elements:", set_a & set_c)

# python3 Basics/data_structures/set/14_disjoint_sets.py
