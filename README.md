[![Live Demo](https://high-perf-cache-rust.vercel.app)](https://high-perf-cache-rust.vercel.app)

# High-Performance Concurrent Cache (Rust-Style Python)

## Overview
A thread-safe, high-performance concurrent cache implementation with TTL support, using fine-grained locking and eviction policies. Designed to mimic systems-level performance in a modular architecture.

## Features
- Thread-safe operations with DashMap
- TTL (Time-To-Live) support for automatic expiration
- High concurrency with lock-free reads
- gRPC interface for distributed access

## Architecture
- **Core**: Thread-safe hash map with Mutex/RWLock.
- **Policies**: LRU/LFU eviction logic.
- **Monitoring**: Performance metrics and structured logging.

## Usage
```rust
use high_perf_cache_rust::HighPerfCache;

let cache = HighPerfCache::new();
cache.put("key", "value");
cache.put_with_ttl("temp_key", "temp_value", 300); // 5 minutes TTL
```

## Roadmap
- [x] Phase 1: Basic thread-safe cache with LRU (Python prototype).
- [x] Phase 2: Rust implementation using `DashMap` for lock-free reads and fine-grained locking.
- [x] Phase 3: TTL support for cache entries.
- [ ] Phase 4: Implement distributed cache sharding.
- [ ] Phase 5: Persistence layer with Write-Ahead Logging (WAL).
- [ ] Phase 6: WASM bindings for edge computing deployment.