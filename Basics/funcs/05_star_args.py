# *args: variable positional arguments


def total(*numbers):
    return sum(numbers)


print(total())
print(total(10))
print(total(10, 20, 30, 40))

values = [1, 2, 3]
print(total(*values))

# python3 Basics/funcs/05_star_args.py
