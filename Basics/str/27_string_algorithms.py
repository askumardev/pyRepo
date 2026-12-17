# Common string algorithms

text = "racecar"
print("Palindrome:", text == text[::-1])

sentence = "Python makes coding enjoyable"
words = sentence.split()
print("Reverse characters:", sentence[::-1])
print("Reverse words:", " ".join(words[::-1]))
print("Longest word:", max(words, key=len))

frequency = {}
for character in text:
    frequency[character] = frequency.get(character, 0) + 1
print("Character frequency:", frequency)

print("Anagram:", sorted("listen") == sorted("silent"))

# python3 Basics/str/27_string_algorithms.py
