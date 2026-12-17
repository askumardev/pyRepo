# Converting tuples to and from other collections

numbers = [1, 2, 3, 4]
number_tuple = tuple(numbers)
print("List to tuple:", number_tuple)

back_to_list = list(number_tuple)
print("Tuple to list:", back_to_list)

print("Tuple to set:", set((1, 2, 2, 3)))
print("Set to tuple:", tuple({4, 5, 6}))

items = (("name", "Asha"), ("age", 22))
print("Tuple to dictionary:", dict(items))

# python3 Basics/data_structures/tuple/15_tuple_conversion.py
