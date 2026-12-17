# Split, join, partition, and line methods

text = "Apple,Banana,Cherry"
print("split:", text.split(","))
print("rsplit:", "one-two-three".rsplit("-", 1))
print("splitlines:", "A\nB\nC".splitlines())

print("join:", " | ".join(["A", "B", "C"]))
print("partition:", "name=value".partition("="))
print("rpartition:", "a/b/c".rpartition("/"))
print("split first word:", "Hello Python".split(maxsplit=1))

lines = ["A", "B", "C"]
print("Join with newline:", "\n".join(lines))

# python3 Basics/str/12_split_join_partition.py
