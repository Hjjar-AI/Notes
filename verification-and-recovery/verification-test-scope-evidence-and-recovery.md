# Verification: test scope, evidence and recovery

Prepared 15 November 2026. A project-independent approach to planning checks and reporting what they establish. This document defines no automatic permission to build, test, access a device or modify a remote service.

## Define the activity before starting

Agree on the relevant source revision, allowed activities, environments, resources and stop conditions. Reading source, authoring tests, compiling, executing tests, packaging, publishing and running live integrations have different effects. A request for test files can intentionally leave execution to someone else's CI run.

Track authorization by activity and environment. A hosted emulator result does not resume a stopped local build, physical-device campaign or live-service integration. Stop only the activity that was stopped; preserve its checkpoint and continue independent authorized work.

Before writing fixtures, inspect current production constructors, data/result contracts, authorization checks and cleanup semantics. Finish an agreed test batch before its first run. Prefer existing interfaces/observable checkpoints to speculative production test hooks. Changes needed solely for a new seam should be explicit decisions.

## Match the check to the claim

| Evidence | What it can establish | What it cannot establish alone |
| --- | --- | --- |
| Source review | Observed implementation and likely paths | Successful compilation/runtime behavior |
| Syntax/configuration check | Parsable source and selected structural invariants | Working external actions, permissions or complete execution |
| Compilation | Compatibility of the compiled source/configuration | Correct behavior or successful installation |
| Unit test execution | The specific tested semantics under its fixture | Device/provider/network behavior absent from the fixture |
| Instrumentation execution | Selected behavior on the recorded target | Every device/API or human acceptance |
| Artifact inspection | Package/version/signature/structure of those bytes | Successful installed update or preserved user data |
| Screenshot/semantics review | Captured appearance or exposed UI semantics | Spoken screen-reader use, print quality or all interaction paths |
| Human acceptance | The actual scenario assessed by that person | Unperformed scenarios or later changed source |

Label user-reported completion separately from independently inspected original results. Source inventories, class names and lexical checks do not prove declaration/branch coverage.

## Count what was actually selected and executed

Keep separate counts for unique methods, parameterized cases, semantic scenarios, invocations across flavors/APIs, executed outcomes and phase calls. Running one UI method in three themes on two APIs is six invocations, not six independent method declarations.

Reconcile workflow selectors with test declarations and public reports. A green packaging job can compile tests without running them. A runner that executes an explicit selection does not exercise every test in the APK. Missing instrumentation, incomplete transcripts and interrupted hosts remain unavailable or incomplete evidence rather than app passes.

When changing a selector, update matching workflow descriptions, literal policy expectations and usage documentation together. Do not rewrite historical pass counts to match the new selection.

## Build meaningful fault and concurrency cases

Prove the intended precondition before asserting recovery: a write started, a response was lost, a network read paused, resource pressure existed, or the target process actually terminated. A callback that never fired does not test the boundary named in the method.

Use fake transports with realistic identities and upload/write/read-back state. A timeout may occur after a remote mutation succeeded. Assert mutation counts, durable attempts, pending work, history and retained user data, not only a success/error label.

For asynchronous UI/Flow checks, await committed state and relevant emissions. Scroll lazy content before asserting visibility and establish keyboard/locale/font prerequisites. Diagnose synchronization before extending timeouts. Never relax the behavioral assertion solely to turn a failure green.

Resource tests should observe the pressure and release they claim. Do not infer low-memory handling from arbitrary allocation or assume garbage collection reclaimed a fixture. A passed small file does not establish support for every file below a format cap.

## Distinguish interruption boundaries

| Boundary | Required interpretation |
| --- | --- |
| Coroutine cancellation | Cooperative cancellation at observed suspension/checkpoints |
| Forced process termination | Verify the owned process stopped, then verify recovery in a fresh process |
| Controlled heap/storage pressure | Record the actual imposed resource condition |
| OS low-memory termination | Requires evidence that the OS caused that termination |
| Device power loss | Different boundary from cancellation or a process kill |

Do not present one row as evidence for another. Record which interruption points remain unavailable.

## Own resources before mutation and cleanup

