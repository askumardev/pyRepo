# Queue class

from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def is_empty(self):
        return len(self.items) == 0


queue = Queue()
queue.enqueue("Task 1")
queue.enqueue("Task 2")
print("Dequeue:", queue.dequeue())
print("Empty:", queue.is_empty())

# python3 Basics/data_structures/algorithms/queues/02_queue_class.py
