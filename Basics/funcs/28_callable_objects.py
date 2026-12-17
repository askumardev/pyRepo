# Callable objects and __call__


class Adder:
    def __init__(self, amount):
        self.amount = amount

    def __call__(self, number):
        return number + self.amount


add_ten = Adder(10)
print(callable(add_ten))
print(add_ten(5))

# python3 Basics/funcs/28_callable_objects.py
