# Class variables

# Explanation:
# Class variables belong to the class and are shared by instances unless shadowed.

class Employee:
    company = "Python Systems"

    def __init__(self, name):
        self.name = name


first = Employee("Asha")
second = Employee("Ravi")

print(first.company, second.company)
Employee.company = "Tech Labs"
print(first.company, second.company)

# python3 Basics/oops/05_class_variables.py
