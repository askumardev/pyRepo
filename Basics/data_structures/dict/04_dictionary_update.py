# Adding and updating dictionary values

student = {"name": "Asha", "age": 22}

student["age"] = 23
print("Bracket update:", student)

student["course"] = "Python"
print("New key:", student)

student.update(age=24, city="Bengaluru")
student.update({"name": "Asha Rao", "grade": "A"})
print("update():", student)

student |= {"level": "Beginner"}
print("Union update:", student)

# python3 Basics/data_structures/dict/04_dictionary_update.py
