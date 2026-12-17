# Breaking an infinite-style loop safely

number = 0

while True:
    number += 1
    print(number)
    if number == 5:
        break

# python3 Basics/loops/15_infinite_loop.py
