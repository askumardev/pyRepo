# Decorators


def log_call(function):
    def wrapper(*args, **kwargs):
        print("Calling:", function.__name__)
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(first, second):
    return first + second


print(add(10, 20))

# python3 Basics/funcs/24_decorator.py
