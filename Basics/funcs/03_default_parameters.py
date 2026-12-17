# Default parameters


def greet(name, prefix="Hello"):
    return f"{prefix}, {name}!"


print(greet("Asha"))
print(greet("Ravi", "Welcome"))

# Default arguments should generally be immutable values.

# python3 Basics/funcs/03_default_parameters.py
