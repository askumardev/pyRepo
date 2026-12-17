# Dictionary membership checks

student = {"name": "Asha", "age": 22}

print("name is a key:", "name" in student)
print("Asha is a key:", "Asha" in student)
print("city is missing:", "city" not in student)
print("Asha is a value:", "Asha" in student.values())

# Membership checks keys by default.

# python3 Basics/data_structures/dict/08_dictionary_membership.py
