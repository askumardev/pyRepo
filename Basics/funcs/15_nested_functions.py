# Nested functions


def outer(message):
    def inner():
        print(message)

    return inner


hello = outer("Hello")
goodbye = outer("Goodbye")
hello()
goodbye()

# python3 Basics/funcs/15_nested_functions.py
