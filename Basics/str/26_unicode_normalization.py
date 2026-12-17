# Unicode normalization and comparison

import unicodedata

text = "Café"
decomposed = unicodedata.normalize("NFD", text)
composed = unicodedata.normalize("NFC", decomposed)

print("Original:", text)
print("Decomposed:", decomposed)
print("Composed:", composed)
print("Code points:", [f"U+{ord(character):04X}" for character in decomposed])

for character in "éＡ中":
    print(character, unicodedata.name(character, "UNKNOWN"), unicodedata.category(character))

# python3 Basics/str/26_unicode_normalization.py
