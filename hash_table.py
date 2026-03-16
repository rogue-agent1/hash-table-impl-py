"""Hash Table — open addressing with linear probing + Robin Hood."""
class HashTable:
    def __init__(self, cap=16):
        self.cap = cap; self.size = 0
        self.keys = [None]*cap; self.vals = [None]*cap; self.dists = [0]*cap
    def _hash(self, key): return hash(key) % self.cap
    def _resize(self):
        old_k, old_v = self.keys, self.vals
        self.cap *= 2; self.size = 0
        self.keys = [None]*self.cap; self.vals = [None]*self.cap; self.dists = [0]*self.cap
        for k, v in zip(old_k, old_v):
            if k is not None: self.put(k, v)
    def put(self, key, val):
        if self.size >= self.cap * 0.7: self._resize()
        i = self._hash(key); dist = 0
        while True:
            if self.keys[i] is None:
                self.keys[i] = key; self.vals[i] = val; self.dists[i] = dist; self.size += 1; return
            if self.keys[i] == key:
                self.vals[i] = val; return
            if dist > self.dists[i]:  # Robin Hood
                key, self.keys[i] = self.keys[i], key
                val, self.vals[i] = self.vals[i], val
                dist, self.dists[i] = self.dists[i], dist
            i = (i + 1) % self.cap; dist += 1
    def get(self, key):
        i = self._hash(key)
        while self.keys[i] is not None:
            if self.keys[i] == key: return self.vals[i]
            i = (i + 1) % self.cap
        return None

if __name__ == "__main__":
    ht = HashTable()
    for i in range(1000): ht.put(f"key-{i}", i)
    assert all(ht.get(f"key-{i}") == i for i in range(1000))
    assert ht.get("nonexistent") is None
    ht.put("key-0", 999); assert ht.get("key-0") == 999
    print(f"Hash table: {ht.size} entries, cap={ht.cap}")
    print("All tests passed!")
