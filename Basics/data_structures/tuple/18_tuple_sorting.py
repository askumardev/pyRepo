# Sorting tuples

students = (
    ("Ravi", 88),
    ("Asha", 95),
    ("Neha", 90),
)

print("Lexicographic by name:", sorted(students))
print("Sort by score:", sorted(students, key=lambda student: student[1]))
print("Sort descending by score:", sorted(students, key=lambda student: student[1], reverse=True))

numbers = (42, 10, 33, 7)
print("Sorted tuple:", tuple(sorted(numbers)))

# python3 Basics/data_structures/tuple/18_tuple_sorting.py
