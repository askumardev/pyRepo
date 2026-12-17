# Practical dictionary word count

text = "Python is easy. Python is powerful and Python is fun."

counts = {}
for word in text.lower().replace(".", "").split():
    counts[word] = counts.get(word, 0) + 1

print("Word count:", counts)
print("Most frequent:", max(counts, key=counts.get))

from collections import Counter
print("Counter version:", Counter(text.lower().replace(".", "").split()))

# python3 Basics/data_structures/dict/23_practical_word_count.py
