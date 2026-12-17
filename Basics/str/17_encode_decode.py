# Encoding and decoding text bytes

text = "Python नमस्ते"

utf8_bytes = text.encode("utf-8")
print("UTF-8 bytes:", utf8_bytes)
print("Decoded UTF-8:", utf8_bytes.decode("utf-8"))

ascii_bytes = "Hello".encode("ascii")
print("ASCII bytes:", ascii_bytes)
print("Decoded ASCII:", ascii_bytes.decode("ascii"))

try:
    "नमस्ते".encode("ascii")
except UnicodeEncodeError as error:
    print("ASCII encoding error:", error)

# python3 Basics/str/17_encode_decode.py
