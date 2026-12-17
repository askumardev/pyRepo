# yield from


def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


nested = [1, [2, 3], [4, [5, 6]]]
print(list(flatten(nested)))

# python3 Basics/funcs/23_yield_from.py
