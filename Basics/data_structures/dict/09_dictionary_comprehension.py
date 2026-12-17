# Dictionary comprehensions

squares = {number: number ** 2 for number in range(1, 6)}
print("Squares:", squares)

names = ["Asha", "Ravi", "Neha"]
name_lengths = {name: len(name) for name in names}
print("Name lengths:", name_lengths)

even_squares = {number: number ** 2 for number in range(10) if number % 2 == 0}
print("Even squares:", even_squares)

source = {"a": 1, "b": 2, "c": 3}
inverted = {value: key for key, value in source.items()}
print("Inverted:", inverted)

# python3 Basics/data_structures/dict/09_dictionary_comprehension.py
