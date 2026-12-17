# queue module: thread-safe collection containers

from queue import Queue, LifoQueue, PriorityQueue

fifo = Queue()
fifo.put("first")
fifo.put("second")
print("FIFO:", fifo.get(), fifo.get())

lifo = LifoQueue()
lifo.put("first")
lifo.put("second")
print("LIFO:", lifo.get(), lifo.get())

priority = PriorityQueue()
priority.put((2, "medium"))
priority.put((1, "high"))
priority.put((3, "low"))
print("Priority:", priority.get(), priority.get(), priority.get())

# python3 Basics/data_structures/collections/15_queue.py
