# Removing duplicates with sets

items = ["apple", "banana", "apple", "orange", "banana"]
unique_items = list(dict.fromkeys(items))
unique_items_by_set = list(set(items))

print("Original:", items)
print("Unique while preserving order:", unique_items)
print("Unique set conversion:", unique_items_by_set)

numbers = [1, 2, 2, 3, 3, 3]
print("Unique numbers:", set(numbers))
print("Count of unique numbers:", len(set(numbers)))

# python3 Basics/data_structures/set/18_duplicate_removal.py
