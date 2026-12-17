# UserDict, UserList, and UserString subclasses

from collections import UserDict, UserList, UserString

settings = UserDict({"theme": "light"})
settings["language"] = "en"
print("UserDict:", settings)

items = UserList([1, 2, 3])
items.append(4)
print("UserList:", items)

text = UserString("Python")
print("UserString:", text)
print("Upper:", text.upper())

# These classes simplify custom collection subclasses.

# python3 Basics/data_structures/collections/11_user_collections.py
