# Sorting dictionaries

scores = {"Asha": 95, "Ravi": 88, "Neha": 92}

print("Sorted keys:", sorted(scores))
print("Sorted by value:", sorted(scores.items(), key=lambda item: item[1]))
print("Sorted descending:", sorted(scores.items(), key=lambda item: item[1], reverse=True))

ordered_by_score = dict(sorted(scores.items(), key=lambda item: item[1]))
print("New ordered dictionary:", ordered_by_score)

# python3 Basics/data_structures/dict/13_dictionary_sorting.py
