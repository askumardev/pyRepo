# memoryview: zero-copy view over a binary buffer

original = bytearray(b"Python")
view = memoryview(original)

print("Memoryview:", view)
print("Format:", view.format)
print("Length:", len(view))
print("Slice:", view[0:3].tobytes())

view[0] = ord("J")
print("Original changed through view:", original)

# A memoryview can help avoid copying binary data.
view.release()

# python3 Basics/data_structures/collections/04_memoryview.py
