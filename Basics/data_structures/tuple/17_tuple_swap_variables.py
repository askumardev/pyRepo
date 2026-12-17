# Tuple unpacking for swapping variables

first = 10
second = 20
print("Before:", first, second)

first, second = second, first
print("After:", first, second)

left, right = "left", "right"
left, right = right, left
print("Swapped strings:", left, right)

# python3 Basics/data_structures/tuple/17_tuple_swap_variables.py
