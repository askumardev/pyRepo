# Counter: mapping of values to counts

from collections import Counter

text = "python java python c java python"
counts = Counter(text.split())

print("Counts:", counts)
print("Most common:", counts.most_common(2))
print("Total:", counts.total())
print("Elements:", sorted(counts.elements()))

counts.subtract(["python", "ruby"])
print("After subtract:", counts)

# python3 Basics/data_structures/collections/07_counter.py
