# Backup strategy and restore rehearsal

A backup is evidence only after a restore has worked. This page is the planning layer; the database procedure is in [PostgreSQL setup and restore](../data-and-reliability/postgresql-setup-and-restore.md), and encrypted archive design is in [Encrypted backups](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md).

- [Decide what to protect](#decide-what-to-protect)
- [The 3-2-1 rule](#the-3-2-1-rule)
- [Set recovery targets](#set-recovery-targets)
- [What to back up](#what-to-back-up)
- [Tools and examples](#tools-and-examples)
- [Verify and rehearse](#verify-and-rehearse)
- [Retention](#retention)
- [Automate and monitor](#automate-and-monitor)
- [Checklist](#checklist)

## Decide what to protect

List the data that cannot be recreated: databases, uploaded files, configuration, secrets, signing keys, certificates and documentation. Code in Git is already replicated, but only if the remote is a separate system you can still reach. Rebuildable items such as installed packages and container images need a recipe, not a backup.

## The 3-2-1 rule

- **3** copies of the data (the live one plus two backups),
- on **2** different kinds of storage or media,
- with **1** copy off site, or otherwise out of reach of the same fire, theft, ransomware or account compromise.

A second folder on the same disk is not a backup. A synced cloud folder can replicate accidental deletion or encrypted ransomware files. Keep at least one copy that is **versioned or offline**, so a mistake discovered next week is still recoverable.

## Set recovery targets

| Term | Question | Example |
| --- | --- | --- |
| RPO (recovery point objective) | How much recent data can you afford to lose? | 24 hours means a nightly backup is enough |
| RTO (recovery time objective) | How long can the system be down? | 4 hours means the restore must be tested and documented |

Write them down. They decide the schedule, storage and whether you need continuous archiving instead of nightly dumps.

## What to back up

| Item | Method |
| --- | --- |
| PostgreSQL | Logical dump with `pg_dump`, or physical backups with WAL archiving for point-in-time recovery |
| SQLite | `sqlite3 app.db ".backup 'backup.db'"` or the online backup API. Do not copy the file while it is being written. See [SQLite notes](../../backend/databases/sqlite-concurrency-wal-json-and-emr.md). |
| Uploaded files | `rsync` or `restic` of the media directory |
| Configuration | `/etc/myapp`, proxy and unit files, in an encrypted archive or a private repository |
| Secrets and keys | A separate, encrypted, access-controlled copy. See [Secrets management](secrets-management.md). |
| Containers | The Compose file and named volumes. Back up the data through the database tool, not by copying a running data directory. |

## Tools and examples

PostgreSQL, compressed custom format (restorable selectively):

```bash
pg_dump --format=custom --file="app-$(date +%F).dump" app
pg_restore --list "app-$(date +%F).dump" | head      # confirm the archive is readable
createdb app_restore_test
pg_restore --dbname=app_restore_test --no-owner "app-$(date +%F).dump"
```

Keep a recovery manifest with format version, source revision, UTC creation time and file digests. Check the newest stored copy before pruning older ones. A manifest can describe the database and related files in one backup, but a rehearsal must also check that the media set matches the restored rows and that deliberate exclusions stay excluded. Use a separate rehearsal runtime with dummy integrations and check that its database path differs from production before running restore.

SQLite:

```bash
sqlite3 app.db ".backup 'app-backup.db'"
sqlite3 app-backup.db "PRAGMA integrity_check;"
```

Files with `rsync` (add `--dry-run` first; `--delete` removes files at the destination that no longer exist at the source):

```bash
rsync -a --delete /srv/myapp/media/ backupuser@backuphost:/backups/myapp/media/
```

For encrypted, deduplicated, versioned backups to a local disk or remote storage, a tool such as `restic` or `borg` handles snapshots, encryption and pruning:

```bash
restic init --repo /mnt/backup/repo
restic backup /srv/myapp/media --repo /mnt/backup/repo
restic snapshots --repo /mnt/backup/repo
restic check --repo /mnt/backup/repo
```

Install the tool and read its documentation for the version you use. **Keep the repository password separately from the repository.** Losing it makes the backups unreadable. These commands are examples, not a complete policy; test them on your own data.

## Verify and rehearse

| Check | How often | What it proves |
| --- | --- | --- |
| Backup job succeeded | Every run | The job ran. Alert on failure. |
| Archive is readable | Every run | `pg_restore --list`, `restic check`, `PRAGMA integrity_check` |
| **Restore to a clean machine or database** | At least quarterly, and after major changes | The backup contains what you need and you know the steps |
| Application starts on the restored data | Same rehearsal | The data is usable, not just present |
| Timing of the restore | Same rehearsal | Whether you meet the RTO |

Do rehearsals in isolation so they cannot touch production, as described in [isolated demos and client parity](../../verification-and-recovery/isolated-demos-and-client-parity.md). Record the date, what you restored, how long it took and what you had to improvise. Fix the runbook every time.

## Retention

A common pattern is daily backups kept for 7 days, weekly for 4 weeks and monthly for 6 to 12 months. Longer retention helps with slow-moving corruption but increases the volume of sensitive data you hold, so apply your legal and privacy obligations. For private records, delete backups on schedule too, and encrypt them.

## Automate and monitor

Run backups from a [systemd timer](../../systems/linux/systemd-services-and-timers.md#schedule-with-a-timer) or cron, write a success timestamp, and alert when the newest successful backup is older than expected: [Logging and monitoring basics](logging-and-monitoring-basics.md). A job that has silently stopped is the most common backup failure. For synchronization that must not publish unreviewed data, see [Reviewed snapshot publication](../../verification-and-recovery/durable-writes-and-offline-recovery.md#reviewed-snapshot-publication).

## Checklist

- [ ] Data inventory with owners
- [ ] RPO and RTO written down
- [ ] Three copies, two media, one off site
- [ ] At least one versioned or offline copy
- [ ] Backups encrypted, keys stored separately
- [ ] Automated, with failure and staleness alerts
- [ ] Restore rehearsed and timed, runbook updated
- [ ] Retention and deletion defined

Related: [Server hardening checklist](server-hardening-checklist.md), [Verification and recovery](../../verification-and-recovery/README.md). [Operations index](../README.md)
