# Attributes and methods

# Explanation:
# Attributes store object state. Methods define behavior and usually receive self.

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I am {self.name}, age {self.age}"


student = Student("Asha", 22)
print(student.name)
print(student.introduce())

# python3 Basics/oops/02_attributes_methods.py
