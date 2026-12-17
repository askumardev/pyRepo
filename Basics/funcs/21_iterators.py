# Iterator protocol

numbers = iter([10, 20, 30])

print(next(numbers))
print(next(numbers))
print(next(numbers))

try:
    print(next(numbers))
except StopIteration:
    print("Iterator exhausted")

# python3 Basics/funcs/21_iterators.py
