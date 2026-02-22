import pytest
import time
from src.core.cache import ConcurrentCache

def test_cache_put_get():
    cache = ConcurrentCache(capacity=2)
    cache.put("a", 1)
    assert cache.get("a") == 1

def test_cache_eviction():
    cache = ConcurrentCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3) # Should evict "a"
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3

def test_cache_lru_behavior():
    cache = ConcurrentCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a") # Access "a", making "b" the least recently used
    cache.put("c", 3) # Should evict "b"
    assert cache.get("b") is None
    assert cache.get("a") == 1

def test_cache_concurrency():
    import threading
    cache = ConcurrentCache(capacity=100)
    
    def worker():
        for i in range(50):
            cache.put(f"key_{i}", i)
            cache.get(f"key_{i}")

    threads = [threading.Thread(target=worker) for _ in range(10)]
    for t in threads: t.start()
    for t in threads: t.join()
    
    stats = cache.get_stats()
    assert stats["hits"] + stats["misses"] > 0
