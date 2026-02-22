use criterion::{black_box, criterion_group, criterion_main, Criterion};
use high_perf_cache_rust::HighPerfCache;
use std::sync::Arc;
use std::thread;

fn bench_cache_concurrent_writes(c: &mut Criterion) {
    let cache = Arc::new(HighPerfCache::new());
    
    c.bench_function("concurrent_writes", |b| {
        b.iter(|| {
            let mut threads = vec![];
            for i in 0..10 {
                let cache_ref = Arc::clone(&cache);
                threads.push(thread::spawn(move || {
                    for j in 0..100 {
                        cache_ref.put(format!("{}-{}", i, j), j);
                    }
                }));
            }
            for t in threads {
                t.join().unwrap();
            }
        })
    });
}

criterion_group!(benches, bench_cache_concurrent_writes);
criterion_main!(benches);