For devices, bind commands to the intended serial and verify the expected physical device or owned ephemeral emulator. Record package, signer, artifact, UID/install identity and run ownership before installing or mutating. A package name alone does not prove ownership.

For remote services, identify which messages, objects, namespaces or accounts the run may create/change. Never uninstall, clear data, wipe storage or revoke credentials merely to bypass an unexpected conflict. Recheck ownership before delayed cleanup and retain cleanup failures accurately.

A test helper should fail before effects when prerequisites are absent. Private credentials belong in protected local/CI storage, not source, fixture APKs, logs or public failure artifacts. Clearly designated public crypto fixtures are a different category.

## Preserve evidence and resume selectively

Keep a compact manifest of essential public evidence with source/artifact/device/run provenance and public hashes. Retain original per-case failures/interruption records, fresh results, useful previews and reference mappings. Do not hash protected credentials or expose private findings to fill an inventory.

Before cleanup, follow references and confirm retained evidence is still present and matches its public identity. Prune only known unused/redundant generated files. Preserve unique downloads, keys, counters, credentials and reusable tooling.

Keep valid passes unless relevant changes invalidate them. On resume, run failed/unexecuted cases and affected checks rather than repeating everything after every interruption. A later success does not erase the original failure or turn an old report into evidence for new source.

## Compare client and environment claims

Verify positive and negative cases on the same scoped artifact. For a client that spans native, web or desktop, keep contract fixtures and live transport tests individually identifiable. A local in-memory demo can establish the presentation path. A provider-backed import, installed update or cross-client delivery needs the corresponding provider, baseline or independent client. Capture provider grants, ownership and cleanup only where the test needs them. (Examples: ShiftReport cross-client checks, Aqaqeer, Clinic.)

## A compact result record

Record: objective; source/dirty-state identity; artifact/version/signer; environment/target ownership; selected methods/scenarios; started/completed/passed/failed/skipped/unexecuted counts; original result locations; cleanup outcome; and remaining limits.

Keep requirements, implementation mechanisms, remaining work and executed evidence in distinct canonical documents. Static completion, runtime completion and human acceptance should be readable separately without reconstructing a chronological conversation.

Related: [GitHub Actions](../git/github-actions/github-actions-builds-artifacts-and-releases.md), [backup/recovery design](encrypted-backups-format-and-recovery-design.md).

## Testing real process death from the host

An in-process exception does not prove recovery from a killed app. For a restore, export or multi-step write:

1. Name the checkpoints: before and after the journal, activation, each commit and cleanup, plus inside an open transaction. Include a no-kill control and a repeated-death case.
2. The test pauses at a checkpoint and writes a marker with a unique event ID and its PID and UID.
3. The host checks that the PID, UID, start time and package belong to the isolated test app, then requests the kill. Recheck identity immediately before it.
4. Confirm that the process is gone and that the run did **not** end normally.
5. Verify twice from cold starts, in different processes, then clean up as its own recorded phase.

Where the host may not signal the process, the test can kill itself after the host's check. List unexecuted scenarios, and select only failed or unexecuted ones when resuming.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*

## Owned resources on phones and test services

- Refuse to start if the test package, demo package or a pinned test message already exists: you do not own it.
- Record the installed identity (UID, path, install and update times) and recheck it before uninstalling.
- Record every message ID the run creates and delete only those.
- Push a test credential file with mode 600, remove it first in cleanup, and make each cleanup step independent so one failure cannot skip the rest.
- Save system settings such as font scale and rotation, restore them in `finally` and record whether they match.
- Before tapping or capturing, check that your app has focus.
- Store source hashes, the exact command, the log and only reports newer than the run's start.
- Do not rely on `assert` for safety checks or verifiers: `python -O` removes it.

After retries, [reconcile the JUnit reports](../tools/testing/README.md) instead of adding the runs together.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*

## Keep retained evidence findable

Keep one manifest with run IDs, source revisions and public hashes. When old reports are moved, compressed or deduplicated, record the mapping from the original path and provide a small resolver, so older receipts still work. Record retirements with their checksums, and name the later passing run beside a resolved failure. Keep credentials outside the evidence index.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*
