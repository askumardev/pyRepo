# String comparison and membership

first = "apple"
second = "banana"

print("Equality:", first == "apple")
print("Inequality:", first != second)
print("Lexicographic:", first < second)
print("Substring membership:", "app" in first)
print("Not membership:", "cat" not in first)

lower_a = "apple"
lower_b = "APPLE"
print("Case-sensitive:", lower_a == lower_b)
print("Case-insensitive:", lower_a.lower() == lower_b.lower())

# python3 Basics/str/19_comparison_membership.py
