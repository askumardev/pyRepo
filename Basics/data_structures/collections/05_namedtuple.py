# namedtuple: immutable named fields

from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
point = Point(10, 20)

print("Point:", point)
print("Named access:", point.x, point.y)
print("Index access:", point[0], point[1])
print("Dictionary:", point._asdict())
print("Replacement:", point._replace(y=30))

# python3 Basics/data_structures/collections/05_namedtuple.py
