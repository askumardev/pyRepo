# Nested dictionaries

students = {
    101: {"name": "Asha", "scores": {"math": 95, "science": 88}},
    102: {"name": "Ravi", "scores": {"math": 82, "science": 91}},
}

print("All students:", students)
print("Student 101:", students[101])
print("Name:", students[101]["name"])
print("Science score:", students[101]["scores"]["science"])

students[102]["scores"]["math"] = 84
print("Updated nested value:", students[102])

# python3 Basics/data_structures/dict/10_nested_dictionary.py
