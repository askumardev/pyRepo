# range: immutable arithmetic sequence

print("Range:", range(1, 6))
print("List from range:", list(range(1, 6)))
print("Even numbers:", list(range(2, 11, 2)))
print("Reverse range:", list(range(10, 0, -2)))

values = range(5)
print("Length:", len(values))
print("Index:", values[3])
print("Slice:", values[1:4])
print("Membership:", 3 in values)

# range values are generated lazily and do not store every item.

# python3 Basics/data_structures/collections/02_range.py
