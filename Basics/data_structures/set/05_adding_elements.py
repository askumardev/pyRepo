# Adding elements to a set

numbers = {1, 2, 3}

numbers.add(4)
print("add:", numbers)

numbers.update([5, 6])
numbers.update((7, 8), {9, 10})
print("update:", numbers)

# add() accepts one element; update() accepts an iterable.
numbers.add(5)
print("Duplicate ignored:", numbers)

# python3 Basics/data_structures/set/05_adding_elements.py
