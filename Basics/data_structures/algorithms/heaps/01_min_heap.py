# Min heap using heapq

import heapq

values = [42, 10, 33, 7, 19]
heapq.heapify(values)

print("Min heap:", values)
print("Minimum:", heapq.heappop(values))

heapq.heappush(values, 5)
print("After push:", values)
print("Smallest three:", heapq.nsmallest(3, values))

# python3 Basics/data_structures/algorithms/heaps/01_min_heap.py
