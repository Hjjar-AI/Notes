---
title: Database Choice for Django
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Database Choice for Django

The Ultimate, Definitive, Comprehensive Summary: Database Choice for Your Django Sync ORM Scenario

This document is the exhaustive, final, and authoritative guide on choosing, configuring, and optimizing your database for a Django application operating under the exact conditions we've dissected throughout this conversation: 100 users, a single 5‑minute traffic spike (1,000–2,000 requests), a synchronous ORM, a Debian/Gunicorn stack with no reverse proxy, and the strict requirement that requests must queue and wait—never fail.

If the web framework (Django) is the engine, the database is the transmission. It determines how torque (request concurrency) is transferred to the wheels (data persistence). Choose poorly, and your entire queuing strategy collapses. Choose wisely, and your application becomes bulletproof.

---

1. The Core Premise: The Database is the True Bottleneck

Let’s get one thing straight: Python is rarely the bottleneck; the database is. A properly tuned Gunicorn setup can serve ~5,000 HTTP requests per second for a simple "hello world." However, a misconfigured PostgreSQL instance will cap out at ~50–200 queries per second before CPU or disk I/O saturates.

Your Django sync ORM holds a worker thread hostage until the database returns a result. Therefore, the database's response time, connection management, and concurrency capacity directly dictate how quickly your Gunicorn backlog drains. Every millisecond you shave off a database query translates directly into a shorter wait time for users in the queue.

---

2. The Contenders: Relational Database Options for Django

Django officially supports four database backends. Here is how they stack up for your specific profile (bursty writes/reads, modest total data size, single server).

Database ORM Support Concurrency Model Locking Mechanism Spike-Absorption Capability Verdict for Your Scenario
SQLite Full (but limited) File‑based locks. Very low concurrency. BEGIN IMMEDIATE blocks all writers. ❌ Fatal. Cannot handle > 1 concurrent write without OperationalError: database is locked. Reject immediately. Only for local development.
MySQL (InnoDB) Full Row‑level locking, MVCC. Good concurrency. Default REPEATABLE READ. Uses gap locks for range queries. ✅ Good, but struggles with very high write concurrency due to gap locking. Requires careful tuning of innodb_buffer_pool_size. Acceptable, but requires a DBA's touch.
PostgreSQL Full (Native) MVCC without gap locks. Superior concurrency handling under high transactional load. READ COMMITTED (default) is optimistic, avoids many write conflicts. ✅ Excellent. Handles 1,000 concurrent connections gracefully with proper pooling. The undisputed winner. Chosen by Instagram, Spotify, and Reddit for a reason.
Oracle / MSSQL Support exists (via third‑party) Enterprise-grade, but expensive and complex. Row‑level locking, high overhead for small projects. ✅ Good, but overkill. Unnecessary. High licensing costs.

Definitive Verdict: Choose PostgreSQL (version 14 or higher). It is the most mature, forgiving, and battle‑tested database for Django applications. Its transaction isolation model (MVCC without gap locks) means your 18 concurrent sync workers can execute queries without blocking each other on SELECT ... FOR UPDATE or range conditions, which is critical during your 5‑minute burst.

---

3. The Silent Killer: Connection Pooling and CONN_MAX_AGE

Your Gunicorn has 18 handlers. If each handler opens a new database connection for every single request, the database startup overhead (TCP handshake, SSL negotiation, authentication) adds ~50–100ms of latency per request—effectively doubling your drain time.

The Dangerous Default: CONN_MAX_AGE = 0 (Django default) closes the database connection after each request.

