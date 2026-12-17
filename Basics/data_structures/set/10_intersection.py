# Set intersection: common elements

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("Intersection with operator:", set_a & set_b)
print("Intersection with method:", set_a.intersection(set_b))
print("Intersection with multiple sets:", set_a.intersection(set_b, {4, 8}))

set_a.intersection_update(set_b)
print("Intersection update:", set_a)

# python3 Basics/data_structures/set/10_intersection.py
