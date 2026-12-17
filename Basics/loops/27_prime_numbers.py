# Prime number check

number = 29
is_prime = number >= 2

for divisor in range(2, int(number ** 0.5) + 1):
    if number % divisor == 0:
        is_prime = False
        break

print("Prime:", is_prime)

# python3 Basics/loops/27_prime_numbers.py
