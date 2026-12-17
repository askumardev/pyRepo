# Positive and negative string indexes

text = "PYTHON"

print("Text:", text)
print("First character:", text[0])
print("Third character:", text[2])
print("Last character:", text[-1])
print("Second from last:", text[-2])

for index, character in enumerate(text):
    print(index, character)

# text[0] = "X"  # TypeError: strings are immutable

# python3 Basics/str/04_string_indexing.py
