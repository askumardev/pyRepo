# List, set, and dictionary comprehensions

numbers = range(1, 11)

squares = [number ** 2 for number in numbers]
even = [number for number in numbers if number % 2 == 0]
even_set = {number for number in numbers if number % 2 == 0}
square_map = {number: number ** 2 for number in numbers}

print("Squares:", squares)
print("Even:", even)
print("Even set:", even_set)
print("Square map:", square_map)

# python3 Basics/loops/22_loop_comprehension.py
