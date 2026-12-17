# Named tuple: tuple with named fields

from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
point = Point(10, 20)

print("Point:", point)
print("Access by name:", point.x, point.y)
print("Access by index:", point[0], point[1])
print("Fields:", point._fields)
print("Dictionary:", point._asdict())

Point3D = namedtuple("Point3D", "x y z", defaults=(0,))
print("Defaults:", Point3D(1, 2))

# python3 Basics/data_structures/tuple/13_named_tuple.py
