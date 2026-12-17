# Fibonacci sequence

count = 10
first = 0
second = 1

for _ in range(count):
    print(first, end=" ")
    first, second = second, first + second
print()

# python3 Basics/loops/26_fibonacci.py
