# Memoization and lru_cache

from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(number):
    if number < 2:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


print(fibonacci(30))
print(fibonacci.cache_info())

# python3 Basics/funcs/27_memoization.py
