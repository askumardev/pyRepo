# Regular expression basics

import re

text = "Python 3, Java 17, C++ 20"

print("Find all digits:", re.findall(r"\d+", text))
print("Find all words:", re.findall(r"[A-Za-z]+", text))
print("Search:", re.search(r"Java", text))
print("Full match:", re.fullmatch(r"Python", "Python") is not None)
print("Match from start:", re.match(r"Python", text))
print("Split by comma:", re.split(r",\s*", text))

updated = re.sub(r"\d+", "#", text)
print("Substitution:", updated)

# python3 Basics/str/23_regex_basics.py
