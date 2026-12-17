# String immutability and object identity

original = "Python"
changed = original.replace("P", "J")

print("Original:", original)
print("Changed:", changed)
print("Original object id:", id(original))
print("Changed object id:", id(changed))

first = "hello"
second = "hello"
print("Interning may reuse objects:", first is second)

# To modify a string, create a new one.
list_version = list(original)
list_version[0] = "J"
rebuilt = "".join(list_version)
print("Rebuilt:", rebuilt)

# python3 Basics/str/07_string_immutability.py
