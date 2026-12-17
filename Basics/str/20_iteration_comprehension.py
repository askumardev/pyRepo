# Iterating and comprehending strings

text = "Python"

for character in text:
    print(character)

print("Characters:", list(text))
print("Vowels:", [character for character in text if character.lower() in "aeiou"])
print("Character codes:", [ord(character) for character in text])
print("Uppercase characters:", "".join(character.upper() for character in text))
print("Indexes and characters:", list(enumerate(text)))

# python3 Basics/str/20_iteration_comprehension.py
