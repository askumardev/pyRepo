# Set performance for membership checks

items = set(range(1_000_000))

print("Membership result:", 500_000 in items)
print("Missing membership:", -1 in items)

# Sets use hash tables, so average membership is near O(1).
# Iteration and ordered operations depend on set contents and are not sorted.

# A set is usually better than a list for repeated membership checks.
values = list(range(10_000))
print("List membership:", 9_999 in values)

# python3 Basics/data_structures/set/23_set_performance.py
