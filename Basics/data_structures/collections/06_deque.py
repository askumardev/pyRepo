# deque: double-ended queue

from collections import deque

queue = deque(["A", "B"], maxlen=4)
queue.append("C")
queue.appendleft("Start")

print("Deque:", queue)
print("Pop left:", queue.popleft())
print("Pop right:", queue.pop())

queue.extend(["D", "E", "F"])
print("Maximum length deque:", queue)
queue.rotate(1)
print("Rotated:", queue)

# python3 Basics/data_structures/collections/06_deque.py
