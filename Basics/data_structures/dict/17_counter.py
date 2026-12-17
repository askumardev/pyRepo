# Counter for frequency counts

from collections import Counter

words = "python java python c java python".split()
counts = Counter(words)

print("Counts:", counts)
print("Python count:", counts["python"])
print("Missing count:", counts["ruby"])
print("Most common:", counts.most_common(2))

counts.update(["python", "ruby"])
print("After update:", counts)

print("Counter from letters:", Counter("mississippi"))

# python3 Basics/data_structures/dict/17_counter.py
