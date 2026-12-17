# Python array module: arrays with one fixed element type

from array import array

integer_array = array("i", [10, 20, 30, 40])
character_array = array("u", ["a", "b", "c"])

print("Integer array:", integer_array)
print("Type code:", integer_array.typecode)
print("Item size:", integer_array.itemsize)

integer_array.append(50)
integer_array.insert(1, 15)
print("Modified integer array:", integer_array)

print("Character array:", character_array)

# Standard array elements must match the declared type.
# integer_array.append(3.14)  # TypeError

# python3 Basics/data_structures/arr/11_array_module.py
