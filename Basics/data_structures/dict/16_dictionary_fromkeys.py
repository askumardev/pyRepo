# dict.fromkeys() and shared mutable values

new_dictionary = dict.fromkeys(["name", "age", "course"])
print("Missing values:", new_dictionary)

with_default = dict.fromkeys(["Python", "Java", "C++"], 0)
print("With default:", with_default)

# Mutable default values are shared by all keys.
shared = dict.fromkeys(["a", "b"], [])
shared["a"].append(1)
print("Shared mutable values:", shared)

# Build separate lists with a comprehension instead.
separate = {key: [] for key in ["a", "b"]}
separate["a"].append(1)
print("Separate mutable values:", separate)

# python3 Basics/data_structures/dict/16_dictionary_fromkeys.py
