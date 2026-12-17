# Iterating through tuples

colors = ("red", "green", "blue")

print("For loop:")
for color in colors:
    print(color)

print("Enumerate:")
for index, color in enumerate(colors, start=1):
    print(index, color)

print("While loop:")
index = 0
while index < len(colors):
    print(colors[index])
    index += 1

print("Tuple comprehension equivalent:", tuple(color.upper() for color in colors))

# python3 Basics/data_structures/tuple/08_tuple_iteration.py
