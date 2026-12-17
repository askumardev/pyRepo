# Deque: insert and remove at both ends

from collections import deque

items = deque([2, 3, 4])
items.appendleft(1)
items.append(5)
print("Deque:", items)
print("Pop left:", items.popleft())
print("Pop right:", items.pop())
print("Remaining:", items)
items.rotate(1)
print("Rotated:", items)

# python3 Basics/data_structures/algorithms/deques/01_deque_operations.py
