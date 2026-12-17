# defaultdict for automatic default values

from collections import defaultdict

scores = defaultdict(list)
scores["Asha"].append(95)
scores["Asha"].append(88)
scores["Ravi"].append(92)

print("Grouped scores:", dict(scores))

word_types = defaultdict(int)
for word in ["python", "java", "python"]:
    word_types[word] += 1
print("Word counts:", dict(word_types))

# defaultdict creates values only when an absent key is accessed.

# python3 Basics/data_structures/dict/18_defaultdict.py
