# super() and constructor reuse

# Explanation:
# super() calls an inherited base implementation, especially useful for constructors.

class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course


student = Student("Asha", "Python")
print(student.name, student.course)

# python3 Basics/oops/15_super.py
