# Raw strings prevent escape interpretation

normal_path = "C:\\temp\\new_file.txt"
raw_path = r"C:\temp\new_file.txt"
raw_quotes = r"This is a raw string"

print("Normal:", normal_path)
print("Raw:", raw_path)
print("Raw quotes:", raw_quotes)
print("Regular expression raw pattern:", r"\b[A-Za-z]+\b")

# Python raw strings cannot end with an odd number of backslashes.
# python3 Basics/str/03_raw_strings.py
