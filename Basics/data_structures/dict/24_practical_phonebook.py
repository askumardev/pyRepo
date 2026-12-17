# Practical phonebook dictionary

phonebook = {
    "Asha": "9876543210",
    "Ravi": "9123456780",
}

phonebook["Neha"] = "9988776655"
print("Phonebook:", phonebook)

name = "Ravi"
print(name, "phone:", phonebook.get(name, "Not found"))

removed = phonebook.pop("Asha", None)
print("Removed:", removed)
print("After removal:", phonebook)

# python3 Basics/data_structures/dict/24_practical_phonebook.py
