# Simple hash table using chaining

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def hash_key(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        bucket = self.buckets[self.hash_key(key)]
        for index, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[index] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        bucket = self.buckets[self.hash_key(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return None


table = HashTable()
table.put("Python", 95)
table.put("Java", 88)
print("Python:", table.get("Python"))
print("Java:", table.get("Java"))

# python3 Basics/data_structures/algorithms/hash_tables/01_hash_table_chaining.py
