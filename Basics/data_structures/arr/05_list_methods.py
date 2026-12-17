# Common list methods and built-in operations

numbers = [3, 1, 4, 1, 5, 9]

print("Length:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))
print("Count of 1:", numbers.count(1))
print("Index of 4:", numbers.index(4))
print("Membership:", 5 in numbers)

print("Copy:", numbers.copy())

numbers.sort()
print("Sorted ascending:", numbers)

numbers.sort(reverse=True)
print("Sorted descending:", numbers)

numbers.reverse()
print("Reversed:", numbers)

# python3 Basics/data_structures/arr/05_list_methods.py
