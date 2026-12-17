# Adding, inserting, replacing, and deleting elements

numbers = [10, 20, 30]

numbers.append(40)
print("append:", numbers)

numbers.insert(1, 15)
print("insert:", numbers)

numbers.extend([50, 60])
print("extend:", numbers)

numbers[0] = 5
print("replace:", numbers)

removed = numbers.pop()
print("pop:", numbers, "removed", removed)

numbers.remove(20)
print("remove:", numbers)

del numbers[0]
print("del:", numbers)

numbers.clear()
print("clear:", numbers)

# python3 Basics/data_structures/arr/04_modifying.py
