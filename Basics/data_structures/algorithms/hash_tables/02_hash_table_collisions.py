# Hash table collisions

class CollisionTable:
    def __init__(self):
        self.buckets = [[] for _ in range(5)]

    def put(self, key, value):
        index = hash(key) % len(self.buckets)
        self.buckets[index].append((key, value))

    def get(self, key):
        index = hash(key) % len(self.buckets)
        for stored_key, value in self.buckets[index]:
            if stored_key == key:
                return value
        return None


table = CollisionTable()
for key in ["a", "f", "k", "p"]:
    table.put(key, key.upper())

print("a:", table.get("a"))
print("f:", table.get("f"))
print("Buckets:", table.buckets)

# python3 Basics/data_structures/algorithms/hash_tables/02_hash_table_collisions.py
