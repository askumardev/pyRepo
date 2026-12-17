# Polymorphism

# Explanation:
# Different classes can provide the same operation with different behavior.

class Dog:
    def speak(self):
        return "Woof"


class Cat:
    def speak(self):
        return "Meow"


def make_speak(animal):
    print(animal.speak())


make_speak(Dog())
make_speak(Cat())

# python3 Basics/oops/17_polymorphism.py
