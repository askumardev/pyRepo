# Instance variables

# Explanation:
# Instance variables belong to one object and may differ between objects.

class Student:
    def __init__(self, name):
        self.name = name


first = Student("Asha")
second = Student("Ravi")
first.name = "Asha Rao"

print("First:", first.name)
print("Second:", second.name)

# python3 Basics/oops/04_instance_variables.py
