---
title: Quiz Application — MariaDB + Memcached Migration G
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Quiz Application — MariaDB + Memcached Migration Guide

**Complete record of every decision, command, edit, and verification step performed.**

This document is the single source of truth for the current state of the backend infrastructure. If you come back to this project in six months and wonder "why is it set up this way," start here.

---

## Table of Contents

1. [Starting Point](#1-starting-point)
2. [Why MariaDB + Memcached](#2-why-mariadb--memcached)
3. [Pre-Flight Review Findings](#3-pre-flight-review-findings)
4. [MariaDB Installation](#4-mariadb-installation)
5. [Database and User Creation](#5-database-and-user-creation)
6. [Python Package Installation](#6-python-package-installation)
7. [Memcached Setup](#7-memcached-setup)
8. [Environment File Changes](#8-environment-file-changes)
9. [Django Settings Changes](#9-django-settings-changes)
10. [BackupService Rewrite](#10-backupservice-rewrite)
11. [Bootstrap Command Rewrite](#11-bootstrap-command-rewrite)
12. [First Bootstrap Run](#12-first-bootstrap-run)
13. [MariaDB Tuning](#13-mariadb-tuning)
14. [Verification Commands](#14-verification-commands)
15. [Known Issues and Caveats](#15-known-issues-and-caveats)
16. [What's Left Before Production](#16-whats-left-before-production)
17. [Reset Procedures](#17-reset-procedures)
18. [Quick Reference](#18-quick-reference)

---

## 1. Starting Point

The Quiz application began as a Django REST backend with:

- **Database:** SQLite, `./data/questions.db` (relative to `backend/`)
- **Cache:** `LocMemCache` (per-process, in-memory)
- **Deployment target:** Single machine, `runserver` or a single-worker gunicorn
- **Storage location:** `/run/media/mhmmd-ali/MyFiles/IT Projects/Quiz/` — a **removable drive mount**

The application is a psychiatry exam platform with:

- A capability-based permission system (roles: `member`, `moderator`, `admin`)
- Question authoring, verification, and tagging
- Regular exams, study mode, and master exams (scheduled, invitation-only)
- Clinical case chains (multiple questions sharing a vignette)
- Spaced repetition (SM-2 algorithm)
- Group leaderboards, study planning, analytics
- Full audit logging for privileged actions

Every subsystem was working against SQLite, but three things made that unsustainable:

1. **Multi-worker deployment was impossible.** SQLite serializes writes at the file level. Any gunicorn config with more than one worker causes `database is locked` errors under load.
2. **The `LocMemCache` cache was per-process.** With N workers, every rate limit was effectively N× higher, and every capability cache invalidation only hit one worker.
3. **The database file sat on a removable drive.** Every query was a read/write against `/run/media/...`, with all the latency that implies.

---

## 2. Why MariaDB + Memcached

Two independent subsystems. Both had to change.

### Database: SQLite → MariaDB

| Concern | SQLite | MariaDB |
|---|---|---|
| Concurrent writes | Serialized at file level | Row-level locking on InnoDB |
| `select_for_update()` | **No-op** (documented in `exam_service.py`) | Real row locks |
| Multi-worker gunicorn | Broken under load | Native support |
| Crash recovery | File-level | Transactional redo log |
| Location | `/run/media/...` | `/var/lib/mysql` (system disk) |

MariaDB was chosen over PostgreSQL/MySQL because:

- It's the Ubuntu default — one `apt install` away, no third-party repo
- It has a mature Python driver (`mysqlclient`) that Django supports natively
- MariaDB-specific syntax in the codebase is minimal — mostly standard SQL
- It supports JSON columns, partial indexes, and the features the app actually uses

### Cache: LocMemCache → Memcached

`LocMemCache` is a **process-local dictionary**. With one gunicorn worker, everything works. With four, four separate caches exist, and:

- Rate limits become per-worker (attacker gets 4× the limit)
- Role capability cache invalidations only hit the worker that handled the update
- Per-user capability memoization is unaffected (that's on the User instance, per-request)

Memcached was chosen over Redis because:

- It's the simplest shared cache available — one package, one daemon, no persistence to configure
- The application doesn't use any Redis-specific features (no pub/sub, no Lua scripting, no sorted sets)
- Memory footprint is tiny — the entire cache is a few dozen keys
- It's already installed on most Ubuntu systems by default

The tradeoff: memcached is **not durable**. A restart wipes it. That's fine — every entry is either a rate-limit counter (which is fine to reset) or a capability cache (which re-resolves from the DB on next request).

---

## 3. Pre-Flight Review Findings

Before touching infrastructure, a full review of the codebase surfaced these issues. They are recorded here so they aren't forgotten:

### Blockers

1. **`Question.version` doesn't bump on `.save()`.** Only `QuestionService.update_question` bumps it manually. Django admin edits, direct ORM writes, and bulk operations leave the version stale. Optimistic locking silently fails on non-service paths.

2. **`ExamService.grade_exam` has an N+1.** `Question.objects.select_related('case')` doesn't include `category`, but the result payload reads `q.category.name` and `q.category.color`. For a 200-question exam, that's up to 200 extra queries on the finish path.

3. **`_apply_image` on state import has no size bound.** `MAX_EXPORT_IMAGE_BYTES` is enforced on export only. On import, a crafted base64 blob is decoded into memory with no size check.

4. **`MustChangePasswordMiddleware` skips `/admin/`.** The middleware returns early for non-`/api/` paths. A freshly-seeded admin with `must_change_password=True` can use Django admin without ever changing the password.

5. **`case_order` is silently dropped in both draft endpoints.** `MasterExamDraftCreateSerializer` declares it, `MasterExamService.add_draft` doesn't pass it through, and `MasterExamDraftDetailView.put` writes fields explicitly and ignores it.

6. **`AdminUserListView.get_throttles` disables throttling on GET.** Returning `[]` overrides `DEFAULT_THROTTLE_CLASSES` entirely. The user list endpoint is unthrottled.

### Non-blockers

- `import_file` chunked writes are not atomic (partial import on failure with an error response)
- `get_difficulty_stats` averages ratios instead of computing `sum(correct)/sum(answered)`
- `AuthorReputationService.refresh_all` is 2N queries (one per non-admin user)
- `resolve_audience` in `MasterExamService` is heavier than it needs to be
- Formatting glitch in `config/urls.py` (`include` calls on the same line)
- `apps/questions/utils.py` has dead FTS5 helpers that reference a mismatched schema
- `_read_image_as_ready_base64` is defined as a thin alias at module bottom
- `RoleCapabilities.role` has no validator on the model
- `Blueprint.weights` property is documented as superseded but still called

### Good patterns already in place

- Session finish idempotency (`select_for_update` + `is_active=False` before delete)
- `MasterExamAttemptService.finish` narrows `IntegrityError` handling correctly
- Path-traversal guards in `restore_backup`
- Formula-injection neutralization in XLSX/CSV export
- `log_privileged_action` never lets audit failures break the request
- Password re-auth on every destructive admin op
- CAS via `filter(pk=…, version=expected_version).update(…)`
- Capability model with three-state overrides

---

## 4. MariaDB Installation

### Ubuntu Package Install

```bash
sudo apt install mariadb-server
```

This installs:

- `mariadb-server-core` — the server daemon
- `mariadb-client` — the `mariadb` CLI
- `mariadb-common` — shared config
- `galera-4` — clustering (unused, but pulled in as a dependency)
- Perl dependencies (`libdbi-perl`, `libhtml-template-perl`)
- Compression plugins (`mariadb-plugin-provider-*`)

The service starts automatically:

```
Created symlink '/etc/systemd/system/multi-user.target.wants/mariadb.service'
  → '/usr/lib/systemd/system/mariadb.service'.
```

Verify:

```bash
sudo systemctl status mariadb
```

Should show `active (running)`.

### Version

```
Server version: 11.8.6-MariaDB-5ubuntu0.1 from Ubuntu
```

Ubuntu 26.04 ("resolute") ships MariaDB 11.8.

### Root Access on Linux

Since MariaDB 10.4, the `root@localhost` account uses the `unix_socket` authentication plugin. That means:

- `sudo mariadb` works (you have sudo, so you're accepted as root)
- `mariadb` alone fails with `ERROR 1698 (28000): Access denied for user '<you>'@'localhost'`

This is not a bug. It's the intended design — root access is tied to OS-level root privilege, not a password.

---

## 5. Database and User Creation

### Create the Database

```bash
sudo mariadb
```

```sql
CREATE DATABASE quiz
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

**Collation choice matters:**

- `utf8mb4` is the only character set that correctly handles 4-byte UTF-8 (emoji, some CJK). MariaDB 11.8 defaults to it.
- `utf8mb4_unicode_ci` is **case-insensitive**. This means `Tag(name='CBT')` and `Tag(name='cbt')` are the same row. For tags, categories, and questions this is almost certainly what you want.
- If you need case-sensitive usernames, that specific column must be overridden to `utf8mb4_bin` in a migration.

Verify:

```sql
SHOW CREATE DATABASE quiz;
```

Expected output:

```
CREATE DATABASE `quiz` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci */
```

### Create the Application User

```sql
CREATE USER 'quiz'@'localhost' IDENTIFIED BY 'change-me';
GRANT ALL PRIVILEGES ON quiz.* TO 'quiz'@'localhost';
FLUSH PRIVILEGES;
```

**Host matching:** `'quiz'@'localhost'` covers both socket connections (from `mariadb -u quiz`) and TCP connections to `127.0.0.1`. MariaDB reverse-resolves `127.0.0.1` to `localhost` by default (see `skip-name-resolve` in `50-server.cnf`, which is commented out). So one account covers both paths.

**Grant scope:** `ON quiz.*` means the `quiz` user can only touch the `quiz` database. This is correct — the app has no business touching `mysql`, `information_schema`, or any other database.

**Why `change-me`:** This is a development credential. It should be changed before any non-loopback exposure. It lives only in `backend/.env`, which is not committed.

### Create a Personal Admin Account

So you don't need `sudo mariadb` every time:

```sql
CREATE USER 'mhmmd-ali'@'localhost' IDENTIFIED BY 'maria1234';
GRANT ALL PRIVILEGES ON *.* TO 'mhmmd-ali'@'localhost' WITH GRANT OPTION;
FLUSH PRIVILEGES;
```

Then from your shell:

```bash
mariadb -u mhmmd-ali -p
```

This is the MariaDB-recommended pattern: use `sudo` only as a one-time bootstrap, then create a personal admin account for daily use.

### Verify Authentication

```bash
mariadb -h 127.0.0.1 -u quiz -p quiz -e "SELECT CURRENT_USER(), @@version;"
```

Expected:

```
+----------------+---------------------------------------+
| CURRENT_USER() | @@version                             |
+----------------+---------------------------------------+
| quiz@localhost | 11.8.6-MariaDB-5ubuntu0.1 from Ubuntu |
+----------------+---------------------------------------+
```

**Note on flakiness:** The first connection attempt after `CREATE USER` may fail with `Access denied`. This is the grant cache reloading. A `FLUSH PRIVILEGES` followed by closing the session resolves it. If the second attempt succeeds with no changes, you hit this race.

### Verify the Auth Plugin

```sql
SELECT User, Host, plugin, LENGTH(authentication_string) AS pw_len
FROM mysql.user
WHERE User IN ('quiz', 'mhmmd-ali');
```

Expected:

```
+-----------+-----------+-----------------------+--------+
| User      | Host      | plugin                | pw_len |
+-----------+-----------+-----------------------+--------+
| quiz      | localhost | mysql_native_password |     41 |
| mhmmd-ali | localhost | mysql_native_password |     41 |
+-----------+-----------+-----------------------+--------+
```

`mysql_native_password` is the correct plugin for password authentication. If you see `unix_socket` or `ed25519`, the account won't work with a password over TCP. Fix:

```sql
ALTER USER 'quiz'@'localhost'
  IDENTIFIED VIA mysql_native_password
  USING PASSWORD('change-me');
```

---

## 6. Python Package Installation

### System Build Dependencies

```bash
sudo apt install pkg-config default-libmysqlclient-dev build-essential
```

Why each:

- **`pkg-config`** — `mysqlclient`'s build script uses it to find the MySQL/MariaDB client libraries
- **`default-libmysqlclient-dev`** — provides `libmysqlclient.pc` for `pkg-config` to find
- **`build-essential`** — provides `gcc`, `make`, etc. for compiling the C extension

Without `pkg-config`:

```
Exception: Can not find valid pkg-config name.
Specify MYSQLCLIENT_CFLAGS and MYSQLCLIENT_LDFLAGS env vars manually
```

### Python Packages

Inside the virtualenv (`quizon` alias activates it):

```bash
pip install mysqlclient pymemcache
```

Versions installed:

- `mysqlclient 2.3.0`
- `pymemcache 4.0.0`

### Verify

```bash
python -c "import MySQLdb; print(MySQLdb.version_info)"
python -c "import pymemcache; print('ok')"
```

**Note:** `MySQLdb.__version__` does not exist. Use `MySQLdb.version_info` instead. The failed `__version__` lookup is not a sign of an installation problem.

---

## 7. Memcached Setup

### Install and Enable

```bash
sudo apt install memcached
sudo systemctl enable --now memcached
```

### Verify

```bash
echo stats | nc -q1 127.0.0.1 11211 | head
```

Expected:

```
STAT pid 1454
STAT uptime 2014
STAT time 1789623097
STAT version 1.6.40
STAT libevent 2.1.12-stable
STAT pointer_size 64
STAT rusage_user 0.322497
STAT rusage_system 0.268004
STAT max_connections 1024
STAT curr_connections 2
```

`version 1.6.40`, listening on `127.0.0.1:11211` (the Ubuntu default). This is loopback-only, which is what you want for a single-host deployment.

### Flush Cache When Needed

After a fresh bootstrap or a role/permission change, stale cache entries may linger. To flush:

```bash
echo "flush_all" | nc -q1 127.0.0.1 11211
```

Returns `OK`.

---

## 8. Environment File Changes

### `backend/.env`

**Before:**

```ini
DATABASE=./data/questions.db
CACHE_TYPE=SimpleCache
RATELIMIT_STORAGE_URI=memory://
```

**After:**

```ini
# ── Database ────────────────────────────────────────────────
DB_NAME=quiz
DB_USER=quiz
DB_PASSWORD=change-me
DB_HOST=localhost
DB_PORT=3306

# ── Cache ───────────────────────────────────────────────────
CACHE_TYPE=MemcachedCache
MEMCACHED_LOCATION=127.0.0.1:11211
```

**Notes:**

- `DB_HOST=localhost` (not `127.0.0.1`) — Django will connect via the Unix socket, which is what the `'quiz'@'localhost'` account is authorized for. Both work, but the socket is faster and avoids any host-matching edge cases.
- The old `DATABASE=./data/questions.db` line must be **removed**, not just changed. `settings.py` will no longer read it, and leaving it is confusing for future readers.

**Everything else stays:**

- `DJANGO_SECRET_KEY=6f1c9a7b...` — unchanged
- `DEBUG=True` — unchanged
- `ALLOWED_HOSTS=*` — unchanged (safe because `DEBUG=True`)
- `CORS_ORIGINS=...` — unchanged
- `USE_HTTPS=false` — unchanged

---

## 9. Django Settings Changes

**File:** `backend/config/settings.py`

### Remove the SQLite Signal Import

Delete this line from the imports at the top:

```python
from django.db.backends.signals import connection_created
```

### Replace the DATABASES Block

**Find everything from:**

```python
DATABASE_PATH = os.environ.get('DATABASE', 'db.sqlite3')
```

**Down to and including:**

```python
connection_created.connect(_configure_sqlite_connection)
```

**Replace with:**

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', 'quiz'),
        'USER': os.environ.get('DB_USER', 'quiz'),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
```

**What was removed:**

- `DATABASE_PATH = ...` — no path, MariaDB is server-based
- `DATABASE_PATH.parent.mkdir(...)` — no path to create
- `def _configure_sqlite_connection(sender, connection, **kwargs):` — SQLite-specific PRAGMA
- `connection_created.connect(_configure_sqlite_connection)` — the signal connection

**Why `STRICT_TRANS_TABLES`:** Without it, MariaDB silently truncates oversized string values, converts invalid dates to `0000-00-00`, and accepts other data-quality violations. Strict mode makes it reject them. The Django ORM still validates at the model layer, but strict mode catches anything that slips through.

### Replace the CACHES Block

**Find:**

```python
CACHE_TYPE = os.environ.get('CACHE_TYPE', 'LocMemCache').strip()
```

**Down to and including the closing of the `else:` branch.**

**Replace with:**

```python
CACHE_TYPE = os.environ.get('CACHE_TYPE', 'LocMemCache').strip()

if CACHE_TYPE == 'MemcachedCache':
    CACHES = {
        'default': {
            'BACKEND': 'django.core.cache.backends.memcached.PyMemcacheCache',
            'LOCATION': os.environ.get('MEMCACHED_LOCATION', '127.0.0.1:11211'),
        }
    }
elif CACHE_TYPE == 'RedisCache':
    redis_location = os.environ.get('RATELIMIT_STORAGE_URI', 'redis://localhost:6379/1')
    CACHES = {
        'default': {
            'BACKEND': 'django_redis.cache.RedisCache',
            'LOCATION': redis_location,
            'OPTIONS': {'CLIENT_CLASS': 'django_redis.client.DefaultClient'},
        }
    }
else:
    CACHES = {
        'default': {
            'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        }
    }
```

**What was removed:** the `SimpleCache` branch (it aliased to the same `LocMemCache` as the fallback, so it was redundant).

**What was added:** the `MemcachedCache` branch using `PyMemcacheCache` (the modern backend — the older `MemcachedCache` used `python-memcached`, which is unmaintained).

**What's still available:** `RedisCache` remains as a documented alternative, matching the `.env` comment.

---

## 10. BackupService Rewrite

**File:** `backend/apps/database/services.py`

**Why:** Every method used `sqlite3` directly. On MariaDB, `sqlite3.connect(db_path)` raises immediately — the backup feature would break the moment anyone clicked the button.

**What was done:** every method now branches on `connection.vendor`. The MariaDB branch is active. The SQLite branch is preserved verbatim as a commented block, clearly marked, in case the fallback is ever needed.

### Key design decisions

**1. `mysqldump` / `mysql` subprocesses**

Rather than trying to construct a logical dump via the ORM (slow, fragile, and unable to preserve constraints/indexes correctly), the code shells out to the standard MariaDB tools. This is what every production MariaDB backup uses.

**2. Credentials via temporary file**

```python
def _write_defaults_file():
    cfg = _mysql_config()
    fd, path = tempfile.mkstemp(prefix='quiz_my_', suffix='.cnf')
    with os.fdopen(fd, 'w') as f:
        f.write('[client]\n')
        f.write(f"user={cfg['user']}\n")
        f.write(f"password={cfg['password']}\n")
        # ...
    os.chmod(path, 0o600)
    return path
```

Passing `--password=...` on the command line would expose it to every user on the host via `ps`. The `--defaults-extra-file` mechanism is the client's own answer to this problem.

**3. `--single-transaction` for consistent dumps**

`mysqldump` runs in a single transaction, so the dump is consistent without blocking writers. This only works for InnoDB tables (which is all of them).

**4. Restore via pipe, not DROP DATABASE**

The restore pipes the dump file into `mysql`. Since `mysqldump` output contains `DROP TABLE IF EXISTS ...` statements by default, this achieves a full restore without needing `DROP DATABASE` / `CREATE DATABASE` privileges. The `quiz` user only needs `ALL ON quiz.*`, not global privileges.

**5. Connection pool closed before and after**

```python
connections.close_all()
```

Before the dump: releases any half-open transaction that might hold a metadata lock against `--single-transaction`. After the restore: forces every worker to re-open against the restored schema.

**6. File extension change**

Backups now end in `.sql` instead of `.db`. This matters if any frontend or admin UI filters by extension.

**7. MariaDB auto-increment reset in `clear_database`**

```python
if _is_mariadb():
    cursor = connection.cursor()
    for model_name in models_to_clear:
        model = apps.get_model(model_name)
        table_name = model._meta.db_table
        cursor.execute(f"ALTER TABLE `{table_name}` AUTO_INCREMENT = 1")
```

The SQLite equivalent (`DELETE FROM sqlite_sequence`) is preserved as a comment.

### What stayed the same

- The `models_to_clear` list — unchanged, still correctly ordered (master exam through-relations before questions)
- The path-traversal guard in `restore_backup` — correct in both backends
- The transaction wrapper around the wipe — unchanged
- The pre-restore safety backup — same semantics, new implementation
- Every public method name and signature — so `views.py` didn't change

---

## 11. Bootstrap Command Rewrite

**File:** `backend/apps/core/management/commands/bootstrap.py`

**Why:** `--clean` was hard-coded to refuse non-SQLite engines. It had to be taught about MariaDB.

**What was done:**

**1. Backend dispatch in `_clean()`**

```python
def _clean(self, apps_dir):
    from django.db import connection

    if connection.vendor == 'sqlite':
        self._clean_sqlite(apps_dir)
    elif connection.vendor == 'mysql':
        self._clean_mariadb(apps_dir)
    else:
        raise CommandError(
            f'--clean does not support this database backend: '
            f'{connection.vendor}. Supported: sqlite3, mysql/mariadb.'
        )

    self._wipe_migrations(apps_dir)
```

**2. MariaDB cleaner uses `DROP TABLE`, not `DROP DATABASE`**

```python
def _clean_mariadb(self, apps_dir):
    connections.close_all()
    db_name = settings.DATABASES['default']['NAME']

    with connections['default'].cursor() as cursor:
        cursor.execute(
            "SELECT table_name FROM information_schema.tables "
            "WHERE table_schema = %s",
            [db_name],
        )
        tables = [row[0] for row in cursor.fetchall()]

        if tables:
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
            for table in tables:
                cursor.execute(f"DROP TABLE IF EXISTS `{table}`")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
```

**Why not `DROP DATABASE`:** The `quiz` user has `ALL ON quiz.*`, not global `CREATE`/`DROP`. `DROP TABLE` on tables within the schema works with the standard grant. `DROP DATABASE` would require an additional privileged grant.

**3. Migration-file wiping extracted to `_wipe_migrations`**

So both backends share the same file-deletion logic. The `__init__.py` preservation and `__pycache__` removal are identical in both cases.

**4. SQLite cleaner preserved as a commented block**

Including the load-bearing comment about `connections.close_all()` before unlinking the file. This is the comment that saved a real bug once — it's kept verbatim.

**5. Confirmation prompt shows the right thing**

For SQLite, it shows the file path. For MariaDB, it shows `database 'quiz' on localhost:3306`. The user knows what's about to be destroyed.

**6. What didn't change**

- `CUSTOM_APPS` list
- `MODEL_APPS` list
- `_bootstrap()` — the 4-step pipeline
- The step numbering and output format
- The seeding sequence
- The final "Bootstrap complete" message

---

## 12. First Bootstrap Run

### Command

```bash
python manage.py bootstrap --clean
```

### Warning at Start

```
feedback.QuestionFlag: (models.W036) MariaDB does not support unique constraints with conditions.
	HINT: A constraint won't be created. Silence this warning if you don't care about it.
```

**This is a real bug, not cosmetic.** See [Known Issues](#15-known-issues-and-caveats) below.

### Confirmation

```
⚠  --clean will destroy:
   • database `quiz` on localhost:3306
   • apps/core/migrations/*.py  (except __init__.py)
   • apps/users/migrations/*.py  (except __init__.py)
   • apps/questions/migrations/*.py  (except __init__.py)
   • apps/learning/migrations/*.py  (except __init__.py)
   • apps/feedback/migrations/*.py  (except __init__.py)
   • apps/exams/migrations/*.py  (except __init__.py)
   • apps/master_exams/migrations/*.py  (except __init__.py)
   • apps/groups/migrations/*.py  (except __init__.py)
   • apps/planning/migrations/*.py  (except __init__.py)

   This cannot be undone. [...]

Type DELETE (all caps) to proceed: DELETE
```

### Clean Phase

```
[clean] database `quiz` is already empty
```

Correct — the fresh database had no tables yet.

### Migrations

Migrations were regenerated for every model app. The output shows the full graph:

- `core` — 2 migrations (Setting, Tip, PrivilegedAction)
- `users` — 1 migration (User, RoleCapabilities, ActiveSession, LoginAttempt)
- `questions` — 2 migrations (Category, Tag, Question, ClinicalCase, QuestionTag)
- `learning` — 3 migrations (UserQuestionAttempt)
- `feedback` — 3 migrations (Bookmark, QuestionFlag, QuestionRating)
- `exams` — 3 migrations (ExamSession, StudySession, StudyProgress, TestHistory, Blueprint, BlueprintWeight)
- `master_exams` — 2 migrations (MasterExam, MasterExamQuestion, MasterExamAttempt, MasterExamAcknowledgement)
- `groups` — 2 migrations (Group, GroupMembership)
- `planning` — 3 migrations (StudyPlanner, StudyPlannerDay)

The split into `0001_initial`, `0002_initial`, `0003_initial` is Django's normal behavior when there are circular FK dependencies between apps. `0001` creates models without cross-app FKs; `0002` adds those FKs. This is fully automatic and correct.

### Migration Application

All migrations applied cleanly:

```
Applying contenttypes.0001_initial... OK
Applying contenttypes.0002_remove_content_type_name... OK
Applying auth.0001_initial... OK
[...]
Applying questions.0001_initial... OK
Applying groups.0001_initial... OK
Applying master_exams.0001_initial... OK
Applying exams.0001_initial... OK
Applying exams.0002_initial... OK
Applying exams.0003_initial... OK
Applying feedback.0001_initial... OK
Applying feedback.0002_initial... OK
Applying feedback.0003_initial... OK
Applying groups.0002_initial... OK
Applying learning.0001_initial... OK
Applying learning.0002_initial... OK
Applying learning.0003_initial... OK
Applying master_exams.0002_initial... OK
Applying planning.0001_initial... OK
Applying planning.0002_initial... OK
Applying planning.0003_initial... OK
Applying questions.0002_initial... OK
Applying sessions.0001_initial... OK
```

### Seeding

```
[4/4] seeding default data...
Username: admin
Admin created with password: rCpmCnzp2l5OQg
(This is a one-time credential. Log in and change it immediately.)
Data seeded successfully
```

**Save these credentials.** They appear once. After first login, `must_change_password=True` will force a change — but only through the API. See the `MustChangePasswordMiddleware` caveat below.

### Complete

```
✓ Bootstrap complete.
  Start the dev server:  python manage.py runserver 0.0.0.0:5004
```

### Why it Felt Slow

Compared to SQLite, the bootstrap was noticeably slower. **This is expected and not a problem.**

- Django issued roughly 60 DDL statements (`CREATE TABLE`, `ALTER TABLE ... ADD CONSTRAINT`, `CREATE INDEX`)
- InnoDB treats every DDL as its own transaction with an implicit commit and an `fsync`
- SQLite with `synchronous=NORMAL` barely touches the disk on the same operations

The slowness is confined to schema changes. Runtime queries will feel near-identical to SQLite on localhost — sub-millisecond round trips.

---

## 13. MariaDB Tuning

**File:** `/etc/mysql/mariadb.conf.d/50-server.cnf`

### Final Settings

Under `[mariadbd]`, at line 105–106:

```ini
innodb_buffer_pool_size        = 256M
innodb_flush_log_at_trx_commit = 2
```

**No `innodb_log_file_size` line was added.** MariaDB 11.8's default (96 MiB) is used.

### Rationale for Each

**`innodb_buffer_pool_size = 256M`**

The page cache for table and index data. Default on this build is 128M. 256M is comfortable on a laptop running MariaDB + Python + a browser + an IDE. The MariaDB docs recommend "80% of RAM" for dedicated DB servers; that's for a machine that does nothing else.

Changing this is dynamic in modern MariaDB, but `sudo systemctl restart mariadb` applies it cleanly.

**`innodb_flush_log_at_trx_commit = 2`**

Every commit writes to the redo log's OS buffer but only `fsync`s once per second. A clean shutdown or process crash loses nothing. A power loss or kernel panic loses up to 1 second of committed transactions.

For development, this is the right choice. For production, `1` is the correct value — full durability on every commit. The block comment in the config file should say so, so a future reader doesn't copy this to a production server.

**Why not 3:** MariaDB 10.2+ silently treats `3` as `2`. It has been effectively deprecated for a decade and there are open tickets discussing its removal. Setting `3` in the config file writes a value the server ignores — the file says one thing, the behavior is another.

### Verification Command

```bash
sudo mariadb -e "SHOW VARIABLES WHERE Variable_name IN ('innodb_buffer_pool_size','innodb_log_file_size','innodb_flush_log_at_trx_commit');"
```

Expected output:

```
+--------------------------------+-----------+
| Variable_name                  | Value     |
+--------------------------------+-----------+
| innodb_buffer_pool_size        | 268435456 |
| innodb_flush_log_at_trx_commit | 2         |
| innodb_log_file_size           | 100663296 |
+--------------------------------+-----------+
```

Sizes are in **bytes**, not megabytes:

- `268435456` = 256 MiB
- `100663296` = 96 MiB

### Config File Discovery

```bash
grep -rn "innodb_buffer_pool_size\|innodb_log_file_size\|innodb_flush_log_at_trx_commit" /etc/mysql/
```

Confirmed:

```
/etc/mysql/mariadb.conf.d/50-server.cnf:105:innodb_buffer_pool_size        = 256M
/etc/mysql/mariadb.conf.d/50-server.cnf:106:innodb_flush_log_at_trx_commit = 2
```

No other files override these. The `60-galera.cnf` line was commented out (`#innodb_flush_log_at_trx_commit = 0`).

The `grep: /etc/mysql/debian.cnf: Permission denied` warning is **harmless**. That file is mode `0600` owned by `root:root` — it holds the credentials MariaDB's own maintenance scripts use. Nothing to change.

---

## 14. Verification Commands

### Database Connection

```bash
mariadb -u quiz -p quiz -e "SELECT CURRENT_USER(), @@version;"
```

Password: `change-me`

Expected:

```
+----------------+---------------------------------------+
| CURRENT_USER() | @@version                             |
+----------------+---------------------------------------+
| quiz@localhost | 11.8.6-MariaDB-5ubuntu0.1 from Ubuntu |
+----------------+---------------------------------------+
```

### Django System Check

```bash
python manage.py check
```

Expected: only the `W036` warning (unless silenced). No new warnings.

### Django Shell Verification

```bash
python manage.py shell
```

```python
from django.db import connection
from django.core.cache import cache
from apps.users.models import User

print(connection.vendor)          # → mysql
print(User.objects.count())       # → 1 (the seeded admin)
cache.set('probe', 'ok', 30)
print(cache.get('probe'))         # → ok
```

All three good → both infrastructure swaps are live.

### Memcached Verification

```bash
echo stats | nc -q1 127.0.0.1 11211 | grep cmd_set
```

After a `cache.set` in the Django shell, `cmd_set` should be nonzero.

### MariaDB InnoDB Settings

```bash
sudo mariadb -e "SHOW VARIABLES LIKE 'innodb_%';" | grep -E "buffer_pool|log_file|flush_log"
```

Confirms the tuned values are in effect.

---

## 15. Known Issues and Caveats

These are unresolved as of the migration completion. None blocks the app from running; all should be addressed before production.

### Issue 1: `feedback.QuestionFlag` partial unique constraint

**Severity:** Real bug. Silent data corruption possibility.

**What:** The model declares:

```python
models.UniqueConstraint(
    fields=['question', 'user'],
    condition=models.Q(resolved=False),
    name='unique_open_flag_per_user_question',
),
```

MariaDB and MySQL **do not support partial (conditional) unique indexes**. The constraint is silently dropped. Django emits `models.W036` at every `manage.py` invocation.

**Consequence:** The `FeedbackService.flag_question` method relies on `IntegrityError` to detect duplicate open flags. On MariaDB, `IntegrityError` never fires. A user can file the same flag on the same question repeatedly.

**Fix — `apps/feedback/services.py`:**

```python
@staticmethod
def flag_question(user_id, question_id, reason=None, master_exam_attempt=None):
    if QuestionFlag.objects.filter(
        user_id=user_id,
        question_id=question_id,
        resolved=False,
    ).exists():
        return False

    try:
        with transaction.atomic():
            QuestionFlag.objects.create(...)
        return True
    except IntegrityError:
        # Only fires on PostgreSQL/SQLite
        return False
```

**Fix — `config/settings.py`:**

```python
SILENCED_SYSTEM_CHECKS = ['models.W036']
```

### Issue 2: `MustChangePasswordMiddleware` skips `/admin/`

**Severity:** Real security gap.

**What:** The middleware returns early for any path not starting with `/api/`:

```python
if not request.path_info.startswith('/api/'):
    return self.get_response(request)
```

**Consequence:** A freshly-seeded admin (with `must_change_password=True`) can log into Django admin, use Jazzmin, edit users, run backups, and clear the database — all without changing the password. The policy is enforced only on the API surface.

**Fix options:**

- Extend the check above the `/api/` guard, whitelisting `/admin/logout/`, `/admin/password_change/`, and `/static/`
- Or accept it as a documented gap (not recommended for production)

### Issue 3: `AdminUserListView.get_throttles` disables throttling on GET

**Severity:** Real. Throttle bypass.

**What:**

```python
def get_throttles(self):
    if self.request.method == 'POST':
        return [AdminPasswordRateThrottle()]
    return []
```

Returning `[]` overrides `DEFAULT_THROTTLE_CLASSES` entirely — including the `user` throttle (1000/hour) and the `anon` throttle. The user list endpoint is completely unthrottled.

**Fix:** Return `super().get_throttles()` for non-POST requests, or explicitly return the default throttles.

### Issue 4: `Question.version` doesn't bump on `.save()`

**Severity:** Real. Optimistic locking fails on non-service paths.

**What:** `Question.save()` performs a `correct_answer` range check but does not touch `version`. Only `QuestionService.update_question` bumps it via `F('version') + 1`.

**Consequence:** Django admin edits, direct ORM writes, and bulk operations leave the version stale. A concurrent API client holding a stale `expected_version` can still clobber.

**Fix:** Add a `CONTENT_FIELDS` set to `Question` (mirroring `MasterExam`'s pattern) and bump `version` on save when content fields are touched.

### Issue 5: `ExamService.grade_exam` N+1 on `category`

**Severity:** Performance. Noticeable on large exams.

**What:**

```python
questions = Question.objects.select_related('case').in_bulk(question_ids)
```

Does not include `category`. The result payload reads `q.category.name` and `q.category.color`, which triggers one query per question.

**Fix:** Add `'category'` to `select_related`:

```python
questions = Question.objects.select_related('case', 'category').in_bulk(question_ids)
```

### Issue 6: `_apply_image` on state import has no size bound

**Severity:** DoS on authenticated admin endpoint.

**What:** On import, `base64.b64decode(image_block['data_base64'])` decodes arbitrary input into memory. `MAX_EXPORT_IMAGE_BYTES` (5 MB) is only enforced on export.

**Fix:** Check `len(image_block['data_base64'])` against a bound before decoding.

### Issue 7: `case_order` dropped in draft endpoints

**Severity:** Silent data loss.

**What:** `MasterExamDraftCreateSerializer` declares `case_order`, but `MasterExamService.add_draft` pops `case_key`/`case_stem` and passes the rest to `Question.objects.create(...)` without `case_order`. `MasterExamDraftDetailView.put` writes fields explicitly and skips `case_order`.

**Fix:** Wire `case_order` through, or remove it from the serializer.

### Issue 8: `import_file` chunked writes are not atomic

**Severity:** Partial-import data corruption.

**What:** `_persist_records` opens one transaction per 100 rows. If chunk 5 fails, chunks 1–4 are already committed, and the caller receives a generic error implying nothing was written.

**Fix:** Wrap the entire import in a single transaction, or return partial-success counts.

### Issue 9: Various non-blockers

- `get_difficulty_stats` averages per-question accuracy instead of `sum(correct)/sum(answered)`
- `AuthorReputationService.refresh_all` is 2N queries
- `resolve_audience` in `MasterExamService` is heavier than needed
- `config/urls.py` has a formatting glitch
- `apps/questions/utils.py` has dead FTS5 helpers
- `_read_image_as_ready_base64` is a thin alias
- `RoleCapabilities.role` has no validator
- `Blueprint.weights` property is documented as superseded

### Issue 10: First-connection flakiness after `CREATE USER`

**Severity:** Cosmetic. Confusing.

**What:** After `CREATE USER` or `GRANT`, the first connection from a new shell may fail with `Access denied`, and the second succeeds with no changes.

**Cause:** MariaDB's grant cache reload timing.

**Workaround:** Always `FLUSH PRIVILEGES` after grant changes and close the session before testing from another shell.

---

## 16. What's Left Before Production

In rough priority order:

### Infrastructure

- [ ] Replace `change-me` DB password with a real secret
- [ ] Replace `maria1234` with a real secret (or delete the personal admin account)
- [ ] Set `DEBUG=False`
- [ ] Set `ALLOWED_HOSTS` to an explicit list
- [ ] Set `USE_HTTPS=true` and put a reverse proxy in front
- [ ] Configure `mysqldump`-based backup automation via cron
- [ ] Configure `cleanup_database` cron (daily)
- [ ] Configure `refresh_author_ranks` cron (weekly)
- [ ] Test backup → restore → clear cycle end-to-end

### Gunicorn / WSGI

- [ ] Install gunicorn
- [ ] Create a systemd unit
- [ ] Set `--workers` to `2 × cores + 1`
- [ ] Verify memcached is still the shared cache under workers
- [ ] Verify rate limits are enforced across workers

### Code fixes (from [Known Issues](#15-known-issues-and-caveats))

- [ ] Fix `flag_question` duplicate detection
- [ ] Add `SILENCED_SYSTEM_CHECKS = ['models.W036']`
- [ ] Extend `MustChangePasswordMiddleware` to `/admin/`
- [ ] Fix `AdminUserListView.get_throttles`
- [ ] Add `CONTENT_FIELDS` version bump to `Question`
- [ ] Add `category` to `grade_exam` `select_related`
- [ ] Bound `_apply_image` on import
- [ ] Wire or drop `case_order` in draft endpoints
- [ ] Wrap `import_file` in a single transaction

### Verification

- [ ] Log in as admin, change password
- [ ] Create a question
- [ ] Take a full exam end-to-end
- [ ] Take a study session end-to-end
- [ ] Create a master exam and take it
- [ ] Verify group leaderboard
- [ ] Verify analytics dashboard
- [ ] Verify audit log entries for privileged actions
- [ ] Verify throttles under load (multiple simultaneous logins)
- [ ] Test the backup → restore cycle again under gunicorn

### Frontend (out of scope for this document)

- [ ] Rebuild `frontend/dist/`
- [ ] Verify `spa_serve` serves the new build
- [ ] Verify `api_not_found` is not shadowing any real API routes

---

## 17. Reset Procedures

### Level 1 — Reset the Database Only

Use when you want a clean DB but MariaDB and its users are fine.

```bash
# 1. Stop the app

# 2. Drop and recreate
sudo mariadb
```

```sql
DROP DATABASE IF EXISTS quiz;
DROP USER IF EXISTS 'quiz'@'localhost';
DROP USER IF EXISTS 'quiz'@'127.0.0.1';
FLUSH PRIVILEGES;

CREATE DATABASE quiz
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER 'quiz'@'localhost' IDENTIFIED BY 'change-me';
GRANT ALL PRIVILEGES ON quiz.* TO 'quiz'@'localhost';
FLUSH PRIVILEGES;
```

Exit with `\q`.

```bash
# 3. Verify
mariadb -u quiz -p quiz -e "SELECT CURRENT_USER();"

# 4. Flush memcached
echo "flush_all" | nc -q1 127.0.0.1 11211

# 5. Re-bootstrap (migrations already exist, so no makemigrations)
cd "/run/media/mhmmd-ali/MyFiles/IT Projects/Quiz/backend"
python manage.py migrate
python manage.py seed_data
python manage.py seed_capabilities
```

### Level 2 — Reset Migrations Too

Use when migration state is inconsistent.

```bash
# 1. Do Level 1, steps 1–3

# 2. Delete migration files
cd "/run/media/mhmmd-ali/MyFiles/IT Projects/Quiz/backend"
find apps -path '*/migrations/*.py' -not -name '__init__.py' -delete
find apps -path '*/migrations/__pycache__' -type d -exec rm -rf {} +

# 3. Regenerate and apply
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
python manage.py seed_capabilities
```

**Caveat:** This regenerates `0001_initial.py` for every app. It's safe only when every app is at its initial migration. Don't use this if you've added `0002_data_migration.py` files.

Alternatively, use `bootstrap --clean`:

```bash
python manage.py bootstrap --clean
```

This does all of Level 2 in one command, plus runs `seed_data` automatically.

### Level 3 — Nuke MariaDB Entirely

Only when MariaDB itself is broken.

```bash
sudo systemctl stop mariadb
sudo apt purge mariadb-server mariadb-client mariadb-common mysql-common
sudo rm -rf /var/lib/mysql /etc/mysql
sudo apt install mariadb-server
sudo systemctl enable --now mariadb
```

Then redo [Section 5](#5-database-and-user-creation) and [Section 6](#6-python-package-installation).

**This wipes every database on the server.** Only do it if nothing else uses MariaDB.

The `default-libmysqlclient-dev` and `pkg-config` packages are **not** part of MariaDB and are not removed by the purge. `pip install mysqlclient` continues to work without reinstalling them.

---

## 18. Quick Reference

### Paths

| Thing | Path |
|---|---|
| Project root | `/run/media/mhmmd-ali/MyFiles/IT Projects/Quiz/` |
| Django backend | `.../backend/` |
| Settings | `.../backend/config/settings.py` |
| Env file | `.../backend/.env` |
| MariaDB config | `/etc/mysql/mariadb.conf.d/50-server.cnf` |
| MariaDB data | `/var/lib/mysql/` (system disk, **not** the removable drive) |
| Backups | `.../backend/backups/` |
| Exports | `.../backend/exports/` |
| Uploads | `.../backend/uploads/` |
| Virtualenv | `~/Environments/quizenv/` |

### Credentials

| Account | Where | Password |
|---|---|---|
| MariaDB root | `sudo mariadb` | (no password, socket auth) |
| MariaDB `quiz` | `.env` → `DB_PASSWORD` | `change-me` (dev) |
| MariaDB `mhmmd-ali` | shell admin | `maria1234` (dev) |
| Django `admin` | web login | `rCpmCnzp2l5OQg` (one-time, change on first login) |

### Commands

<!-- snippet-check: skip -->
```bash
# Activate virtualenv
quizon

# Django management
cd "/run/media/mhmmd-ali/MyFiles/IT Projects/Quiz/backend"
python manage.py runserver 0.0.0.0:5004
python manage.py check
python manage.py migrate
python manage.py bootstrap --clean
python manage.py seed_data
python manage.py seed_capabilities
python manage.py seed_sample_questions
python manage.py seed_tips
python manage.py cleanup_database
python manage.py cleanup_privileged_actions
python manage.py refresh_author_ranks

# MariaDB
sudo mariadb
sudo systemctl restart mariadb
sudo systemctl status mariadb
mariadb -u quiz -p quiz

# Memcached
echo stats | nc -q1 127.0.0.1 11211
echo "flush_all" | nc -q1 127.0.0.1 11211
sudo systemctl restart memcached
sudo systemctl status memcached

# Verify everything
python manage.py shell
>>> from django.db import connection; print(connection.vendor)
>>> from django.core.cache import cache; cache.set('x','y'); print(cache.get('x'))
```

### Environment Variables

```ini
# backend/.env
DJANGO_SECRET_KEY=6f1c9a7b4e2d8f3a5c0b9e6d1a4f7c2b8e5d3a0f9c6b4e1d7a2f5c8b3e0d6a9f
DEBUG=True
ALLOWED_HOSTS=*
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173,https://127.0.0.1:5443,https://178.253.110.93:5443
USE_HTTPS=false

DB_NAME=quiz
DB_USER=quiz
DB_PASSWORD=change-me
DB_HOST=localhost
DB_PORT=3306

MAX_UPLOAD_SIZE=52428800

CACHE_TYPE=MemcachedCache
MEMCACHED_LOCATION=127.0.0.1:11211
```

### Service Status Checks

```bash
sudo systemctl status mariadb
sudo systemctl status memcached

# Ports
ss -tlnp | grep -E "3306|11211"

# MariaDB version and current connection
sudo mariadb -e "SELECT VERSION();"
```

### Troubleshooting Flowchart

| Symptom | Likely Cause | Fix |
|---|---|---|
| `ERROR 1698 (28000)` on `mariadb` | Root uses socket auth | `sudo mariadb` |
| `ERROR 1045 (28000)` on first connect after `CREATE USER` | Grant cache | Retry; if persists, `FLUSH PRIVILEGES` and close session |
| `NameError: name 'connection_created' is not defined` | Leftover SQLite import | Remove the `connection_created.connect(...)` call in `settings.py` |
| `models.W036` warning | Partial unique constraint | See [Issue 1](#issue-1-feedbackquestionflag-partial-unique-constraint) |
| Bootstrap very slow | InnoDB DDL fsync | Expected; not a problem |
| App can't connect to MariaDB | Wrong host in `.env` | Use `DB_HOST=localhost` (socket) |
| `cache.get` returns `None` | Memcached not running or wrong `CACHE_TYPE` | `sudo systemctl status memcached`, check `.env` |
| `mysqldump: command not found` | Missing client tools | `sudo apt install mariadb-client` (usually present) |

---

**End of guide.**

Last updated: after successful `bootstrap --clean` run against MariaDB 11.8.6 with Memcached 1.6.40 on Ubuntu 26.04.

If you repeat any step, run the corresponding [verification command](#14-verification-commands) immediately after. The two infrastructure swaps are silent when they fail — the app still "works" with a partial config, just slower and less safely.
