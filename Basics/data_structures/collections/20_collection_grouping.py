# Grouping and accumulation utilities

from itertools import groupby
from collections import defaultdict

students = [
    ("Asha", "A"),
    ("Ravi", "B"),
    ("Neha", "A"),
]

groups = defaultdict(list)
for name, grade in students:
    groups[grade].append(name)
print("Grouped by grade:", dict(groups))

sorted_students = sorted(students, key=lambda item: item[1])
print("Grouped by adjacent grade:")
for grade, items in groupby(sorted_students, key=lambda item: item[1]):
    print(grade, [item[0] for item in items])

# python3 Basics/data_structures/collections/20_collection_grouping.py
