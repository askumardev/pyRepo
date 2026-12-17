# Iterating through arrays

names = ["Asha", "Ravi", "Neha", "Sam"]

print("for-each loop:")
for name in names:
    print(name)

print("Using index:")
for index in range(len(names)):
    print(index, names[index])

print("Using enumerate:")
for index, name in enumerate(names, start=1):
    print(index, name)

print("Using while:")
index = 0
while index < len(names):
    print(names[index])
    index += 1

# python3 Basics/data_structures/arr/06_iteration.py
