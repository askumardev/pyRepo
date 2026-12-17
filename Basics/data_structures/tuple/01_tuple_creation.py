# Creating tuples

empty = ()
single = (10,)
two_items = (10, 20)
mixed = (1, "Python", 3.14, True)
from_constructor = tuple([1, 2, 3])
from_string = tuple("Python")
from_range = tuple(range(1, 6))

print("Empty:", empty, type(empty))
print("Single item:", single)
print("Two items:", two_items)
print("Mixed:", mixed)
print("From constructor:", from_constructor)
print("From string:", from_string)
print("From range:", from_range)

# Without a comma, parentheses do not create a tuple.
not_a_tuple = (10)
print("Not a tuple:", not_a_tuple, type(not_a_tuple))

# python3 Basics/data_structures/tuple/01_tuple_creation.py
