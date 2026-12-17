# List comprehensions

numbers = [1, 2, 3, 4, 5, 6]

squares = [number ** 2 for number in numbers]
even_numbers = [number for number in numbers if number % 2 == 0]
labels = ["even" if number % 2 == 0 else "odd" for number in numbers]
products = [a * b for a in [1, 2] for b in [10, 20]]

print("Squares:", squares)
print("Even numbers:", even_numbers)
print("Labels:", labels)
print("Products:", products)

# python3 Basics/data_structures/arr/07_comprehensions.py
