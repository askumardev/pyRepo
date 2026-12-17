# ChainMap: search over multiple mappings

from collections import ChainMap

defaults = {"theme": "light", "language": "en"}
user = {"language": "fr", "notifications": True}

settings = ChainMap(user, defaults)
print("language:", settings["language"])
print("theme:", settings["theme"])
print("maps:", settings.maps)

settings["font_size"] = 14
print("Updated maps:", settings.maps)

# python3 Basics/data_structures/collections/10_chainmap.py
