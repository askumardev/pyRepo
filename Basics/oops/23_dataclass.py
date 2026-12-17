# Dataclasses

# Explanation:
# @dataclass generates common methods for simple data containers.

from dataclasses import dataclass


@dataclass
class Student:
    student_id: int
    name: str
    age: int


student = Student(101, "Asha", 22)
print(student)
print(student.name)

# python3 Basics/oops/23_dataclass.py
