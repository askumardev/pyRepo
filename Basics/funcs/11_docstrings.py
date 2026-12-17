# Function docstrings


def calculate_area(radius: float) -> float:
    """Return the area of a circle for a positive radius."""
    return 3.14159 * radius * radius


print(calculate_area(5))
print(calculate_area.__doc__)
help(calculate_area)

# python3 Basics/funcs/11_docstrings.py
