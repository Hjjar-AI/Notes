# Coordinate a client, API and database rollout

Identify the contract first. Trace a changed field from persisted storage through migrations, service/serializer, API response, client state and display. Include offline readers and already-installed clients. Keep the accepted compatibility policy in the adopting project. Some deployments support a transition window, while others require matching releases.

| Review | Record |
| --- | --- |
| Database | Required schema and migration revision, target host/database, preflight and restore route |
| API | Accepted and rejected payloads, authorization, version checks and error shape |
| Client | Release/revision, minimum server capabilities, affected offline drafts/queues and upgrade behavior |
| Deployment | Activation order, actual revisions deployed, rollback or roll-forward conditions and smoke checks |

Rehearse on an isolated database matching the intended engine. Check the old data shape, required upgrade, and representative reads and writes. A green source or SQLite result covers its own environment. Record PostgreSQL locking/concurrency and client/API integration separately when those behaviors matter. For a coordinated cutover, define what happens to an incompatible client or partially applied rollout before changing the schema. Confirm which versions are active after the switch.

Read the adopter's exact migration preflight and authorization. The shared [PostgreSQL guide](../data-and-reliability/postgresql-setup-and-restore.md) covers target identification and restore rehearsal. The [durable writes guide](../../verification-and-recovery/durable-writes-and-offline-recovery.md) covers queued intent and reconciliation during upgrade. Source patterns include [Mukhtabir schema and rollout](../../../IT%20Projects/Mukhtabir/backend/docs/contracts/schemaReadiness.md), [Clinic backend automation](../../../IT%20Projects/Clinic/backend/docs/automation.md), and [Git coordination](../../git/coordinating-multiple-repositories.md).
