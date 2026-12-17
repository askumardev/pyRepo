# Concatenation and repetition

first = "Hello"
second = "World"

print(first + " " + second)
print(first * 3)
print("-" * 30)

# Building strings efficiently
parts = ["Python", "is", "fun"]
result = " ".join(parts)
print("Joined result:", result)

# += creates a new string because strings are immutable
message = "Hello"
message += " World"
print(message)

# python3 Basics/str/06_concat_repetition.py
