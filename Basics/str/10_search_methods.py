# Searching, replacing, and counting

text = "Python is easy. Python is powerful."

print("Length:", len(text))
print("Count:", text.count("Python"))
print("find:", text.find("is"))
print("rfind:", text.rfind("is"))
print("Not found:", text.find("Java"))

print("index:", text.index("easy"))
# text.index("Java") raises ValueError

print("Replace:", text.replace("Python", "Java"))
print("Replace once:", text.replace("is", "was", 1))
print("Starts with:", text.startswith("Python"))
print("Ends with:", text.endswith("."))

# python3 Basics/str/10_search_methods.py