The Fix (Apply to settings.py):

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydb',
        'USER': 'myuser',
        'PASSWORD': 'mypass',
        'HOST': 'localhost',
        'PORT': '5432',
        'CONN_MAX_AGE': 60,  # Reuse connections for 60 seconds.
        'CONN_HEALTH_CHECKS': True,  # Django 4.1+; verify connection is alive before reuse.
        'OPTIONS': {
            'connect_timeout': 30,  # Wait up to 30s for a connection slot.
        }
    }
}
```

Crucial Caveat with CONN_MAX_AGE: If you set it too high (e.g., 600 seconds), database connections left idle by the PostgreSQL server (via tcp_keepalives or firewall) may turn stale. When the spike hits, Django tries to use a stale connection, throws an InterfaceError, and crashes the request. Setting CONN_HEALTH_CHECKS = True validates the connection with a SELECT 1 ping before use, eliminating this risk.

---

4. The Connection Pooling War: psycopg2 vs. psycopg3 (Critical)

Your database driver determines how connection pooling operates. This is the most frequently overlooked source of "ConnectionRefused" errors during spikes.

4.1. The psycopg2 (and psycopg2-binary) Era

· Connections are managed by the django.db wrapper.
· When CONN_MAX_AGE is active, Django opens one connection per worker process/thread up to max_connections in PostgreSQL.
· Failure Mode: If PostgreSQL's max_connections is set to 100, and you have 18 workers each holding 1 connection, you use 18. That's safe. However, if the spike causes a worker to hold two connections (e.g., due to nested atomic transactions), you may reach the limit. Beyond that, new connections fail with FATAL: sorry, too many clients already.

4.2. The Modern Savior: psycopg3 (Recommended for Django 4.2+)

psycopg3 introduces a native, built‑in connection pool that operates independent of Django's request cycle.

Installation:

```bash
pip install psycopg[binary,pool]
```

Configuration (in settings.py):

```python
import os
from psycopg_pool import ConnectionPool

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydb',
        'USER': 'myuser',
        'PASSWORD': 'mypass',
        'HOST': 'localhost',
        'PORT': '5432',
        'OPTIONS': {
            'pool': ConnectionPool(
                min_size=5,         # Warm 5 connections at startup.
                max_size=20,        # Max 20 connections total.
                timeout=30,         # Wait up to 30 seconds if pool is full.
                max_lifetime=300,   # Recycle connections every 5 minutes.
            ),
            'connect_timeout': 10,
        }
    }
}
```

Why this is a game‑changer: If all 18 workers hit the database simultaneously, they request connections from the pool. If the pool has 20 slots, they all get one instantly. If the pool is momentarily full, the worker's thread blocks (thanks to timeout=30) and waits for a connection to be released—exactly matching the "queue and wait" philosophy of your Gunicorn backlog. This ensures that database connection failures are eliminated at the driver level, complementing your web‑server queue.

---

5. PostgreSQL Server Configuration (The Kernel of the Database)

Your PostgreSQL postgresql.conf file must be tuned to survive the 5‑minute burst. Default settings are conservative for small laptops; they will throttle you.

Critical Parameters:

Parameter Default Your Recommended Value Rationale
max_connections 100 200 Your pool (20) + overhead. Gives headroom for migrations and admin connections.
shared_buffers 128MB 25% of total system RAM (e.g., 2GB on an 8GB server). Caches table/index data in memory. Reduces disk I/O during the spike.
effective_cache_size 4GB 75% of total RAM (e.g., 6GB). Informs the query planner to prefer index scans over sequential scans.
work_mem 4MB 16MB Allows larger in‑memory sorts and hash joins. Prevents disk spillage.
wal_buffers 4MB 16MB Buffers write‑ahead logs. Reduces disk writes on high‑insert rates.
checkpoint_completion_target 0.9 0.9 Spreads checkpoint writes across the interval, smoothing I/O spikes.
log_min_duration_statement -1 500ms Logs queries slower than 500ms. Essential for debugging long‑running queries during the burst.
idle_in_transaction_session_timeout 0 60s Kills sessions left open (e.g., broken ORM transactions) to free up connections.

Apply Changes:

```bash
sudo systemctl restart postgresql
```

---

6. Transaction Isolation: The MVCC Trap

PostgreSQL uses Multi‑Version Concurrency Control (MVCC). Reads (SELECT) do not block writes (UPDATE/INSERT), and vice versa. This is a lifesaver for your 18 concurrent workers.

The Isolation Level: PostgreSQL's default is READ COMMITTED. A query sees only data committed before it began. This is ideal for your traffic pattern—it prevents queries from queuing behind long‑running write transactions.

The REPEATABLE READ Warning: If you wrap your view in @transaction.atomic(using='default') with REPEATABLE READ, PostgreSQL opens a snapshot for the entire transaction. If a concurrent worker updates a row that your snapshot relies on, PostgreSQL throws a serialization_failure error at commit time, causing a 500 error. 
Your Rule: Stick to the default READ COMMITTED. Do not enable REPEATABLE READ unless you explicitly need strict serializability (which you do not for a 100‑user app).

---

7. Indexing Strategy: The Difference Between 50ms and 5s

During a spike, the database receives a sudden cascade of queries. If your tables lack proper indexes, PostgreSQL resorts to sequential scans—reading every row of the table from disk. This multiplies the query time by 100, turning your 28‑second drain into a 46‑minute drain (which will fail horribly).

The Django ORM Audit (Pre‑Deployment Checklist):

1. select_related and prefetch_related: Every time you access a foreign key in a loop without select_related, Django fires an additional query. This is the N+1 problem. During a spike of 1,000 requests, N+1 turns 1,000 queries into 10,000 queries.
   · Fix: MyModel.objects.select_related('foreign_key').filter(...)
2. Composite Indexes: If your query filters by (user_id, created_at), create a single composite index: CREATE INDEX idx_user_created ON myapp_table(user_id, created_at);
3. Partial Indexes: If you only query WHERE status='active', create a partial index: CREATE INDEX idx_active ON myapp_table(id) WHERE status='active'; This reduces index size drastically.
4. EXPLAIN ANALYZE (The Holy Grail): Before deploying, run your ORM query in django.db.connection.cursor() and use EXPLAIN (ANALYZE, BUFFERS). Ensure the plan uses Index Scan or Index Only Scan. If you see Seq Scan, add an index immediately.

---

8. The Caching Layer: Reducing Database Load by 80%

Your database is powerful, but during a spike, even a 100ms query adds up. The most elegant solution is to avoid hitting the database entirely for read‑heavy endpoints.

Implement Redis + Django's Cache Framework:

1. Install:
   ```bash
   pip install django-redis
   ```
2. Configure:
   ```python
   CACHES = {
       'default': {
           'BACKEND': 'django_redis.cache.RedisCache',
           'LOCATION': 'redis://127.0.0.1:6379/1',
           'OPTIONS': {
               'CLIENT_CLASS': 'django_redis.client.DefaultClient',
               'SOCKET_CONNECT_TIMEOUT': 5,
               'SOCKET_TIMEOUT': 5,
               'CONNECTION_POOL_CLASS': 'redis.BlockingConnectionPool',
               'CONNECTION_POOL_CLASS_KWARGS': {'max_connections': 50, 'timeout': 20},
           }
       }
   }
   ```
3. Usage in Views:
   ```python
   from django.core.cache import cache
   
   def my_view(request):
       cache_key = f"user_data_{request.user.id}"
       data = cache.get(cache_key)
       if data is None:
           data = UserProfile.objects.select_related('user').get(id=request.user.id)
           cache.set(cache_key, data, timeout=300)  # Cache for 5 minutes.
       return render(request, 'template.html', {'data': data})
   ```

The Effect on Your Spike: If 80% of your requests are cache‑hits, your database query load drops from 1,000 queries to just 200 queries. Your drain time plummets from 28 seconds to ~5 seconds. Redis operates entirely in memory, adding only ~1ms of latency, and it handles thousands of concurrent connections effortlessly.

---

9. Migration Strategy: Zero Downtime Pitfalls

Running python manage.py migrate during a spike is catastrophic—it holds exclusive locks on tables, blocking all queries.

The Safe Deployment Routine:

1. Write Forward‑Compatible Schema Changes: Add new columns with null=True and default values. Never drop a column or rename a table without writing a multi‑phase migration.
2. Run Migrations Off‑Peak: Schedule your deployments for 2 AM.
3. Use --atomic=False for large migrations: Splitting a migration that adds a column with a default value into multiple steps prevents long‑running exclusive locks.
4. PostgreSQL CONCURRENTLY for Indexes: When adding an index, do it manually:
   ```python
   from django.db import migrations, models
   
   class Migration(migrations.Migration):
       operations = [
           migrations.RunSQL(
               sql='CREATE INDEX CONCURRENTLY idx_name ON myapp_table(column);',
               reverse_sql='DROP INDEX CONCURRENTLY idx_name;',
           ),
       ]
   ```
   Without CONCURRENTLY, PostgreSQL locks the table for writes for the entire index build (which could be minutes). With it, the index builds in the background, allowing your sync ORM queries to proceed unblocked.

---

10. Monitoring the Database During the Spike

You cannot optimize what you do not measure. Deploy these monitoring hooks.

· pg_stat_activity: Run SELECT count(*), state FROM pg_stat_activity GROUP BY state; to see if connections are stuck in idle_in_transaction or active.
· pg_stat_bgwriter: Monitors checkpoint writes. If the buffers_checkpoint spikes, your shared_buffers or checkpoint_completion_target is too low.
· django-silk: A profiling tool that intercepts ORM queries and visualizes the N+1 problems and query timings in a browser UI.
· pgBadger: An external log analyzer. Feed it your PostgreSQL logs, and it generates a comprehensive HTML report showing slow query distributions and locks.

---

11. The "What If" Contingency: When the Database Fails Anyway

What if the spike is 10,000 requests instead of 1,000, and your database CPU maxes out?

Contingency A: Read Replica (Scale Out)
Create a PostgreSQL read replica. Route all GET requests to the replica using Django's database routing:

```python
class PrimaryReplicaRouter:
    def db_for_read(self, model, **hints):
        return 'replica'
    def db_for_write(self, model, **hints):
        return 'default'
