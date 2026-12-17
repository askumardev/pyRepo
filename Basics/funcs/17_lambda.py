# Lambda functions

square = lambda number: number * number
add = lambda first, second: first + second
is_even = lambda number: number % 2 == 0

print(square(5))
print(add(10, 20))
print(is_even(8))

values = [3, 1, 4, 2]
print(sorted(values, key=lambda value: -value))

# python3 Basics/funcs/17_lambda.py
