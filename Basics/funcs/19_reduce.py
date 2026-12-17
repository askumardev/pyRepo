# reduce()

from functools import reduce

numbers = [1, 2, 3, 4, 5]

sum_result = reduce(lambda left, right: left + right, numbers)
product = reduce(lambda left, right: left * right, numbers)

print("Sum:", sum_result)
print("Product:", product)

# python3 Basics/funcs/19_reduce.py
