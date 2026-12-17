# Accessing set items through iteration and membership

languages = {"Python", "Java", "C++", "JavaScript"}

print("Iteration:")
for language in languages:
    print(language)

print("Enumerate:")
for index, language in enumerate(sorted(languages), start=1):
    print(index, language)

print("Python membership:", "Python" in languages)
print("Ruby membership:", "Ruby" in languages)
print("Python excluded:", "Python" not in languages)

# Sets do not provide direct index access.

# python3 Basics/data_structures/set/04_set_access_iteration.py
