# Object identity and equality

# Explanation:
# is compares object identity. == compares values when __eq__ is implemented.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return isinstance(other, Point) and self.x == other.x and self.y == other.y


first = Point(10, 20)
second = Point(10, 20)
print("Same object:", first is second)
print("Equal values:", first == second)

# python3 Basics/oops/27_object_identity.py
