# defaultdict: dictionaries with automatic defaults

from collections import defaultdict

scores = defaultdict(list)
scores["Asha"].append(95)
scores["Ravi"].append(88)
print("Grouped lists:", dict(scores))

counts = defaultdict(int)
for word in ["a", "b", "a"]:
    counts[word] += 1
print("Counts:", dict(counts))

# python3 Basics/data_structures/collections/08_defaultdict.py
