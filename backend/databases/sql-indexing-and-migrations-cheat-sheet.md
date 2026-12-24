# SQL indexing and migrations cheat sheet

Examples use PostgreSQL syntax unless marked. SQLite differs in places; see [SQLite concurrency, WAL, JSON, and EMR](sqlite-concurrency-wal-json-and-emr.md). Choosing an engine is covered in [Database choice for Django](database-choice-for-django.md).

- [Find slow queries](#find-slow-queries)
- [Index types and when to use them](#index-types-and-when-to-use-them)
- [Composite and partial indexes](#composite-and-partial-indexes)
- [Django query patterns](#django-query-patterns)
- [Safe migrations](#safe-migrations)
- [SQLite notes](#sqlite-notes)
- [Backups before schema changes](#backups-before-schema-changes)

## Find slow queries

```sql
EXPLAIN ANALYZE
SELECT * FROM visits WHERE patient_id = 42 ORDER BY visit_date DESC LIMIT 20;
```

`EXPLAIN` shows the plan. `EXPLAIN ANALYZE` also **executes** the statement and reports actual times, so run it on a copy or wrap data-changing statements in a transaction you roll back.

| Plan node | Meaning |
| --- | --- |
| `Seq Scan` | Reads the whole table. Fine for small tables, a warning on large ones. |
| `Index Scan` / `Index Only Scan` | Uses an index (the second avoids reading the table) |
| `Bitmap Heap Scan` | Index finds many matches, then table pages are fetched in batches |
| `Sort` with high cost | An index matching the `ORDER BY` might remove it |

Compare estimated and actual row counts. A big mismatch suggests stale statistics: run `ANALYZE tablename;`. Enable `pg_stat_statements` to find the queries that cost the most in total, not just the slowest single one.

## Index types and when to use them

| Type | Best for | Example |
| --- | --- | --- |
| B-tree (default) | Equality, ranges, sorting | `CREATE INDEX ON visits (visit_date);` |
| Unique | Enforcing uniqueness | `CREATE UNIQUE INDEX ON users (lower(email));` |
| Hash | Equality only. Rarely better than B-tree. | |
| GIN | `jsonb`, arrays, full-text search | `CREATE INDEX ON docs USING gin (data);` |
| GiST | Geometric and range data | |
| BRIN | Huge tables ordered by insertion, such as timestamps | |

Every index speeds some reads and slows writes and uses disk. Add one for a measured problem, not by habit, and drop indexes that no query uses (check `pg_stat_user_indexes`).

## Composite and partial indexes

**Column order matters.** An index on `(patient_id, visit_date)` helps queries that filter on `patient_id`, or on `patient_id` and `visit_date`. It does not help a query that filters on `visit_date` alone. Put equality columns first, then the range or sort column.

```sql
CREATE INDEX visits_patient_date_idx ON visits (patient_id, visit_date DESC);
```

A **partial index** covers only the rows you query:

```sql
CREATE INDEX visits_open_idx ON visits (patient_id) WHERE status = 'open';
```

An **expression index** supports a function in the filter:

```sql
CREATE INDEX users_email_lower_idx ON users (lower(email));
-- used by: WHERE lower(email) = 'a@example.com'
```

Things that prevent index use: a function on the indexed column in the filter (without a matching expression index), a leading wildcard (`LIKE '%abc'`), and comparing mismatched types.

## Django query patterns

| Problem | Fix |
| --- | --- |
| N+1 queries across a foreign key | `select_related("patient")` |
| N+1 across many-to-many or reverse relations | `prefetch_related("visits")` |
| Loading columns you do not need | `.only("id", "name")` or `.values_list(...)` |
| Counting rows | `.count()`, not `len(queryset)` |
| Existence check | `.exists()` |
| Large updates | `.update(...)` or `bulk_create(..., batch_size=500)` |
| Spotting duplicates in development | Log SQL with `django.db.backends` at `DEBUG`, or assert query counts in tests |

Declare indexes on the model so migrations track them:

```python
class Visit(models.Model):
    patient = models.ForeignKey("Patient", on_delete=models.CASCADE)
    visit_date = models.DateField()
    status = models.CharField(max_length=20)

    class Meta:
        indexes = [
            models.Index(fields=["patient", "-visit_date"], name="visit_patient_date_idx"),
        ]
```

Foreign keys get an index automatically in Django. Cache expensive but stable results; see [Django caching](../caching/django-caching.md). For traffic and queue behavior see [Django ORM, traffic spikes and request queuing](../django/django-orm-traffic-spikes-and-request-queuing.md).

## Safe migrations

On a live database, assume old and new application code run against the schema at the same time during a deploy. Make each step backward compatible.

| Change | Safe approach |
| --- | --- |
| Add a column | Add it nullable or with a safe default. Backfill in batches. Add `NOT NULL` or a constraint afterward. |
| Rename a column | Add the new column, write to both, backfill, switch reads, then drop the old one in a later release |
| Drop a column | First deploy code that no longer uses it, then drop it in a later release |
| Add an index on a busy table | `CREATE INDEX CONCURRENTLY` (not inside a transaction block) |
| Add a foreign key or check | Add it `NOT VALID`, then `VALIDATE CONSTRAINT` separately |
| Change a column type | Prefer add, copy, switch, drop. A direct `ALTER TYPE` can rewrite and lock the table. |

```sql
CREATE INDEX CONCURRENTLY visits_status_idx ON visits (status);

ALTER TABLE visits ADD CONSTRAINT visits_patient_fk
  FOREIGN KEY (patient_id) REFERENCES patients (id) NOT VALID;
ALTER TABLE visits VALIDATE CONSTRAINT visits_patient_fk;
```

In Django, `django.contrib.postgres.operations.AddIndexConcurrently` creates an index concurrently; the migration must set `atomic = False`. Use `RunPython` for data backfills and make them restartable. Inspect the SQL before applying:

```bash
python manage.py makemigrations --check --dry-run    # fails if model changes lack a migration
python manage.py sqlmigrate app 0007                 # print the SQL for a migration
python manage.py migrate --plan                      # list what would run
```

For moving between engines see [SQLite to a server database](../../operations/data-and-reliability/sqlite-to-server-database.md). For coordinated schema, API and client changes see [Client-server rollout](../../operations/deployment/client-server-rollout.md).

## SQLite notes

- `ALTER TABLE` is limited. Django rebuilds the table behind the scenes for many changes, which can be slow on large tables.
- `CREATE INDEX` works the same way, but there is no `CONCURRENTLY`.
- Enable WAL mode for better read and write concurrency: `PRAGMA journal_mode=WAL;`.
- Use `PRAGMA foreign_keys=ON;` in every connection, since it is off by default.
- Use `EXPLAIN QUERY PLAN SELECT ...` to see index use.

## Backups before schema changes

Take and **test restoring** a backup before any irreversible change. A backup that has never been restored is not yet evidence. The procedure and rehearsal are in [PostgreSQL setup and restore](../../operations/data-and-reliability/postgresql-setup-and-restore.md). For PostgreSQL:

```bash
pg_dump --format=custom --file=app-before-migration.dump app
pg_restore --list app-before-migration.dump | head
```

[Databases index](README.md)
