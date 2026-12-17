# Magic or dunder methods

# Explanation:
# Dunder methods customize built-in behavior such as strings and operators.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)


point = Point(2, 3) + Point(4, 5)
print(point)

# python3 Basics/oops/22_magic_methods.py
