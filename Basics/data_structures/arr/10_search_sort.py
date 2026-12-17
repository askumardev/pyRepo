# Searching and sorting arrays

numbers = [42, 10, 25, 10, 7, 33]

print("Linear search for 25:")
found_index = -1
for index, number in enumerate(numbers):
    if number == 25:
        found_index = index
        break
print("Index:", found_index)

print("Use Python built-in search:", numbers.index(10))

ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)
print("Original:", numbers)
print("Ascending:", ascending)
print("Descending:", descending)

print("Sort by custom key:")
words = ["Python", "is", "great"]
print(sorted(words, key=len))

# python3 Basics/data_structures/arr/10_search_sort.py
