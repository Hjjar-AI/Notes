---
title: Django Caching
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Django Caching

## Contents

- [1. Introduction to Caching](#note-section-1)
- [2. Cache Backends Overview](#note-section-2)
- [3. Django Cache Configuration](#note-section-3)
- [4. Using the Cache in Django](#note-section-4)
- [5. Cache Invalidation Strategies](#note-section-5)
- [6. Switching Between Backends](#note-section-6)
- [7. Best Practices](#note-section-7)
- [8. Recommendations for Your Project](#note-section-8)
- [9. Common Pitfalls](#note-section-9)
- [Summary](#note-section-10)


Caching is a technique to store frequently accessed data in memory to reduce database load and improve response times. In web applications, caching can dramatically increase performance and scalability.

This guide covers the essentials of caching for your Django project, including backend selection, configuration, usage, invalidation strategies, and best practices.

---

<a id="note-section-1"></a>

## 1. Introduction to Caching

In a typical Django request, the application may perform multiple database queries. These queries are relatively slow because they involve disk I/O. Caching stores the results of expensive operations (e.g., database queries, template rendering) in memory, so subsequent requests can retrieve the data much faster.

Even if your database schema is stable (“final”), the data changes over time. Caching helps manage that dynamic data more efficiently.

---

<a id="note-section-2"></a>

## 2. Cache Backends Overview

Django supports several cache backends out of the box. Each has its own strengths and use cases.

| Backend          | Description                                                                 | Use Case                                                                 |
|------------------|-----------------------------------------------------------------------------|--------------------------------------------------------------------------|
| **Memcached**    | High-performance, distributed memory object caching system.                 | Production with multiple processes/servers; simple key-value caching.    |
| **Redis/Valkey** | In-memory data structure store with persistence, replication, and rich types. | Production when you need advanced features (tags, pub/sub, persistent data). |
| **LocMemCache**  | Local memory cache; per-process, not shared.                                | Development, testing, or single-process environments.                   |
| **DatabaseCache**| Cache stored in your database.                                              | When no dedicated cache server is available; slower but shared.         |
| **FileBasedCache**| Stores cache data as files.                                                | Shared file system; slower than memory caches but persistent.           |
| **DummyCache**   | Does nothing; used for development/testing without caching.                | To disable caching entirely.                                             |

### Memcached
- Extremely fast for simple get/set operations.
- No persistence; data lost on restart.
- No built-in replication; requires client-side sharding.
- Ideal for read-heavy workloads where data can be regenerated.

### Redis/Valkey
- Supports many data types (strings, lists, sets, sorted sets, hashes, streams).
- Optional persistence (RDB snapshots, AOF).
- Built-in replication, clustering, and high availability.
- Slightly slower than Memcached for plain key-value, but still sub-millisecond.
- The de facto standard for advanced caching and queuing.

### LocMemCache
- Fast, simple, no external dependencies.
- Not shared between processes; each process has its own cache.
- Data lost when process restarts.
- Best for development or single-worker deployment.

### DatabaseCache / FileBasedCache
- Slower but can be shared across processes.
- Useful when you cannot install a dedicated cache server but still need shared caching.

---

<a id="note-section-3"></a>

## 3. Django Cache Configuration

The cache is configured in `settings.py` using the `CACHES` dictionary. Here’s an example for each backend.

### Memcached (PyMemcacheCache)

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.memcached.PyMemcacheCache',
        'LOCATION': '127.0.0.1:11211',
    }
}
```

### Redis/Valkey

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### LocMemCache

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
```

### DatabaseCache

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.db.DatabaseCache',
        'LOCATION': 'my_cache_table',
    }
}
```

### FileBasedCache

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': '/var/tmp/django_cache',
    }
}
```

---

<a id="note-section-4"></a>

## 4. Using the Cache in Django

Django provides several ways to use the cache.

### Low-Level API

You can use the cache directly in your views or services:

```python
from django.core.cache import cache

# Set a value (with optional timeout in seconds)
cache.set('my_key', 'my_value', timeout=60)

# Get a value
value = cache.get('my_key')

# Delete a key
cache.delete('my_key')
```

### Per-View Caching

Decorate a view to cache its entire output:

```python
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)  # cache for 15 minutes
def my_view(request):
    ...
```

### Template Fragment Caching

Cache parts of a template:

```django
{% load cache %}
{% cache 500 sidebar %}
    ... sidebar content ...
{% endcache %}
```

### Using Cache in Your Services

For complex queries, you can cache the result in your service layer. For example:

```python
def get_patient_list(user):
    cache_key = f"patient_list_{user.id}"
    patients = cache.get(cache_key)
    if patients is None:
        patients = Patient.objects.filter(doctor=user)
        cache.set(cache_key, patients, timeout=300)
    return patients
```

---

<a id="note-section-5"></a>

## 5. Cache Invalidation Strategies

One of the hardest parts of caching is knowing when to invalidate (remove or update) cached data. Stale data can lead to bugs.

### Pattern Deletion (`delete_pattern`)

Django provides `cache.delete_pattern('prefix*')`. However, **not all backends support it**. Memcached does not natively support wildcard deletion, so it often raises `NotImplementedError` or requires inefficient scanning. Redis supports it via `SCAN`.

**Problems with pattern deletion:**
- Inefficient on large key sets.
- Not atomic (keys can be created during deletion).
- Not supported by all backends.

### Cache Versioning (Recommended)

Instead of deleting keys by pattern, you **version** a group of keys. When data changes, you increment the version, making old keys unreachable (they eventually expire).

#### How it works:
- Define a group name (e.g., `dashboard`).
- Store a version number for that group (e.g., `group_version_dashboard`).
- When setting a cache key in that group, include the current version in the key.
- To invalidate all keys in the group, increment the version number.

#### Implementation (already provided in your project):

```python
# core/cache_utils.py
from django.core.cache import cache

def invalidate_group(group_name: str):
    version_key = f"group_version_{group_name}"
    current = cache.get(version_key, 1)
    cache.set(version_key, current + 1, timeout=None)

def get_group_version(group_name: str) -> int:
    version_key = f"group_version_{group_name}"
    return cache.get(version_key, 1)

def set_grouped_key(group_name: str, key: str, value, timeout=None):
    version = get_group_version(group_name)
    full_key = f"{group_name}:v{version}:{key}"
    cache.set(full_key, value, timeout)

def get_grouped_key(group_name: str, key: str, default=None):
    version = get_group_version(group_name)
    full_key = f"{group_name}:v{version}:{key}"
    return cache.get(full_key, default)
```

#### Using versioning in signals:

```python
from core.cache_utils import invalidate_group

@receiver(post_save, sender=Patient)
def clear_patient_cache(sender, instance, **kwargs):
    invalidate_group('dashboard')
    invalidate_group('reports')
    invalidate_group('context_patients')
```

#### Setting cached data:

```python
from core.cache_utils import set_grouped_key, get_grouped_key

# Store data
set_grouped_key('dashboard', 'summary', data, timeout=300)

# Retrieve data
data = get_grouped_key('dashboard', 'summary')
```

**Advantages:**
- Works with all backends (Memcached, Redis, LocMem, etc.).
- Efficient: only increments a counter.
- No need to scan or delete keys.
- Old keys simply expire (set a TTL on them).

### Tagging (Third-Party)

Libraries like **django-cacheops** or **django-cachetag** allow you to tag cache entries and invalidate by tag. This is more convenient but often relies on Redis sets.

**Example (django-cacheops):**

```python
from cacheops import cached_as, invalidate_model

@cached_as(Patient, timeout=60)
def get_patient_list():
    return Patient.objects.all()

# Automatically invalidates when Patient model changes
invalidate_model(Patient)
```

### Time-Based Expiration (TTL)

For data that can tolerate slight staleness, set a short TTL so it automatically refreshes. This is the simplest but less precise.

```python
cache.set('some_key', value, timeout=60)  # expires after 60 seconds
```

---

<a id="note-section-6"></a>

## 6. Switching Between Backends

Switching cache backends in Django is just a matter of changing the `CACHES` setting. As long as you use only the standard cache API (`get`, `set`, `delete`, `incr_version`), your code will work unchanged.

Example: from Memcached to LocMemCache for development:

```python
# settings.py (development)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
```

And back to Memcached for production:

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.memcached.PyMemcacheCache',
        'LOCATION': '127.0.0.1:11211',
    }
}
```

**No code changes** needed if you used the versioning approach or direct `cache.get/set`. Pattern deletion (`delete_pattern`) may break when switching to Memcached, so versioning is safer.

---

<a id="note-section-7"></a>

## 7. Best Practices

- **Cache only what is expensive and frequently accessed.** Avoid caching simple queries or rarely used data.
- **Set appropriate TTLs.** Too long → stale data; too short → low cache hit rate.
- **Use versioning or tagging for invalidation** instead of pattern deletion.
- **In production, use a shared cache** (Memcached or Redis/Valkey) so all processes share the same data.
- **Never cache sensitive data** unless you're sure it's safe (e.g., patient medical records). Ensure cache access controls are in place.
- **Monitor cache performance** (hit rate, memory usage). Redis/Valkey provide built-in monitoring tools.
- **Avoid caching querysets directly.** Serialize the data (e.g., list of dicts) to avoid stale model instances and pickling issues.
- **Use `select_related` and `prefetch_related`** in your querysets *before* caching, to avoid N+1 queries when the cached data is later used.
- **Cache in the service layer** rather than in views, to keep business logic and caching together.
- **Invalidate cache in signals** (as you already do) or explicitly in service methods after data changes.

---

<a id="note-section-8"></a>

## 8. Recommendations for Your Project

Given that you are using **SQLite** (with WAL mode) and are considering **Memcached**:

### Should you use Memcached or Redis/Valkey?

- **Memcached** is simpler and slightly faster for basic key-value caching. It's perfect if you only need to store strings/objects and do pattern‑free invalidation via versioning.
- **Redis/Valkey** is more versatile (tags, persistence, pub/sub). If you foresee needing advanced features or high availability, choose Valkey/Redis.

For your current needs (caching patient lists, dashboard stats, settings), **Memcached with versioning** is a solid, low-overhead choice. It works well with SQLite in read-heavy scenarios.

### SQLite and Caching

SQLite is not designed for high concurrency. Caching reads reduces the number of queries hitting SQLite, improving performance and avoiding lock errors. However, if you expect many concurrent writes, consider migrating to PostgreSQL/MySQL later.

### Cache Configuration Recommendation

- **Development:** LocMemCache (single process).
- **Production:** Memcached (or Redis/Valkey if you prefer).

Keep the versioning utilities in `core/cache_utils.py`; they work with any backend and simplify invalidation.

---

<a id="note-section-9"></a>

## 9. Common Pitfalls

1. **Stale data** – Always invalidate cache when the underlying data changes. Signals are a good place.
2. **Cache key collisions** – Include user ID, group name, and version in keys.
3. **Over-caching** – Don’t cache everything; prioritize the most expensive queries.
4. **Memory overflow** – Set `MAX_ENTRIES` and eviction policies (Memcached uses LRU; Redis/Valkey can be configured).
5. **N+1 queries** – Ensure your cached data is complete and doesn’t trigger extra DB calls when accessed (use `select_related`/`prefetch_related` before caching).
6. **Security** – Don’t cache patient data unless access controls are considered; cache only aggregate data or use per‑user keys.

---

<a id="note-section-10"></a>

## Summary

Caching is a powerful way to boost performance. By choosing the right backend and implementing a robust invalidation strategy (like versioning), you can significantly improve your Django application’s scalability while keeping the code maintainable. The versioning approach you’ve already adopted is excellent and works across all backends.

Remember: cache is not a silver bullet for database write performance; for write-heavy workloads, consider a more robust database system. For now, Memcached + SQLite with versioning will serve you well.
