# Removing elements from a set

numbers = {1, 2, 3, 4, 5}

removed = numbers.pop()
print("pop:", numbers, "removed", removed)

numbers.remove(3)
print("remove:", numbers)

numbers.discard(100)
print("discard missing item:", numbers)

numbers.clear()
print("clear:", numbers)

# remove() raises KeyError for a missing item.
# discard() does not raise an exception.

# python3 Basics/data_structures/set/06_removing_elements.py
