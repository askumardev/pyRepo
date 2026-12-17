# Iterating through dictionaries

student = {"name": "Asha", "age": 22, "course": "Python"}

print("Keys:")
for key in student:
    print(key)

print("Keys explicitly:")
for key in student.keys():
    print(key)

print("Values:")
for value in student.values():
    print(value)

print("Key-value pairs:")
for key, value in student.items():
    print(key, "=", value)

# python3 Basics/data_structures/dict/07_dictionary_iteration.py
