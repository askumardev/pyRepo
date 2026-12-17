# Removing dictionary entries

student = {"name": "Asha", "age": 22, "course": "Python"}

removed = student.pop("course")
print("pop:", student, "removed", removed)

print("pop with default:", student.pop("city", "Unknown"))

last_item = student.popitem()
print("popitem:", student, "removed", last_item)

student.clear()
print("clear:", student)

# del is an alternative deletion statement.
temp = {"a": 1, "b": 2}
del temp["a"]
print("del:", temp)

# python3 Basics/data_structures/dict/05_dictionary_delete.py
