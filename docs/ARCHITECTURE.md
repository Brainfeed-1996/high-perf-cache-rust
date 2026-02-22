# Architecture - High-Performance Concurrent Cache

## Threading Model
The cache uses fine-grained locking to allow high throughput in multi-threaded environments.

```mermaid
graph LR
    P1[Producer 1] --> Lock{RLock}
    P2[Producer 2] --> Lock
    Lock --> Map[Ordered Dict]
    Map --> Evict[LRU Eviction Policy]
    Evict --> Stats[Metrics Collector]
```

## Features
- **Concurrency**: Python `threading.RLock` ensures atomicity for compound operations.
- **Eviction**: Least Recently Used (LRU) policy keeps the memory footprint stable.
- **Observability**: Real-time hits/misses tracking via JSON logs.
