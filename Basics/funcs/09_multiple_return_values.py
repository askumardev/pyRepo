# Multiple return values


def calculate(first, second):
    return first + second, first - second, first * second


addition, subtraction, multiplication = calculate(10, 4)
print(addition, subtraction, multiplication)

# Python returns multiple values as a tuple.
result = calculate(10, 4)
print("Tuple result:", result)

# python3 Basics/funcs/09_multiple_return_values.py
