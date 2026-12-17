# Prefixes, suffixes, and removals

filename = "report.final.txt"

print("Starts with report:", filename.startswith("report"))
print("Ends with txt:", filename.endswith(".txt"))
print("Multiple suffixes:", filename.endswith((".txt", ".csv")))
print("Remove prefix:", "pre_python".removeprefix("pre_"))
print("Remove suffix:", filename.removesuffix(".txt"))
print("Missing prefix:", "python".removeprefix("pre_"))

# python3 Basics/str/21_prefix_suffix.py
