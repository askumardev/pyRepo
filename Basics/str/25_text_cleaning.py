# Practical text cleaning

import re

text = "   Hello,   Python!\nWelcome   to Python.   "

cleaned = text.strip()
cleaned = re.sub(r"\s+", " ", cleaned)
cleaned = re.sub(r"[^\w\s.!?,]", "", cleaned)

print("Original:", repr(text))
print("Cleaned:", cleaned)

sentence = "  python is easy  ".strip()
print("Normalized title:", sentence.title())
print("Words:", cleaned.split())
print("Unique words:", sorted(set(cleaned.lower().split())))

# python3 Basics/str/25_text_cleaning.py
