# Max heap using negated priorities

import heapq

values = [42, 10, 33, 7, 19]
max_heap = [-value for value in values]
heapq.heapify(max_heap)

print("Maximum:", -heapq.heappop(max_heap))
print("Heap contents:", [-value for value in max_heap])

# python3 Basics/data_structures/algorithms/heaps/02_max_heap.py
