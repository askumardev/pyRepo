# str(), repr(), and printable representations

text = "Hello\nWorld"

print("str():", str(text))
print("repr():", repr(text))
print("Ascii representation:", ascii(text))
print("format default:", format(text))
print("format repr:", format(text, ">20"))

values = ["Python", 10, True, None]
print("print uses str:", values)
print("repr of list:", repr(values))

# python3 Basics/str/16_repr_and_str.py
