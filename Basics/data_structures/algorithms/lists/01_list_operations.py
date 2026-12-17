# Dynamic list operations

numbers = [10, 20, 30]
numbers.append(40)
numbers.insert(1, 15)
numbers.extend([50, 60])

print("Numbers:", numbers)
print("First:", numbers[0])
print("Slice:", numbers[1:4])
print("Length:", len(numbers))

removed = numbers.pop()
print("Removed:", removed)
print("Remaining:", numbers)

# python3 Basics/data_structures/algorithms/lists/01_list_operations.py
