# Recursion


def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)


def fibonacci(number):
    if number <= 1:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


print("Factorial:", factorial(5))
print("Fibonacci:", fibonacci(7))

# python3 Basics/funcs/20_recursion.py
