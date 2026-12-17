# Inheritance

# Explanation:
# A subclass inherits attributes and methods from a base class.

class Animal:
    def speak(self):
        return "Some sound"


class Dog(Animal):
    def speak(self):
        return "Woof"


animal = Animal()
dog = Dog()
print(animal.speak())
print(dog.speak())

# python3 Basics/oops/12_inheritance.py
