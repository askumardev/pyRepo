# Returning multiple values as a tuple

def get_student():
    return 101, "Asha", 22

student_id, name, age = get_student()
print(student_id, name, age)

# Returning a tuple keeps a fixed group of values together.
result = get_student()
print("Tuple result:", result)
print("Result type:", type(result))

# python3 Basics/data_structures/tuple/16_tuple_multiple_returns.py
