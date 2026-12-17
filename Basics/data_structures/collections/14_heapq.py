# heapq: in-place heap operations

import heapq

numbers = [5, 1, 8, 3, 2]
heapq.heapify(numbers)
print("Heap:", numbers)

heapq.heappush(numbers, 0)
print("After push:", numbers)
print("Pop smallest:", heapq.heappop(numbers))

print("Three smallest:", heapq.nsmallest(3, [9, 1, 4, 7, 2]))
print("Three largest:", heapq.nlargest(3, [9, 1, 4, 7, 2]))

# python3 Basics/data_structures/collections/14_heapq.py