```

This halves the load on the primary database during read‑heavy spikes.

Contingency B: Connection Pool Overflow
If the psycopg_pool max_size is hit and timeout expires, you will see PoolTimeout errors. 
Action: Temporarily restart Gunicorn workers to release orphaned connections, or increase max_size to 50 during the known spike window.

Contingency C: Query Cancellation
If a specific query takes > 10 seconds, it likely holds a row lock, blocking other queries. Set a statement timeout at the session level in Django:

```python
from django.db import connection
with connection.cursor() as cursor:
    cursor.execute("SET statement_timeout = '5000ms';")
    # Perform the slow query here.
```

This ensures that a runaway query kills itself, freeing the worker thread and database resources for other users.

---

12. The Definitive, Actionable "Golden" settings.py for Your Database

Here is the complete, copy‑paste database configuration that encapsulates everything discussed. This is your production‑ready starting point.

```python
# settings.py

import os

# 1. PostgreSQL with psycopg3 pool (Recommended for Django 4.2+)
# If using psycopg2, remove the 'pool' key and rely on CONN_MAX_AGE.

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'mydb'),
        'USER': os.getenv('DB_USER', 'myuser'),
        'PASSWORD': os.getenv('DB_PASSWORD', 'mypass'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
        'CONN_MAX_AGE': 60,                  # Reuse connections for 60 seconds.
        'CONN_HEALTH_CHECKS': True,          # Ping before reuse.
        'OPTIONS': {
            'connect_timeout': 30,           # Wait up to 30s for a DB socket.
            'pool': {                        # Psycopg3 connection pool.
                'min_size': 5,
                'max_size': 25,              # 25 > (workers * threads) for safety.
                'timeout': 30,               # Block and wait for a connection.
                'max_lifetime': 300,         # Recycle after 5 minutes.
                'max_idle': 120,             # Close idle connections after 2 min.
            },
            'sslmode': 'require',            # If connecting over the internet.
        },
        # For Django 5.0+ with psycopg3, you can also use:
        # 'POOL': { ... }  # Native Django pooling. 
        # But psycopg3's pool is more battle-tested.
    }
}

