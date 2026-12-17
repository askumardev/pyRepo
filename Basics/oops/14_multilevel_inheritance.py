# Multilevel inheritance

# Explanation:
# Derived classes can inherit from other derived classes.

class LivingThing:
    def alive(self):
        return True


class Animal(LivingThing):
    def move(self):
        return "Moving"


class Bird(Animal):
    def fly(self):
        return "Flying"


bird = Bird()
print(bird.alive())
print(bird.move())
print(bird.fly())

# python3 Basics/oops/14_multilevel_inheritance.py
