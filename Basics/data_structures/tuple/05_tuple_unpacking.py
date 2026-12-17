# Tuple unpacking

student = (101, "Asha", 22)
student_id, name, age = student
print(student_id, name, age)

# Python can unpack sequences directly.
x, y, z = 10, 20, 30
print("Coordinates:", x, y, z)

# Starred unpacking
first, *middle, last = (1, 2, 3, 4, 5)
print("First:", first)
print("Middle:", middle)
print("Last:", last)

head, *tail = (1, 2, 3)
print("Head:", head, "Tail:", tail)

# python3 Basics/data_structures/tuple/05_tuple_unpacking.py
