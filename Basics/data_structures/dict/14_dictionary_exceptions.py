# Dictionary exceptions

student = {"name": "Asha"}

try:
    print(student["age"])
except KeyError as error:
    print("Missing key:", error)

# get() avoids an exception for a missing key.
print("Safe get:", student.get("age", "Unknown"))

try:
    invalid = {[1, 2]: "value"}
except TypeError as error:
    print("Unhashable key:", error)

# python3 Basics/data_structures/dict/14_dictionary_exceptions.py
