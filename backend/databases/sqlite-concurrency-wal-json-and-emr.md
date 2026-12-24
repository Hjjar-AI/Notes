---
title: SQLite - Concurrency, WAL, JSON, and EMR
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:20:04Z
---

# SQLite - Concurrency, WAL, JSON, and EMR

<details>
<summary>Guide sections</summary>

- [Storage and deployment decisions](#guide-section-1)
- [Concurrency and locking](#guide-section-2)
- [What makes a write workload heavy](#guide-section-3)
- [WAL configuration reference](#guide-section-4)
- [Checkpoints, connection lifecycle, and alternatives](#guide-section-5)
- [JSON, integrity, and EMR schema](#guide-section-6)
- [Backups, security, performance, and troubleshooting](#guide-section-7)
- [Original transition reference](#guide-section-8)
- [12. Migration Strategy from SQLite to PostgreSQL/MySQL](#guide-section-9)
- [Literal command and API reference](#guide-section-10)
- [Complete source examples](#guide-section-11)

</details>

A consolidated reference for the saved 3-user clinic scenario, single-office systems with 1–5 users, and applications serving up to 20 users. Figures and recipes below retain the source assumptions; they are not benchmark results from this workspace.

<a id="guide-section-1"></a>

## Storage and deployment decisions

| Situation | Choice recorded in the source notes |
|---|---|
| Stable, relational data; complex filtering, sorting, joins, aggregation/reporting; ACID, constraints, foreign keys; SQL/ORM/BI tooling | SQLite tables for core records. Source size range: KB through TB, with a practical 1–2 TB estimate requiring tuning. |
| Small, portable settings/preferences, API-response caches, prototypes; a few thousand items or a few MB; whole-document reads/writes, sparse/evolving schema, trivial relationships and low concurrency | JSON files. Schema validation, indexing, relationships, and locking need application support. Text editors, `jq`, and file I/O are the tooling. |
| Flexible forms, unstructured clinical notes with metadata, or before-change audit snapshots inside a transactional store | JSON columns alongside relational tables; index frequently queried extracted fields. |
| One office, 1–5 users | Local SQLite database on a dedicated server/main workstation; a small REST application server for multiple workstations. WAL, busy timeout, foreign keys, encryption, audit, and backups. |
| Up to 20 mostly-reading users on one LAN | SQLite behind Flask/FastAPI/Express/Go net/http; a pool or serialized write queue, reliable storage, and short transactions. Source alternatives: rqlite/PocketBase for ready-made server/API features. |
| Geographically separate clinics or heavy concurrent writes | Source favors a central PostgreSQL/MySQL/SQL Server database for concurrent writes, roles, replication, and availability; managed hosting can reduce administration. |
| Mandatory offline operation at multiple sites | Per-site SQLite plus an application server and background synchronization; source tools: rqlite, Ditto, PowerSync, or custom CRDT synchronization. More development complexity. |

Core EMR records belong in relational storage; JSON complements them rather than replacing the primary store.

<a id="guide-section-2"></a>

## Concurrency and locking

SQLite is an embedded, serverless, zero-configuration library accessing a local disk file. “Multiple users” means processes, threads, or application instances opening that same file. Coordination uses OS file locks (`fcntl()`/`lockf`), not a database-server process. Readers coexist; only one writer can write at a time. Competing writes can raise `SQLITE_BUSY` and require waiting/retry.

| Mode | Write path and locking |
|---|---|
| DELETE; similar locking in TRUNCATE/PERSIST | Original data goes to `.db-journal`; changes go to the main file; COMMIT deletes the journal. Readers hold SHARED locks, a preparing writer holds RESERVED, and commit needs EXCLUSIVE with no active readers. |
| WAL | Sequential changes append to `.db-wal`; readers use the main database plus relevant WAL entries as a snapshot. `.db-shm` coordinates processes/connections. Reader/writer overlap improves; writer/writer contention remains. |

The clinic example has User A reading a chart and User B saving blood pressure: a held SHARED lock can delay the default-mode commit or produce `sqlite3.OperationalError: database is locked`. The source gives a 200 ms list-reading window as an example.

The source WAL comparison additionally estimates ~128 simultaneous readers (an OS-file-limit claim), one writer in either mode, and describes lock-error risk as high in DELETE versus “virtually zero except writer contention” in WAL. Its stronger statements that WAL eliminates *all* lock errors are source assurances, not guarantees established here.

Keep the database on the local filesystem of the machine opening it. NFS, SMB/CIFS, EFS/cloud mounts can cause broken locking, hangs, corruption, poor performance, and even single-user busy errors. Remote clients use the owning application's HTTP API for centralized authorization and audit. SQLite has no `CREATE USER`/`GRANT`; use OS permissions and application authentication (such as a users table with password hashes).

<a id="guide-section-3"></a>

## What makes a write workload heavy

| Factor | Source examples and implications |
|---|---|
| Transactions, not row count | 1,000 rows in one BEGIN/COMMIT = one write transaction; 1,000 autocommitted INSERTs = 1,000. Batch hundreds/thousands where appropriate, but split long imports into smaller batches. |
| I/O and commit synchronization | Source estimates: NVMe 50,000+ IOPS and 300–500 writes/s; HDD 100–200 IOPS and 30–50 writes/s; network fsync latency of hundreds of ms can make even 10 writes/s problematic. Sync behavior also depends on `synchronous`. |
| Lock duration | Indexed single-row UPDATE: source example 1 ms. A 10-million-row UPDATE, ALTER TABLE, or VACUUM may hold a lock for seconds, even if invoked once/minute. Keep user interaction and expensive application logic outside transactions. |
| Competing writers | One process at 200 writes/s versus 10 threads at 20 writes/s each: equal throughput but different lock contention/backoff. |
| Read/write ratio | Source examples: 10,000 reads/s plus 100 writes/s in WAL versus 500 writes/s and 50 reads/s; SQLite favors read-heavy workloads. |

The architecture note's decision thresholds are retained separately from its hardware estimates: consider client-server storage for sustained peaks above **200 write TPS on HDD / 500 TPS on SSD**, **more than 5 application servers** accessing a central file over a network, transactions routinely exceeding **100 ms**, datasets over **1 TB**, or built-in fine-grained roles/row-level security. These are source heuristics, not measured universal limits.

Use exponential-backoff retries, short atomic transactions, pooling, and optionally a dedicated writer plus read-only replica connections. A SaaS “one database per user” pattern separates contention/security and can use `ATTACH` when cross-querying is needed.

<a id="guide-section-4"></a>

## WAL configuration reference

| PRAGMA | Options | Explanation |
| :--- | :--- | :--- |
| `journal_mode` | `WAL`, `DELETE`, `TRUNCATE`, `PERSIST`, `OFF` | **`WAL`** enables the feature. This setting is persistent in the database file itself. You only need to set it once, but it's safe to set on every connection. |
| `busy_timeout` | Milliseconds (e.g., `5000`) | **Crucial for UX**. When a lock is held, SQLite will wait this many milliseconds before throwing `SQLITE_BUSY`. Set to `5000` (5 seconds) to hide rare contentions. |

| PRAGMA | Options | Explanation |
| :--- | :--- | :--- |
| `synchronous` | `OFF`, `NORMAL`, `FULL` | **Safety vs Speed**. `FULL` forces a disk flush (`fsync`) on every transaction. `NORMAL` is the sweet spot for WAL—it guarantees safety in OS crashes but not power failures (good enough for clinics). `OFF` is unsafe. |
| `cache_size` | Pages (e.g., `-20000`) | How much RAM SQLite uses for caching. Negative values = number of pages (4KB each). `-20000` = 80MB cache. Increase if you have spare RAM to speed up reads. |
| `temp_store` | `DEFAULT`, `FILE`, `MEMORY` | Where to store temporary tables/indexes. `MEMORY` avoids file I/O and locks. Use it. |
| `mmap_size` | Bytes (e.g., `268435456` for 256MB) | Memory-mapped I/O. Allows SQLite to read the database directly from the OS cache without syscalls. Set to a large value (like 256MB) for massive read performance. |

| PRAGMA | Options | Explanation |
| :--- | :--- | :--- |
| `wal_autocheckpoint` | Pages (e.g., `1`, `1000`, `0`) | Auto-checkpoint threshold. `0` disables it completely (you must manage checkpoints manually). |
| `wal_checkpoint` | `PASSIVE`, `FULL`, `RESTART` | Manual checkpoint trigger. Execute this in SQLAlchemy to force a merge at specific times (e.g., end of business day). |


<a id="guide-section-5"></a>

## Checkpoints, connection lifecycle, and alternatives

Checkpointing applies WAL changes to the main database. Source automatic threshold: `PRAGMA wal_autocheckpoint = N`, default 1,000 pages (~4 MB); `0` disables automatic checkpoints. The clinic recipe uses `1` to emphasize frequent checkpoint attempts; the bulk-performance recipe uses `1000`.

Source timing assumptions: 20 patients/day → ~1–2 weeks to reach ~4 MB; human clicks ~200 ms versus an estimated checkpoint ~5 ms; ~100 daily field updates × 5–10 ms = 0.5–1 s disk activity/day. These source estimates explain its small-clinic choice; checkpoint success and backup safety are separate concerns.

| Mode/lifecycle | Meaning recorded in the sources |
|---|---|
| PASSIVE | Attempt checkpointing without blocking readers/writers; source default for automatic checkpoints. |
| FULL | Wait for current readers; blocking can occur. |
| RESTART | Source describes FULL-like behavior with additional reader blocking to restart/truncate the WAL. |
| SQLAlchemy event listener | Run PRAGMAs on each raw DB-API connection with `@event.listens_for(engine, 'connect')`; the note cautions against `connect_args={'journal_mode': 'wal'}`. |
| QueuePool (source: SQLAlchemy 2.0+) | Keeps connections open after session close, so WAL files can remain. |
| NullPool and shutdown | Close connections promptly; call `engine.dispose()` at shutdown. The source associates closing the last connection with final checkpoint cleanup. |

If WAL cannot be used, the notes list: a 10,000 ms busy timeout (wait rather than immediate failure), `BEGIN IMMEDIATE` instead of default DEFERRED to acquire a write lock upfront, a dedicated writer protected by `threading.Lock`, a producer/consumer background queue to decouple UI speed, or periodically copied read-only replicas. The 3-user recipe regards complex queues/replicas as unnecessary; the 20-user architecture describes write serialization as useful.

<a id="guide-section-6"></a>

## JSON, integrity, and EMR schema

JSON1 is described as enabled in most builds. Functions: `json_extract`; `json_set`, `json_insert`, `json_replace`; table-valued `json_each`; and `json_type`/`json_valid`. Generated columns can extract fields such as a note's date for indexing. JSON files lack enforced schema, indexing, automatic relationships, and safe concurrent writes; errors may appear only at runtime.

ACID means atomic commit/rollback, consistency through constraints, isolation through locking, and durability through configurable disk synchronization. Use per-connection `PRAGMA foreign_keys = ON`, required-field `NOT NULL`, `CHECK` (example `status IN ('scheduled','completed','cancelled')`), and triggers for timestamps/complex rules. Saving vitals, diagnoses, and prescriptions should form an atomic encounter operation.

### 7.1 Core Tables

- **patients**: id, first_name, last_name, dob, gender, address, phone, email, created_at, updated_at
- **providers**: id, first_name, last_name, specialty, npi, license_number
- **appointments**: id, patient_id, provider_id, scheduled_time, duration, status, reason
- **encounters**: id, patient_id, provider_id, appointment_id, encounter_date, chief_complaint, notes
- **vital_signs**: id, encounter_id, height, weight, blood_pressure_systolic, blood_pressure_diastolic, temperature, pulse, respiration, recorded_at
- **diagnoses**: id, encounter_id, icd_code, description, onset_date, is_primary
- **medications**: id, patient_id, name, dosage, frequency, start_date, end_date, prescribed_by
- **allergies**: id, patient_id, substance, reaction, severity, recorded_date
- **lab_results**: id, patient_id, encounter_id, test_name, result_value, unit, reference_range, result_date
- **billing**: id, encounter_id, patient_id, provider_id, service_code, amount, status
- **audit_log**: id, user_id, action, table_name, record_id, old_values_json, new_values_json, timestamp

### 7.2 Indexes

Create indexes on foreign keys and frequently queried columns:

- patients: `last_name`, `first_name`, `dob`, `phone`
- appointments: `patient_id`, `provider_id`, `scheduled_time`
- encounters: `patient_id`, `provider_id`, `encounter_date`
- lab_results: `patient_id`, `test_name`, `result_date`
- audit_log: `timestamp`, `user_id`, `table_name`

Store flexible notes/forms in an `encounters` JSON column or separate notes table; sample generated-column and notes-table SQL remains in the examples. Audit every access/modification with application logging or triggers: who accessed patient X, what changed, and when. The source trigger uses `current_user_id`, with suggested application session context or `PRAGMA application_id`; those suggestions remain source code, not a verified working implementation.

<a id="guide-section-7"></a>

## Backups, security, performance, and troubleshooting

| Area | Consolidated details |
|---|---|
| Consistent backup methods | SQLite online API (`sqlite3_backup_init`), CLI `.backup`, or `VACUUM INTO`; hourly online snapshots, daily encrypted/offsite copies, and regular restore practice. |
| Replication/recovery references | Litestream streams changes to S3/GCS; the source also records WAL archiving for point-in-time recovery. |
| File copying | Source recipes differ: the EMR note requires WAL/SHM-aware copying or checkpointing; the WAL note claims `wal_autocheckpoint=1` makes a main-file-only copy safe, and otherwise says DB+WAL or `wal_checkpoint(FULL)`. Retain this disagreement; automatic checkpoint frequency does not constitute a verified backup result. |
| Encryption and access | SQLCipher AES-256, application-user-only permissions on database/WAL and directory, TLS even on a LAN, encrypted backups, locked server room, full-disk encryption for servers/workstations, and minimum-necessary access. |
| Application authorization | Roles: doctor, nurse, receptionist, admin; log access. The source makes HIPAA claims about encryption/auditing, retained as source compliance context rather than a compliance determination. |
| Query performance | Index WHERE/JOIN/ORDER BY/GROUP BY columns; `PRAGMA optimize` (source suggests daily) or `ANALYZE`; `EXPLAIN QUERY PLAN`; avoid N+1/full scans using joins/batches; prepared statements; tune cache; `WITHOUT ROWID` for composite keys such as patient/encounter. |
| Maintenance/data handling | VACUUM after large deletions to reclaim/defragment; UTC timestamps as consistent ISO 8601 or Unix integers; one SQLite connection per thread or a lock-protected pool. |
| Large documents/images | Store X-rays/scans in filesystem/object storage and retain paths. Source BLOB limit claim: up to 1 GB, with larger backups/performance costs. |
| Growing WAL | Check disabled/failing checkpoints and long SELECTs; source suggests idle-time FULL/RESTART and disposing connections. |
| `.db-shm` permissions | Participating processes need access to the database directory; ensure the intended app users can read/write it. |
| Busy/lock errors | Shorten writes, set 3–5 s wait (at least 3,000 ms for the 20-user recipe), retry/backoff, and serialize competing writers where needed. |
| Capacity validation | Source suggests simulating 20 clients against the application API using `wrk`/`k6`; no such work was performed here. |

### Differences retained from the original sources

- `cache_size=-20000`: the WAL note calls this 20,000 pages / **80 MB**, while the EMR note calls it **20 MB**. Both annotations and original code comments are preserved; they should not be treated as one consistent definition.
- `synchronous`: source modes are OFF/NORMAL/FULL, with FULL described as per-transaction fsync and OFF as unsafe. The WAL note distinguishes OS/app crash safety from power-loss durability; the EMR note uses broader “safe in WAL” wording. Preserve the durability distinction instead of claiming universal safety.
- WAL cleanup: the source says a successful checkpoint clears/truncates WAL to zero and that frequent automatic checkpoints ensure zero stale data. These are retained source claims; actual completion/truncation behavior was not validated.
- The source compares PostgreSQL WAL (crash recovery, PITR, streaming replication) with MariaDB/MySQL binlog (logical changes, replication/PITR) and InnoDB physical redo. Its simplified “WAL before commit / binlog after commit” explanation remains source context, not a verified ordering specification.

<a id="guide-section-8"></a>

## Original transition reference

<a id="guide-section-9"></a>

## 12. Migration Strategy from SQLite to PostgreSQL/MySQL

If you start with SQLite but later outgrow it (e.g., more than 20 users, multiple sites, heavy write load), you can migrate to a client‑server database relatively easily because both use SQL.

Steps:

1. **Export schema**: Use `.schema` or a migration tool to generate DDL for the target database.
2. **Adjust data types**: SQLite's dynamic typing differs; map INTEGER to appropriate types (BIGINT, INT, etc.).
3. **Export data**: Use `.dump` or a custom script to generate INSERT statements or CSV.
4. **Import into new database**.
5. **Test** thoroughly.
6. **Switch application connection string**.

Tools like **pgloader** can automate the conversion from SQLite to PostgreSQL.


<a id="guide-section-10"></a>

## Literal command and API reference

Saved filenames: `your_database.db`, `your_database.db-wal`, `your_database.db-shm`. Source C-API persistence reference: `SQLITE_FCNTL_PERSIST_WAL`. Connection methods: `create_engine()`, `session.close()`, and `engine.dispose()`.

Source command spellings: `PRAGMA foreign_keys = ON;`, `PRAGMA optimize;`, `ANALYZE;`, `PRAGMA cache_size = -20000;`, `PRAGMA wal_autocheckpoint = N;`, `PRAGMA wal_autocheckpoint = 1000;`, `PRAGMA wal_checkpoint(FULL)`, and `PRAGMA wal_checkpoint(RESTART)`. The 20-user recipe's minimum timeout is `3000` ms. Backup entry point: `sqlite3_backup_init()`.

JSON functions: `json_extract()`, `json_set()`, `json_insert()`, `json_replace()`, `json_each()`, `json_type()`, `json_valid()`.

<a id="guide-section-11"></a>

## Complete source examples

Examples and their code comments are preserved verbatim.

<details>
<summary>4.2 Manual Checkpoints (`PRAGMA wal_checkpoint`)</summary>

```python
from sqlalchemy import text
session.execute(text('PRAGMA wal_checkpoint(PASSIVE)'))
session.commit()
```

</details>

<details>
<summary>SQLAlchemy Code for Your Clinic</summary>

```python
from sqlalchemy import create_engine, event
from sqlalchemy.pool import NullPool

# 1. Create your engine
# If you want the WAL file to close immediately when the app exits, use NullPool.
# If you use the default QueuePool, connections stay open and the .wal file persists.
engine = create_engine(
    'sqlite:///clinic.db',
    poolclass=NullPool  # Optional: ensures connections close immediately, forcing a checkpoint on exit.
)

# 2. The event listener that runs on every new connection
@event.listens_for(engine, 'connect')
def configure_wal_mode(dbapi_connection, connection_record):
    """
    This function runs automatically when SQLAlchemy creates a new database connection.
    It sets up WAL mode and all optimal performance/safety settings.
    """
    # Step A: Enable WAL mode
    dbapi_connection.execute('PRAGMA journal_mode=WAL')
    
    # Step B: Set safety to NORMAL (best performance for WAL)
    dbapi_connection.execute('PRAGMA synchronous=NORMAL')
    
    # Step C: Set timeout to 5 seconds (users never see "database is locked")
    dbapi_connection.execute('PRAGMA busy_timeout=5000')
    
    # Step D: Set memory cache (80 MB cache = 20,000 pages * 4KB)
    dbapi_connection.execute('PRAGMA cache_size=-20000')
    
    # Step E: Store temporary tables in memory (faster, less disk I/O)
    dbapi_connection.execute('PRAGMA temp_store=MEMORY')
    
    # Step F: Memory-map the database for faster reads (256 MB)
    dbapi_connection.execute('PRAGMA mmap_size=268435456')
    
    # Step G: AUTO-CHECKPOINT CONFIGURATION - CHOOSE ONE:
    
    # OPTION 1: "Zero Stale Data" (Recommended for your clinic)
    # Merges the WAL back into the main .db file after EVERY write.
    # With 3 users clicking, the ~5ms latency is completely invisible.
    dbapi_connection.execute('PRAGMA wal_autocheckpoint=1')
    
    # OPTION 2: "Maximum Performance" (Use if you don't care about the .db being stale)
    # Leaves the default threshold. The WAL merges only when it hits 4MB.
    # This batches ~100 updates into one disk sync, slightly reducing disk wear.
    # dbapi_connection.execute('PRAGMA wal_autocheckpoint=1000')  # This is the default, comment out line above.

# 3. Graceful shutdown (to ensure WAL is checkpointed and files are closed)
def shutdown_database():
    """
    Call this when your application is exiting (e.g., on system shutdown or window close).
    """
    # Dispose of the engine. If using NullPool, this closes the connection.
    # If the connection closes and it's the last one, SQLite performs a checkpoint.
    engine.dispose()

# 4. Optional: Manual checkpoint function for specific times (e.g., end of consultation)
def manual_merge(session):
    """
    Call this after a doctor finishes a full consultation, or every 5 minutes.
    Forces a merge without blocking users (PASSIVE).
    """
    session.execute(text('PRAGMA wal_checkpoint(PASSIVE)'))
    session.commit()
```

</details>

<details>
<summary>1. Increase Busy Timeout (The "Wait" Strategy)</summary>

```sql
PRAGMA busy_timeout = 10000; -- Wait 10 seconds
```

</details>

<details>
<summary>2. Use `BEGIN IMMEDIATE`</summary>

```sql
BEGIN IMMEDIATE;
-- do your updates
COMMIT;
```

</details>

<details>
<summary>3. Single-Writer Architecture</summary>

```python
import threading
write_lock = threading.Lock()

def save_patient(data):
    with write_lock:
        # Use a dedicated session/connection here
        session.add(patient)
        session.commit()
```

</details>

<details>
<summary>"Copy-Paste" Final Code (Just use this)</summary>

```python
from sqlalchemy import create_engine, event
from sqlalchemy.pool import NullPool

engine = create_engine('sqlite:///clinic.db', poolclass=NullPool)

@event.listens_for(engine, 'connect')
def setup_wal(dbapi_connection, connection_record):
    dbapi_connection.execute('PRAGMA journal_mode=WAL')       # Enable WAL
    dbapi_connection.execute('PRAGMA synchronous=NORMAL')     # Fast & safe
    dbapi_connection.execute('PRAGMA busy_timeout=5000')      # No errors
    dbapi_connection.execute('PRAGMA cache_size=-20000')      # 80MB cache
    dbapi_connection.execute('PRAGMA temp_store=MEMORY')      # Fast temps
    dbapi_connection.execute('PRAGMA mmap_size=268435456')    # Fast reads
    dbapi_connection.execute('PRAGMA wal_autocheckpoint=1')   # ZERO STALE DATA

def shutdown():
    engine.dispose()  # Clean close
```

</details>

<details>
<summary>3.2 Write-Ahead Logging (WAL) Mode</summary>

```sql
PRAGMA journal_mode = WAL;
```

</details>

<details>
<summary>3.3 Concurrency and Busy Timeout</summary>

```sql
PRAGMA busy_timeout = 5000; -- wait up to 5 seconds
```

</details>

<details>
<summary>3.4 JSON Support Within SQLite</summary>

```sql
CREATE TABLE clinical_notes (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    note_json TEXT,
    note_date TEXT GENERATED ALWAYS AS (json_extract(note_json, '$.date')) STORED
);
CREATE INDEX idx_note_date ON clinical_notes(note_date);
```

</details>

<details>
<summary>5.2 Multiple Clinics with 20 Users: Scaling Considerations</summary>

```python
import sqlite3
import threading

write_lock = threading.Lock()

def execute_write(query, params):
    with write_lock:
        conn = sqlite3.connect('emr.db', timeout=5)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA busy_timeout=5000")
        try:
            cur = conn.execute(query, params)
            conn.commit()
            return cur.lastrowid
        finally:
            conn.close()
```

</details>

<details>
<summary>7.3 Storing Unstructured Data</summary>

```sql
CREATE TABLE encounter_notes (
    id INTEGER PRIMARY KEY,
    encounter_id INTEGER REFERENCES encounters(id),
    note_text TEXT,
    note_json TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

</details>

<details>
<summary>8.2 Audit Trail</summary>

```sql
CREATE TRIGGER audit_patients_update
AFTER UPDATE ON patients
BEGIN
    INSERT INTO audit_log (user_id, action, table_name, record_id, old_values_json, new_values_json, timestamp)
    VALUES (current_user_id, 'UPDATE', 'patients', OLD.id, json_object('first_name', OLD.first_name, 'last_name', OLD.last_name), json_object('first_name', NEW.first_name, 'last_name', NEW.last_name), datetime('now'));
END;
```

</details>
