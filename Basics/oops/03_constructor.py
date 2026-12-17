# Constructor: __init__

# Explanation:
# __init__ initializes a new object's state immediately after creation.

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rectangle = Rectangle(10, 5)
print("Width:", rectangle.width)
print("Height:", rectangle.height)
print("Area:", rectangle.area())

# python3 Basics/oops/03_constructor.py
