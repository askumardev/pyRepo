# dataclass: structured collection with generated methods

from dataclasses import dataclass, field

@dataclass
class Student:
    student_id: int
    name: str
    scores: list[int] = field(default_factory=list)

student = Student(101, "Asha", [95, 88])
print("Student:", student)
print("Name:", student.name)

copy_student = Student(102, "Ravi")
copy_student.scores.append(92)
print("Separate default list:", copy_student)

# python3 Basics/data_structures/collections/16_dataclass.py
