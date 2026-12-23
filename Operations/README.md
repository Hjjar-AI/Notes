# Deployment and operations

| Task | Guide |
| --- | --- |
| Configure an existing database, create an isolated test database or rehearse restore | [PostgreSQL setup and restore](postgresql.md) |
| Deploy a Python web app with private state, TLS, and a recovery path | [Host and update a web app](hosting.md) |
| Move from SQLite to a server database and verify cross-worker cache behavior | [SQLite to a server database](sqlite-to-server-database.md) |
| Coordinate a schema, API and client change | [Client-server rollout](client-server-rollout.md) |
| Verify the exact Windows/Linux artifact that will be distributed | [Release bundle verification](verify-release-bundles.md) |
| Package a GUI or local web client for Windows | [Windows executable packaging](windows-packaging.md) |
| Run an app and its database in containers | [Docker and Compose essentials](docker-and-compose-essentials.md) |
| Add logging, rotation, health checks and alerts | [Logging and monitoring basics](logging-and-monitoring-basics.md) |
| Keep a service running or schedule a job on Linux | [systemd services and timers](../Systems/Linux/systemd-services-and-timers.md) |
| Build a new server in a sensible order | [New Linux server checklist](new-linux-server-checklist.md) |
| Check that a server is hardened | [Server hardening checklist](server-hardening-checklist.md) |
| Store, pass and rotate credentials | [Secrets management](secrets-management.md) |
| Plan backups and rehearse a restore | [Backup strategy and restore rehearsal](backup-strategy-and-restore.md) |
| Copy a unit file, Nginx block, Compose file or workflow | [Templates](../Tools/Templates/README.md) |

See [Verification and recovery](../Verification%20and%20Recovery/README.md) for evidence and recovery, and the [main index](../README.md) for other topics.

## Notes and guides

- [Concurrency - Correctness, Rate Limits, and Capacity](Concurrency%20and%20Capacity%20Planning.md)
- [Data Imports - Identity, Review, and Editorial Provenance](Data%20Imports%20and%20Editorial%20Provenance.md)
- [Notifications and Scheduled Jobs - Delivery Guarantees](Notifications%20and%20Scheduled%20Jobs.md)
- [Synchronization - Reviewed Snapshot Publication](Reviewed%20Snapshot%20Publication.md)

## Related topics

- [Deployment Notes](Deployment%20Notes/README.md)
- [Hosting References](Hosting%20References/README.md)
- [Nginx](Nginx/README.md)
