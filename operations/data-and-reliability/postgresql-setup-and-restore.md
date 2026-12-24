# PostgreSQL setup and restore

## Choose the target before configuring the app

Decide whether you are connecting to an existing deployment or creating an isolated database. Confirm the server host, database, role, owner, allowed extensions and TLS mode from the project configuration. Trace environment loading through the service, terminal and migration processes. Two processes started from the same checkout can load different databases.

Use a dedicated application role with the needed privileges. A migration role may need additional schema permissions. Keep credentials in a protected environment file or secret store. Document variable names and use synthetic values in examples. Inventory backup needs such as uploads, extension dependencies and cluster-level roles alongside the database.

## Diagnose one boundary at a time

| Symptom | What to inspect |
| --- | --- |
| Refused connection or timeout | Service state, destination address/port, network route, firewall and socket versus TCP selection |
| Authentication or TLS error | Effective user, credential source, server access rule, CA and hostname |
| Missing database or schema | Environment and connection target first, then role permissions and migration inventory |
| Works in the terminal only | Compare service account, working directory, environment file and dependency interpreter |
| Local tests pass but production behavior differs | Confirm test backend and PostgreSQL-specific semantics such as locking, constraints and transaction isolation |

Check the current connection in a synthetic or approved environment before running migrations.

```sh
psql --dbname=app_rehearsal --command='SELECT current_database(), current_user;'
```

For Django, compare the migration plan with the intended source revision and database. Package/source checks can establish that a migration exists. Applying it, validating deployed API behavior and rolling back are separate checks.

## Rehearse a restore

Use a fresh database under the intended PostgreSQL version with a least-privilege role, using synthetic or explicitly approved non-production data. These examples assume both database names already exist and the connection settings select the intended server.

```sh
pg_dump --format=custom --file=app-rehearsal.dump app_rehearsal
pg_restore --list app-rehearsal.dump
pg_restore --exit-on-error --dbname=app_restore_check app-rehearsal.dump
```

A custom archive can be inspected before executing it. Review the source and the archive before restoring from another owner, since a restore can execute SQL. Restore cluster-level roles, tablespaces and external files through their separate contracts. Check row counts, representative reads and writes, expected permissions and app startup afterward. Record restore duration and recovery cut-off. For ongoing production recovery, choose the mechanism based on recovery time, data loss tolerance and point-in-time requirements. [PostgreSQL pg_dump reference](https://www.postgresql.org/docs/current/app-pgdump.html) · [PostgreSQL pg_restore reference](https://www.postgresql.org/docs/current/app-pgrestore.html)

Project sources for the setup and migration patterns include [Mukhtabir PostgreSQL setup](../../../IT%20Projects/Mukhtabir/backend/docs/guides/POSTGRESQL_SETUP.md) and [Clinic setup and hosting](../../../IT%20Projects/Clinic/backend/docs/setup.md). The example commands are illustrative.
