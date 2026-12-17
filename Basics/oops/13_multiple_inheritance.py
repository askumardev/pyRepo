# Multiple inheritance

# Explanation:
# A class can inherit behavior from more than one base class.

class Flyer:
    def fly(self):
        return "Flying"


class Swimmer:
    def swim(self):
        return "Swimming"


class Duck(Flyer, Swimmer):
    pass


duck = Duck()
print(duck.fly())
print(duck.swim())

# python3 Basics/oops/13_multiple_inheritance.py
