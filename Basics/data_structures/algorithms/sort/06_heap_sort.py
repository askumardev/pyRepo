# Heap sort

import heapq


def heap_sort(values):
    heap = values.copy()
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


print(heap_sort([38, 27, 43, 3, 9, 82, 10]))

# python3 Basics/data_structures/algorithms/sort/06_heap_sort.py
