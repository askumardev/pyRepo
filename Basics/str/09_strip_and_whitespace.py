# Removing whitespace and padding strings

text = "   Python is fun   "

print("strip:", repr(text.strip()))
print("lstrip:", repr(text.lstrip()))
print("rstrip:", repr(text.rstrip()))
print("strip characters:", "...Python...".strip("."))

print("center:", "Python".center(15, "-"))
print("ljust:", "Python".ljust(15, "."))
print("rjust:", "Python".rjust(15, "."))
print("zfill:", "42".zfill(6))
print("Expand tabs:", "A\tB".expandtabs(4))

# python3 Basics/str/09_strip_and_whitespace.py
