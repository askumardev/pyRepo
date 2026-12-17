# Tuples as dictionary keys

location = (12.9716, 77.5946)
locations = {
    location: "Bengaluru",
    (28.6139, 77.2090): "New Delhi",
}

print("Location:", locations[location])

coordinate_data = {
    (row, column): row * 10 + column
    for row in range(2)
    for column in range(3)
}
print("Coordinate data:", coordinate_data)

# Tuples must contain only hashable values to be dictionary keys.

# python3 Basics/data_structures/tuple/11_tuple_as_dictionary_key.py
