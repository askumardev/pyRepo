# Tuple versus list

numbers_tuple = (1, 2, 3)
numbers_list = [1, 2, 3]

print("Tuple type:", type(numbers_tuple))
print("List type:", type(numbers_list))
print("Tuple immutable:", hasattr(numbers_tuple, "append") is False)
print("List mutable:", hasattr(numbers_list, "append") is True)

# List is a better fit for changing collections.
numbers_list.append(4)
print("Changed list:", numbers_list)

# Tuple is a better fit for fixed records and dictionary keys.
student = (101, "Asha", 22)
print("Fixed record:", student)

# python3 Basics/data_structures/tuple/20_tuple_list_comparison.py
