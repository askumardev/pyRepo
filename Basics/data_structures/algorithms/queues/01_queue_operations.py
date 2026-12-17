# Queue using deque: first in, first out

from collections import deque

queue = deque()
queue.append("A")
queue.append("B")
queue.append("C")

print("Queue:", queue)
print("Front:", queue[0])
print("Dequeue:", queue.popleft())
print("After dequeue:", queue)

# python3 Basics/data_structures/algorithms/queues/01_queue_operations.py
