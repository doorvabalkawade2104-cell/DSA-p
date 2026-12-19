class HashTable:
    """Hash table with separate chaining and automatic resizing."""

    def __init__(self, capacity=8, max_load=0.75):
        self.capacity = capacity
        self.max_load = max_load
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]

    def _index(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)      # update existing
                return
        bucket.append((key, value))
        self.size += 1
        if self.size / self.capacity > self.max_load:
            self._resize()

    def get(self, key, default=None):
        for k, v in self.buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def remove(self, key):
        bucket = self.buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def contains(self, key):
        return any(k == key for k, _ in self.buckets[self._index(key)])

    def _resize(self):
        old = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old:
            for k, v in bucket:
                self.put(k, v)

    def display(self):
        for i, bucket in enumerate(self.buckets):
            print(f"[{i}] {bucket}")


if __name__ == "__main__":
    ht = HashTable()
    for name, age in [("alice", 30), ("bob", 25), ("carol", 41), ("dave", 19), ("eve", 35)]:
        ht.put(name, age)
    ht.put("bob", 26)                         # update
    print("Get bob:", ht.get("bob"))
    print("Contains eve:", ht.contains("eve"))
    ht.remove("carol")
    print("Size:", ht.size, "| Capacity:", ht.capacity)
    ht.display()
