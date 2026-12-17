# Tuples with enumerate(), zip(), and mapping

names = ("Asha", "Ravi", "Neha")
scores = (88, 92, 95)

print("Enumerated:", tuple(enumerate(names, start=1)))
print("Zipped:", tuple(zip(names, scores)))

for rank, (name, score) in enumerate(zip(names, scores), start=1):
    print(rank, name, score)

score_map = dict(zip(names, scores))
print("Score map:", score_map)

# python3 Basics/data_structures/tuple/21_tuple_enumerate_zip.py
