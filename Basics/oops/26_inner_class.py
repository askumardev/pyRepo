# Inner or nested classes

# Explanation:
# A class can be defined inside another class for tightly related behavior.

class Student:
    def __init__(self, name):
        self.name = name
        self.laptop = self.Laptop("Python")

    class Laptop:
        def __init__(self, operating_system):
            self.operating_system = operating_system


student = Student("Asha")
print(student.name, student.laptop.operating_system)

# python3 Basics/oops/26_inner_class.py
