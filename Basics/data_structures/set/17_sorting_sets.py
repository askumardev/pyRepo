# Sorting sets

numbers = {42, 10, 7, 33, 10}

print("Original set:", numbers)
print("Sorted ascending:", sorted(numbers))
print("Sorted descending:", sorted(numbers, reverse=True))
print("Sorted tuple:", tuple(sorted(numbers)))

words = {"Python", "is", "great"}
print("Sort by length:", sorted(words, key=len))

# Sorting converts the set into an ordered sequence.

# python3 Basics/data_structures/set/17_sorting_sets.py
