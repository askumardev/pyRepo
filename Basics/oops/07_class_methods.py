# Class methods

# Explanation:
# @classmethod methods receive cls and operate on class-level state.

class Employee:
    employee_count = 0

    def __init__(self, name):
        self.name = name
        Employee.employee_count += 1

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count


Employee("Asha")
Employee("Ravi")
print("Employee count:", Employee.get_employee_count())

# python3 Basics/oops/07_class_methods.py
