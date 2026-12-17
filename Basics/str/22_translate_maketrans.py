# Character translation with translate() and maketrans()

text = "Hello Python 123"

simple_table = str.maketrans("aeiou", "AEIOU")
print("Translate vowels:", text.translate(simple_table))

delete_table = str.maketrans("", "", "123")
print("Delete numbers:", text.translate(delete_table))

combined_table = str.maketrans({"P": "J", " ": "_", "H": "h"})
print("Combined mapping:", text.translate(combined_table))

# python3 Basics/str/22_translate_maketrans.py
