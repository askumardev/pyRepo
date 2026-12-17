# Accessing dictionary values

student = {"id": 101, "name": "Asha", "age": 22}

print("Bracket access:", student["name"])
print("get existing key:", student.get("age"))
print("get missing key:", student.get("course"))
print("get with default:", student.get("course", "Not assigned"))

print("setdefault existing:", student.setdefault("name", "Unknown"))
print("setdefault missing:", student.setdefault("course", "Python"))
print("Updated dictionary:", student)

# student["course"]  # KeyError if the key is missing

# python3 Basics/data_structures/dict/03_dictionary_access.py
