# Nested tuples

matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9),
)

print("First row:", matrix[0])
print("Element at row 1, column 2:", matrix[1][2])

print("Matrix:")
for row in matrix:
    print(row)

flattened = tuple(value for row in matrix for value in row)
print("Flattened:", flattened)

# python3 Basics/data_structures/tuple/09_nested_tuples.py
