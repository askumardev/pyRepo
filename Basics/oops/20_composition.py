# Composition

# Explanation:
# A whole contains another object and delegates work to it.

class Engine:
    def start(self):
        return "Engine started"


class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return self.engine.start()


print(Car().start())

# python3 Basics/oops/20_composition.py
