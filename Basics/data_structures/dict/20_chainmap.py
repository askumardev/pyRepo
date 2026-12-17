# ChainMap for searching multiple dictionaries

from collections import ChainMap

defaults = {"theme": "light", "language": "en"}
user = {"language": "fr", "notifications": True}
settings = ChainMap(user, defaults)

print("Settings:", settings)
print("language:", settings["language"])
print("theme:", settings["theme"])

settings["font_size"] = 14
print("Maps:", settings.maps)

# The first mapping containing a key wins.

# python3 Basics/data_structures/dict/20_chainmap.py
