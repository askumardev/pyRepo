# Classes and objects

# Explanation:
# A class defines a type. An object is an instance of that class.

class Student:
    pass


student_one = Student()
student_two = Student()

print(student_one)
print(student_two)
print("student_one is student_two:", student_one is student_two)
print("Student type:", type(student_one).__name__)

# python3 Basics/oops/01_classes_objects.py
