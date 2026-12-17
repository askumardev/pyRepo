# Merging dictionaries

defaults = {"theme": "light", "language": "en"}
preferences = {"language": "fr", "notifications": True}

print("merge |:", defaults | preferences)
print("reverse merge:", preferences | defaults)

merged = defaults.copy()
merged.update(preferences)
print("merge update:", merged)

defaults |= preferences
print("in-place |==:", defaults)

# In Python 3.9+, | combines dictionaries.

# python3 Basics/data_structures/dict/12_dictionary_merge.py
