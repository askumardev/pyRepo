# nonlocal statement


def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    print(inner())
    print(inner())


outer()

# python3 Basics/funcs/14_nonlocal_scope.py