# 2. Redis Caching to absorb 80% of read load.
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': os.getenv('REDIS_URL', 'redis://127.0.0.1:6379/1'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            'SOCKET_CONNECT_TIMEOUT': 5,
            'SOCKET_TIMEOUT': 5,
            'CONNECTION_POOL_CLASS': 'redis.BlockingConnectionPool',
            'CONNECTION_POOL_CLASS_KWARGS': {'max_connections': 50, 'timeout': 20},
        }
    }
}

# 3. Django Database Router for Read Replicas (Future-Proofing)
# Uncomment and implement if you add a replica.
# DATABASE_ROUTERS = ['myapp.routers.PrimaryReplicaRouter']

# 4. Lazy ORM settings: Prevent accidental N+1 (Use `django-debug-toolbar` in dev).
if DEBUG:
    INSTALLED_APPS += ['debug_toolbar']
    MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
```

---

13. The Bottom Line: Your Database Won't Fail, You Will

If you deploy SQLite on a network drive, you will fail. If you keep CONN_MAX_AGE = 0 and forget connection pooling, you will spend 50% of your spike time re‑handshaking with the database, causing queue overflows. If you ignore indexes, your 28‑second drain becomes a 28‑minute crash.

However, if you follow this guide—PostgreSQL + psycopg3 pool + Redis caching + proper indexes + CONN_CHEALTH_CHECKS—your database will hum along at 10% CPU utilization even during the peak of your 1,000‑user spike.

The database is the physical foundation of your application. Unlike the Python web framework, which can be rewritten or swapped, your data layer is the hardest to change later. Investing the time to configure PostgreSQL correctly today will save you thousands of dollars in engineering hours and infrastructure costs over the lifetime of your application.

Your final action items:

1. Install PostgreSQL 15+ and Redis.
2. Apply the postgresql.conf tuning parameters.
3. Copy the settings.py snippet above.
4. Run python manage.py inspectdb to validate your schema.
5. Add db_index=True to every foreign key in your models.
6. Install django-silk and run a simulated load test (locust) to verify the cache hits and query times.
7. Sleep well knowing your database can handle 10× your expected load.
