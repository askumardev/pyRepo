# Sets with custom hashable objects

class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

    def __hash__(self):
        return hash(self.student_id)

    def __eq__(self, other):
        return isinstance(other, Student) and self.student_id == other.student_id

    def __repr__(self):
        return f"Student({self.student_id}, {self.name!r})"

first = Student(101, "Asha")
second = Student(101, "Asha Updated")
third = Student(102, "Ravi")

students = {first, second, third}
print("Unique student objects:", students)

# Equal objects must have equal hash values.

# python3 Basics/data_structures/set/21_set_with_hashable_objects.py
