# Positional-only, keyword-only, and combined parameters


def combined(first, /, middle, *, last):
    print(first, middle, last)


combined(1, 2, last=3)
combined(1, middle=2, last=3)

# python3 Basics/funcs/07_mixed_argument_types.py
