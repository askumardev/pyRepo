# Set comprehensions

numbers = range(1, 11)

even = {number for number in numbers if number % 2 == 0}
squares = {number ** 2 for number in numbers}
modulo = {number % 3 for number in numbers}

print("Even numbers:", even)
print("Squares:", squares)
print("Modulo 3 classes:", modulo)

words = ["Python", "java", "Python", "C"]
lowercase = {word.lower() for word in words}
print("Normalized words:", lowercase)

# python3 Basics/data_structures/set/08_set_comprehension.py
