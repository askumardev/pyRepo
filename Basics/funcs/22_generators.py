# Generator functions and yield


def count_up(limit):
    for number in range(1, limit + 1):
        yield number


for value in count_up(5):
    print(value)

print("Type:", type(count_up(3)))

# python3 Basics/funcs/22_generators.py
