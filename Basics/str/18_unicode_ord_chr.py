# Unicode code points, ord(), chr(), and ASCII

print("ord A:", ord("A"))
print("chr 65:", chr(65))
print("Unicode capital:", chr(128512))

for character in "A1z":
    print(character, ord(character), hex(ord(character)))

print("ASCII range:")
print("".join(chr(code) for code in range(65, 91)))

# Unicode normalization is separate from ord/chr.
# python3 Basics/str/18_unicode_ord_chr.py
