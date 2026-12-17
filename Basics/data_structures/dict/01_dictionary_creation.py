# Creating dictionaries

empty = {}
with_literal = {"name": "Asha", "age": 22}
with_constructor = dict(name="Ravi", age=24)
from_pairs = dict([("city", "Bengaluru"), ("country", "India")])
from_zip = dict(zip(["name", "age"], ["Neha", 21]))
from_comprehension = {number: number ** 2 for number in range(1, 6)}

print("Empty:", empty, type(empty))
print("Literal:", with_literal)
print("Constructor:", with_constructor)
print("From pairs:", from_pairs)
print("From zip:", from_zip)
print("From comprehension:", from_comprehension)

# python3 Basics/data_structures/dict/01_dictionary_creation.py
