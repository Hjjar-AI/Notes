# Move a Django app from SQLite to a server database

Use this when a project needs a server database, multiple application workers, or a shared cache. Decide separately whether the objective is a fresh deployment or a migration that retains existing records. Inventory uploads, users, permissions, in-flight jobs and database-backed application state before changing the target.

## Review contract differences

- Inspect migrations, indexes, conditional uniqueness, collation, JSON and raw SQL against the selected engine. Run an isolated schema rehearsal and check that every required invariant exists afterward. A feature that silently omits a constraint needs a replacement or a different database.
- Check locks using separate connections and the intended deployment engine. Django's `select_for_update()` has no effect on SQLite. On an engine that supports it, exercise it inside the intended transaction and verify concurrent writes, stale requests and rollback. [Django database notes](https://docs.djangoproject.com/en/dev/ref/databases/) · [Django QuerySet locking](https://docs.djangoproject.com/en/dev/ref/models/querysets/#select-for-update)
- List state held in caches, including permissions, counters, sessions and rate limits. Django's local-memory cache is per process. A shared cache changes what workers can see. Exercise invalidation and concurrent requests across workers, and verify the app's behavior when a cache entry is evicted or the service restarts. Keep authoritative data in durable storage. [Django cache framework](https://docs.djangoproject.com/en/dev/topics/cache/)

## Rehearse the data path

1. Record the source revision, application settings profile, database and enabled writers. Preserve a coherent source backup and the matching uploaded files. Use isolated settings for a rehearsal.
2. Apply the schema to a fresh target. For a data transfer, choose an explicit export/import contract and verify identities, dependencies, loaded record counts, attachments, timestamps, uniqueness and application access. A model fixture has its own field and manager semantics. Verify it covers the records and relationships the app needs. [Django serialization](https://docs.djangoproject.com/en/dev/topics/serialization/)
3. Exercise the features that depend on database semantics and cross-worker cache state. Include permissions, repeated writes, stale revisions, job ownership, restart, and at least one end-to-end read/write.
4. Set a cutover boundary for old and new writers. Define when rollback can reuse the original state and how to reconcile writes accepted on the new target. Recheck the active database and cache from the actual service context.

The [MariaDB and Memcached walkthrough](../../backend/databases/django-sqlite-to-mariadb-and-memcached.md) (used in Quiz) shows why a fresh bootstrap, selective data transfer, and regression verification need separate evidence. Check the project's current documented policy for exact commands and versions. See also [coordinated rollout](../deployment/client-server-rollout.md), [PostgreSQL rehearsal](postgresql-setup-and-restore.md), and [backup design](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md).
