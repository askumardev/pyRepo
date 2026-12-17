# str.format() formatting

print("{} + {} = {}".format(10, 20, 30))
print("{1} comes before {0}".format("first", "second"))
print("Name: {name}, Age: {age}".format(name="Asha", age=22))
print("Name: {0.name}".format(type("x", (), {"name": "Python"})()))

print("Integer: {:d}".format(42))
print("Float: {:.2f}".format(12.345))
print("Percentage: {:.1%}".format(0.756))
print("Binary: {:b}".format(10))
print("Hexadecimal: {:x}".format(255))
print("Padded: {:05d}".format(42))

# python3 Basics/str/13_format_method.py
