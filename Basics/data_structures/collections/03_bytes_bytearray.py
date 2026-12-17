# bytes and bytearray binary collections

immutable_bytes = b"Python"
mutable_bytes = bytearray(b"Python")

print("bytes:", immutable_bytes, type(immutable_bytes))
print("bytearray:", mutable_bytes, type(mutable_bytes))
print("First byte:", immutable_bytes[0], chr(immutable_bytes[0]))

mutable_bytes[0] = ord("J")
mutable_bytes.append(ord("!"))
print("Modified bytearray:", mutable_bytes)
print("Decoded:", mutable_bytes.decode("ascii"))

# immutable_bytes[0] = 74  # TypeError

# python3 Basics/data_structures/collections/03_bytes_bytearray.py
