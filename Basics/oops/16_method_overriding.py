# Method overriding

# Explanation:
# A subclass replaces a base method with a more specific implementation.

class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


print(Rectangle(10, 5).area())

# python3 Basics/oops/16_method_overriding.py
