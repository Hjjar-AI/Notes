# Deployment and operations

| Task | Guide |
| --- | --- |
| Configure an existing database, create an isolated test database or rehearse restore | [PostgreSQL setup and restore](data-and-reliability/postgresql-setup-and-restore.md) |
| Deploy a Python web app with private state, TLS, and a recovery path | [Host and update a web app](deployment/host-and-update-python-web-app.md) |
| Move from SQLite to a server database and verify cross-worker cache behavior | [SQLite to a server database](data-and-reliability/sqlite-to-server-database.md) |
| Coordinate a schema, API and client change | [Client-server rollout](deployment/client-server-rollout.md) |
| Verify the exact Windows/Linux artifact that will be distributed | [Release bundle verification](deployment/verify-release-bundles.md) |
| Package a GUI or local web client for Windows | [Windows executable packaging](deployment/windows-packaging.md) |
| Run an app and its database in containers | [Docker and Compose essentials](deployment/docker-and-compose-essentials.md) |
| Add logging, rotation, health checks and alerts | [Logging and monitoring basics](server-administration/logging-and-monitoring-basics.md) |
| Keep a service running or schedule a job on Linux | [systemd services and timers](../systems/linux/systemd-services-and-timers.md) |
| Build a new server in a sensible order | [New Linux server checklist](server-administration/new-linux-server-checklist.md) |
| Check that a server is hardened | [Server hardening checklist](server-administration/server-hardening-checklist.md) |
| Store, pass and rotate credentials | [Secrets management](server-administration/secrets-management.md) |
| Plan backups and rehearse a restore | [Backup strategy and restore rehearsal](server-administration/backup-strategy-and-restore.md) |
| Copy a unit file, Nginx block, Compose file or workflow | [Templates](../tools/templates/README.md) |

See [Verification and recovery](../verification-and-recovery/README.md) for evidence and recovery, and the [main index](../README.md) for other topics.

## Notes and guides

- [Concurrency - Correctness, Rate Limits, and Capacity](data-and-reliability/concurrency-and-capacity-planning.md)
- [Data Imports - Identity, Review, and Editorial Provenance](data-and-reliability/data-imports-and-editorial-provenance.md)
- [Notifications and Scheduled Jobs - Delivery Guarantees](data-and-reliability/notifications-and-scheduled-jobs.md)
- [Synchronization - Reviewed Snapshot Publication](data-and-reliability/reviewed-snapshot-publication.md)

## Related topics

- [Deployment Notes](deployment/README.md)
- [Hosting References](hosting-providers/README.md)
- [Nginx](nginx/README.md)

## All files in this folder

- 📁 [Data and reliability](data-and-reliability/README.md) (6 files)
- 📁 [Deployment](deployment/README.md) (9 files)
- 📁 [Hosting providers](hosting-providers/README.md) (2 files)
- 📁 [Nginx](nginx/README.md) (16 files)
- 📁 [Server administration](server-administration/README.md) (5 files)
