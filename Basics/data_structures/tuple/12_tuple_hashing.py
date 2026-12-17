# Hashing tuples

hashable = (1, 2, "Python")
print("Tuple hash:", hash(hashable))
print("In a set:", {(1, 2), (3, 4)})

# A tuple containing a mutable value cannot be hashed.
try:
    print(hash(([1, 2], 3)))
except TypeError as error:
    print("Hash error:", error)

# Hashability allows a tuple to become a dictionary key or set element.

# python3 Basics/data_structures/tuple/12_tuple_hashing.py
