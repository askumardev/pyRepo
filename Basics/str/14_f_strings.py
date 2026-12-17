# F-string formatting

name = "Satish"
score = 86.456
items = 3

print(f"Name: {name}")
print(f"Score: {score:.2f}")
print(f"Items: {items:03d}")
print(f"Percentage: {score / 100:.1%}")
print(f"Name in uppercase: {name.upper()}")
print(f"Expression result: {10 * 5}")
print(f"Debug score: {score=}")
print(f"Aligned: {name:>10} | {name:<10} | {name:^10}")

# python3 Basics/str/14_f_strings.py
