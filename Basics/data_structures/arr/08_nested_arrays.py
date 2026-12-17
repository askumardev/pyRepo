# Nested arrays (arrays of arrays)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print("Element at row 1, column 2:", matrix[1][2])
print("First row:", matrix[0])

matrix[2][0] = 70
print("Updated matrix:")
for row in matrix:
    print(row)

flattened = [value for row in matrix for value in row]
print("Flattened:", flattened)

# python3 Basics/data_structures/arr/08_nested_arrays.py
