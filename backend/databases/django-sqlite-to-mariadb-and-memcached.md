# Move a Django app from SQLite and local cache to MariaDB and Memcached

For one Linux host running more than one worker. Replace `appdb`, `appuser` and paths with your own. Used in the Quiz (Mukhtabir) backend on Ubuntu with MariaDB 11.8.

[Databases](README.md)

## Why both move

- SQLite serializes writers, and `select_for_update()` does nothing on it, so extra workers bring `database is locked` errors and unprotected races.
- `LocMemCache` is per process: with N workers, rate limits are about N times looser and invalidation reaches only one worker.
- Check where the database file sits; a removable drive adds latency to every query.
- Memcached is enough if the cache holds only counters and re-derivable values. It loses everything on restart.

## Review before touching infrastructure

- Version or optimistic-lock fields that are bumped only in a service method, so admin and ORM writes leave them stale.
- N+1 queries on large result pages.
- Imports without size limits or atomicity.
- Middleware or throttles that skip `/admin/` or `GET`.
- Code that calls `sqlite3` directly: backup, restore, reset and bootstrap commands.
- Conditional unique constraints (see below).

## Server, database and Python packages

```bash
sudo apt install mariadb-server memcached pkg-config default-libmysqlclient-dev build-essential
sudo systemctl enable --now mariadb memcached
pip install mysqlclient pymemcache
python -c "import MySQLdb; print(MySQLdb.version_info)"
```

```sql
CREATE DATABASE appdb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'appuser'@'localhost' IDENTIFIED BY 'CHANGE_ME';
GRANT ALL PRIVILEGES ON appdb.* TO 'appuser'@'localhost';
FLUSH PRIVILEGES;
```

`utf8mb4_unicode_ci` is case-insensitive: unique names differing only in case become duplicates. Grant only this database. If the first login after a grant is refused, close the session and try again.

## Environment and settings

```ini
DB_NAME=appdb
DB_USER=appuser
DB_PASSWORD=CHANGE_ME
DB_HOST=localhost
DB_PORT=3306
CACHE_TYPE=MemcachedCache
MEMCACHED_LOCATION=127.0.0.1:11211
```

Remove the old SQLite variable and any SQLite `connection_created` PRAGMA hook.

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', 'appdb'),
        'USER': os.environ.get('DB_USER', 'appuser'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '3306'),
        'OPTIONS': {'charset': 'utf8mb4', 'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"},
    }
}

if os.environ.get('CACHE_TYPE') == 'MemcachedCache':
    CACHES = {'default': {
        'BACKEND': 'django.core.cache.backends.memcached.PyMemcacheCache',
        'LOCATION': os.environ.get('MEMCACHED_LOCATION', '127.0.0.1:11211'),
    }}
else:
    CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}
```

Strict mode rejects values MariaDB would otherwise truncate or coerce.

Check the cache, and flush it after a fresh bootstrap or permission change:

```bash
echo stats | nc -q1 127.0.0.1 11211 | head
echo flush_all | nc -q1 127.0.0.1 11211
```

## Code that knew about SQLite

**Backup and restore.** Branch on `connection.vendor` (`mysql` for MariaDB).

- Dump with `mysqldump --single-transaction` (consistent for InnoDB) and restore by piping into `mysql`. `DROP TABLE` statements in the dump avoid needing `DROP DATABASE`.
- Pass credentials in a mode-0600 temporary `--defaults-extra-file`, never `--password=` on the command line, and delete it afterwards.
- Call `connections.close_all()` before the dump and after a restore.
- Backup files are now `.sql`; update any filter by extension.
- Keep the path-traversal guard and the automatic pre-restore backup.

**Reset commands.** Drop the schema's tables with `FOREIGN_KEY_CHECKS` off, then on again; reset `AUTO_INCREMENT` where needed. Show the database name and host in the confirmation prompt.

## Conditional unique constraints are dropped

MariaDB and MySQL do not support `UniqueConstraint(..., condition=...)`. Django warns (`models.W036`) and creates nothing, so code relying on `IntegrityError` to stop duplicates stops working. A check-then-create still races: lock a parent row in the same transaction, or enforce it with a generated column and a normal unique index. Silence the warning only after that.

## Tuning

In `/etc/mysql/mariadb.conf.d/50-server.cnf`, under `[mariadbd]`, for a shared development machine:

```ini
innodb_buffer_pool_size        = 256M
innodb_flush_log_at_trx_commit = 2
```

`2` can lose about a second of commits on power loss; use `1` in production. Restart and confirm:

```bash
sudo systemctl restart mariadb
sudo mariadb -e "SHOW VARIABLES WHERE Variable_name IN ('innodb_buffer_pool_size','innodb_flush_log_at_trx_commit');"
```

## Before production

Replace development passwords, secret key, `DEBUG` and wildcard hosts; test a restore; exercise login, writes, concurrent finishes and rate limits with several workers.

Related: [SQLite to a server database](../../operations/data-and-reliability/sqlite-to-server-database.md).

*Generalized from a migration record dated 11 October 2026; not re-run.*
