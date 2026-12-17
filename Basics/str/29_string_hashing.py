# Hashing and deterministic versus randomized values

text = "Python"

print("String hash:", hash(text))
print("Hash in a set:", len(set(["Python", "Python", "Java"])))

# Use hash only in a process; do not persist it as a file format or database key.
# Use sha or another explicit algorithm for stable digests.
import hashlib

print("SHA-256:", hashlib.sha256(text.encode("utf-8")).hexdigest())

# python3 Basics/str/29_string_hashing.py
