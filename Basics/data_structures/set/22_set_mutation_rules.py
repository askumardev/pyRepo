# Set mutation rules

numbers = {1, 2, 3}

print("Before:", numbers)
numbers.add(4)
print("After add:", numbers)

numbers |= {5, 6}
print("After |=:", numbers)

numbers &= {1, 3, 5, 7}
print("After &=:", numbers)

numbers ^= {2, 3, 8}
print("After ^=:", numbers)

numbers -= {1, 8}
print("After -=:", numbers)

# The augmented operators modify the set in place.

# python3 Basics/data_structures/set/22_set_mutation_rules.py
