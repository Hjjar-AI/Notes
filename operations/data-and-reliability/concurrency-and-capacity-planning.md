---
title: Concurrency - Correctness, Rate Limits, and Capacity
---

# Concurrency - Correctness, Rate Limits, and Capacity

[Backend index](../../backend/README.md) · [Write preconditions](../../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes)

Separate registered accounts, signed-in users, actively requesting users, concurrent HTTP requests, occupied application workers and database connections. A transaction race check or an installed connection limit does not establish supported user capacity.

## Correctness boundaries

Use the right database semantics: sequential SQLite/rollback checks do not prove PostgreSQL/MariaDB row-lock behavior. A backend accepted by a configuration parser may still lack the app's required locking, administration or restore support.

Lock actors/parents/children in a consistent order, re-read permissions and state after acquiring locks, and keep critical uniqueness/identity invariants in constraints. Broad imports, multi-parent reassignment, tag-tree changes, account disable/renewal and shared-row counters can create interleavings beyond an individual endpoint. ORM hooks alone do not cover arbitrary bulk/CAS writers; review all reachable writers.

A busy flag or application mutex coordinates only its actual scope. Cross-process/host gates need a shared mechanism with tested semantics. Connection/statement/lock/deadlock timeouts are different controls; a test-only timeout is not a deployed setting. An expected stale-write or lock-timeout rejection should leave no partial side effects and should not block unrelated actors indefinitely.

## Keep slow preparation outside long locks

For a bounded snapshot/pack: capture locked identities/content briefly, do expensive image reads/encoding/signing outside the transaction, then re-lock and compare fresh actor/grants, eligibility, references, content and quota before final issuance. A failed revalidation must not consume grants or replace old usable material.

A database snapshot of an image filename does not guarantee immutable storage bytes if another writer replaces that file at the same name. Decide immutable content addressing/versioning or coordinated storage semantics explicitly. Source-level shorter lock scope does not establish measured latency improvement or total deadlock freedom.

## Request capacity model

For a simple pool of synchronous workers:

```text
modeled request budget/second = workers × chosen utilization ÷ average occupied time/request
modeled active users = request budget/second × average seconds between requests/user
```

Illustration only: **3 workers**, **50% assumed utilization**, evenly spaced traffic and unchanged request costs:

| Assumed occupied time | Modeled requests/s | One request/user/10s | One request/user/30s |
| ---: | ---: | ---: | ---: |
| 0.10s | 15 | 150 | 450 |
| 0.25s | 6 | 60 | 180 |
| 0.50s | 3 | 30 | 90 |
| 1.00s | 1.5 | 15 | 45 |

These are arithmetic assumptions from the source report, not observed capacity or a recommended deployment size. Include polling, clock/status reads, API fanout, retries and exports in per-user cadence. A single action making three requests consumes three request slots. Slow exports, cache/auth costs, contention and other processes change the model.

Bursts queue even when average traffic looks small: 90 simultaneous constant-cost 0.5s requests would take about 15s to drain through three available workers before additional overhead/contention. Direct service threads bypass that HTTP queue and cannot benchmark it.

## Connections and throttles

A cluster's connection budget is shared by databases, roles, maintenance and other clients. Reserved slots, pools, per-process connections and worker count must be accounted for. “100 max connections with three reserved” does not mean 97 simultaneous users. A successful 16-worker transaction burst is not a configured 16-user maximum or proof of saturation capacity.

Requests/hour and concurrency limits are different. A non-atomic cache read/write throttle can admit competing requests beyond a nominal rate; process-local cache checks do not establish cross-worker Memcached/Redis behavior or a strict abuse ceiling. Do not present an approximate throttle as a semaphore.

## Measure the actual deployment

Under approved isolated load scope, measure realistic mixed operations and distinct users, bursts/steady traffic, p50/tail latency, errors, lock waiting, worker queues, database/cache usage and resource pressure. State runtime, topology, revision, dataset, substitutions, skipped cases and the maximum **actually exercised** concurrency. Unmeasured branches/uncovered lines are opportunities for further verification, not automatic production defects.

No load, service, database connection or suite was run during this documentation extraction. The source report's historical bounded PostgreSQL scenarios and conditional estimates remain in the [source map](../../library/guide-sources-and-checks.md#historical-project-extraction).
