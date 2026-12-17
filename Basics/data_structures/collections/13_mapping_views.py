# Mapping views: keys, values, and items

settings = {"theme": "light", "language": "en"}

keys = settings.keys()
values = settings.values()
items = settings.items()

print("Keys:", keys)
print("Values:", values)
print("Items:", items)

settings["font_size"] = 14
print("Views reflect updates:", list(keys), list(values), list(items))

print("Keys list:", list(keys))
print("Values list:", list(values))
print("Items list:", list(items))

# python3 Basics/data_structures/collections/13_mapping_views.py
