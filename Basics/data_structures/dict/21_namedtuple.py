# Named tuple for named fields with tuple behavior

from collections import namedtuple

Student = namedtuple("Student", ["student_id", "name", "age"])
student = Student(101, "Asha", 22)

print("Student:", student)
print("Name:", student.name)
print("Fields:", student._fields)
print("Dictionary:", student._asdict())
print("Unpacked:", tuple(student))

# A named tuple is immutable, unlike a regular dictionary.

# python3 Basics/data_structures/dict/21_namedtuple.py
