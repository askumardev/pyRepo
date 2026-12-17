# Keys, values, and items views

student = {"name": "Asha", "age": 22, "course": "Python"}

print("keys:", student.keys())
print("values:", student.values())
print("items:", student.items())

student["grade"] = "A"
print("View reflects updates:", list(student.keys()))

print("Key list:", list(student.keys()))
print("Value list:", list(student.values()))
print("Item list:", list(student.items()))

# Views reflect dictionary changes and support set-like key operations.

# python3 Basics/data_structures/dict/06_dictionary_views.py
