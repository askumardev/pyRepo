# Tuple indexing

languages = ("Python", "Java", "C++", "JavaScript")

print("First:", languages[0])
print("Third:", languages[2])
print("Last:", languages[-1])
print("Second from last:", languages[-2])

for index, language in enumerate(languages):
    print(index, language)

# print(languages[10])  # IndexError

# python3 Basics/data_structures/tuple/03_tuple_indexing.py
