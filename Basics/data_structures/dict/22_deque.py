# deque: double-ended queue

from collections import deque

queue = deque(["first", "second"])
queue.append("third")
queue.appendleft("zero")

print("Deque:", queue)
print("Pop left:", queue.popleft())
print("Pop right:", queue.pop())
print("Remaining:", queue)

queue.rotate(1)
print("Rotated:", queue)

# deque supports fast additions and removals at both ends.

# python3 Basics/data_structures/dict/22_deque.py
