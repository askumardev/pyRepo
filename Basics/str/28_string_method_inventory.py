# Discovering all methods available on a string

example = "Python"

methods = [name for name in dir(example) if not name.startswith("_")]
print("Public string methods:", len(methods))
for name in methods:
    print(name)

print("Help for count:")
help(str.count)

# python3 Basics/str/28_string_method_inventory.py
