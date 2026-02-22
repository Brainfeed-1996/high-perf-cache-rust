use dashmap::DashMap;
use std::sync::Arc;

pub struct HighPerfCache<K, V> 
where 
    K: std::hash::Hash + Eq + Send + Sync + 'static,
    V: Send + Sync + 'static
{
    store: DashMap<K, V>,
}

impl<K, V> HighPerfCache<K, V>
where 
    K: std::hash::Hash + Eq + Send + Sync + 'static,
    V: Send + Sync + 'static
{
    pub fn new() -> Self {
        Self {
            store: DashMap::new(),
        }
    }

    pub fn get(&self, key: &K) -> Option<V> 
    where V: Clone 
    {
        self.store.get(key).map(|v| v.value().clone())
    }

    pub fn put(&self, key: K, value: V) {
        self.store.insert(key, value);
    }
}
