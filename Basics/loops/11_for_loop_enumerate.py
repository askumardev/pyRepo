# for loop with enumerate()

fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

for position, fruit in enumerate(fruits, start=1):
    print(position, fruit)

# python3 Basics/loops/11_for_loop_enumerate.py
