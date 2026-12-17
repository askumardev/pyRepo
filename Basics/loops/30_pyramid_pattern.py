# Pyramid pattern

rows = 5

for row in range(1, rows + 1):
    spaces = " " * (rows - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)

# python3 Basics/loops/30_pyramid_pattern.py
