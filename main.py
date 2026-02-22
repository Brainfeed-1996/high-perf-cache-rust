from src.core.cache import ConcurrentCache
import threading

def worker(cache, id):
    for i in range(50):
        cache.put(f"key_{i}", f"value_{i}_from_{id}")
        cache.get(f"key_{i-1}")

def main():
    cache = ConcurrentCache(capacity=20)
    threads = []
    
    for i in range(5):
        t = threading.Thread(target=worker, args=(cache, i))
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
        
    print(f"Final Stats: {cache.get_stats()}")

if __name__ == "__main__":
    main()
