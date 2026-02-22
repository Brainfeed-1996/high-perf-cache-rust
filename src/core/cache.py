import threading
import time
import json
import logging
from collections import OrderedDict

logging.basicConfig(level=logging.INFO, format='{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}')
logger = logging.getLogger("ConcurrentCache")

class ConcurrentCache:
    def __init__(self, capacity: int = 1000):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.lock = threading.RLock()
        self.stats = {"hits": 0, "misses": 0, "evictions": 0}

    def get(self, key):
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
                self.stats["hits"] += 1
                return self.cache[key]
            self.stats["misses"] += 1
            return None

    def put(self, key, value):
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
            self.cache[key] = value
            if len(self.cache) > self.capacity:
                self._evict()

    def _evict(self):
        # LRU Eviction
        item = self.cache.popitem(last=False)
        self.stats["evictions"] += 1
        logger.info(f"Evicted key: {item[0]}")

    def get_stats(self):
        with self.lock:
            return self.stats.copy()
