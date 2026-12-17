# String validation methods

values = ["Python", "Python123", "12345", "12.5", "   ", "python_name", "abc"]

for value in values:
    print(value)
    print("  alnum:", value.isalnum())
    print("  alpha:", value.isalpha())
    print("  decimal:", value.isdecimal())
    print("  digit:", value.isdigit())
    print("  numeric:", value.isnumeric())
    print("  ascii:", value.isascii())
    print("  identifier:", value.isidentifier())
    print("  printable:", value.isprintable())
    print("  lower:", value.islower())
    print("  upper:", value.isupper())
    print("  title:", value.istitle())
    print("  space:", value.isspace())

# python3 Basics/str/11_string_validation.py
