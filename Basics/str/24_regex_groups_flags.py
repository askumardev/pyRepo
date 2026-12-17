# Regex groups, named groups, and flags

import re

text = "Name: Satish, Email: satish@example.com"
pattern = r"(?P<name>[A-Za-z]+).*?(?P<email>[\w.+-]+@[\w.-]+)"
match = re.search(pattern, text)

if match:
    print("Groups:", match.groups())
    print("Named groups:", match.groupdict())

phones = "Call 9876543210 or 9123456789"
print("Phone matches:", re.findall(r"\b\d{10}\b", phones))

print("Ignore case:", re.search(r"python", "PYTHON", re.IGNORECASE))
print("Multiline:", re.findall(r"^Item.*", "Item A\nText\nItem B", re.MULTILINE))

# python3 Basics/str/24_regex_groups_flags.py
