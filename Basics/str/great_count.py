# python3 Basics/str/great_count.py

str = "gggggggrrrrrrrreeeeeeeeeeaaaaaaaattttttttttttttt"
arr = list(str)
print(arr)
hsh = {x: arr.count(x) for x in set(arr)}
print(hsh)

print("-----------------------")
# s = "gggggggrrrrrrrreeeeeeeeeeaaaaaaaattttttttttttttt"
# hsh = {}

# for char in s:
#     if char in hsh:
#         hsh[char] += 1
#     else:
#         hsh[char] = 1

# print(hsh)
# print("-----------------------")
# from collections import Counter

# s = "gggggggrrrrrrrreeeeeeeeeeaaaaaaaattttttttttttttt"

# hsh = Counter(s)
# print(hsh)