# Priority queue using heapq

import heapq

priority_queue = []
heapq.heappush(priority_queue, (2, "medium task"))
heapq.heappush(priority_queue, (1, "urgent task"))
heapq.heappush(priority_queue, (3, "low task"))

while priority_queue:
    priority, task = heapq.heappop(priority_queue)
    print(priority, task)

# python3 Basics/data_structures/algorithms/heaps/03_priority_queue.py
