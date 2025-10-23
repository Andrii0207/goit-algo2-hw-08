import random
import time
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int = 1000):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

def range_sum_no_cache(array, left, right):
    return sum(array[left:right + 1])

def update_no_cache(array, index, value):
    array[index] = value

def range_sum_with_cache(array, left, right, cache):
    key = (left, right)
    result = cache.get(key)
    if result == -1:
        result = sum(array[left:right + 1])
        cache.put(key, result)
    return result

def update_with_cache(array, index, value, cache):
    array[index] = value
    keys_to_delete = [k for k in cache.cache.keys() if k[0] <= index <= k[1]]
    for k in keys_to_delete:
        del cache.cache[k]

def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:
            if random.random() < p_hot:
                left, right = random.choice(hot)
            else:
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))
    return queries

def main():
    N = 100_000
    Q = 50_000
    array = [random.randint(1, 100) for _ in range(N)]
    queries = make_queries(N, Q)

    arr_no_cache = array[:]
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            _, l, r = query
            range_sum_no_cache(arr_no_cache, l, r)
        else:
            _, idx, val = query
            update_no_cache(arr_no_cache, idx, val)
    no_cache_time = time.time() - start

    arr_with_cache = array[:]
    cache = LRUCache(capacity=1000)
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            _, l, r = query
            range_sum_with_cache(arr_with_cache, l, r, cache)
        else:
            _, idx, val = query
            update_with_cache(arr_with_cache, idx, val, cache)
    cache_time = time.time() - start

    acceleration = no_cache_time / cache_time if cache_time > 0 else 0
    print(f"Без кешу : {no_cache_time:6.2f} c")
    print(f"LRU-кеш  : {cache_time:6.2f} c  (прискорення ×{acceleration:.2f})")

if __name__ == "__main__":
    main()
