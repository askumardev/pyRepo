# Case conversion methods

text = "python programming"

print("lower:", text.lower())
print("upper:", text.upper())
print("capitalize:", text.capitalize())
print("title:", text.title())
print("swapcase:", text.swapcase())
print("casefold:", "Straße".casefold())

# casefold is useful for robust case-insensitive comparison
print("Comparison:", "STRASSE".lower() == "Straße".casefold())

# python3 Basics/str/08_case_methods.py
