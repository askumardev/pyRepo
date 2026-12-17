# Old-style percent formatting

print("Hello %s" % "Python")
print("%d + %d = %d" % (10, 20, 30))
print("Float: %.2f" % 12.345)
print("Character: %c" % 65)
print("Hex: %x" % 255)

values = {"name": "Asha", "age": 22}
print("Name: %(name)s, Age: %(age)d" % values)

# Modern code should prefer f-strings or str.format().
# python3 Basics/str/15_percent_formatting.py
