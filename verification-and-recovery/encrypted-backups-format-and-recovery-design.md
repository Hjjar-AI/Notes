# Encrypted backups: format and recovery design

Prepared 15 November 2026. Project-independent design guidance, not a ready-made cryptographic protocol. Select established libraries and an explicitly reviewed cryptographic contract for the application; do not copy another app's passwords, iteration counts, file limits or schema as universal defaults.

## Separate credential lifecycles

App-signing keys establish software distribution identity. Runtime device keys protect local data. Service credentials grant remote capabilities. Backup passphrases protect portable exports. These roles need separate storage, rotation, recovery and authorization rules.

A protected database copied to another installation may be unusable without its device-bound wrapping key. A portable backup needs an intentional export/import contract. Restoring application data should not accidentally restore another installation's identity, administrator authorization or replayable transport commands.

## Freeze an explicit file contract

Document envelope version, payload schema, domain/type, algorithms, KDF settings, salt/nonce/tag lengths, binary encoding, associated-data construction and canonical interpretation of required fields. Distinguish envelope version, data schema, database schema and application compatibility requirements.

Use cryptographically secure randomness and the chosen AEAD scheme's nonce requirements. Associated data should bind the intended domain/context so an authenticated file cannot be silently interpreted as another kind of object. Do not invent new algorithms or use public test keys/nonces in production.

Define exactly how passphrases become bytes. Trimming, Unicode normalization and digit substitution change credentials; do not introduce them silently. Specify any normalization deliberately and retain interoperability cases. Short numeric passwords have limited resistance to offline guessing even with a KDF.

## Treat input as untrusted through every stage

```mermaid
flowchart LR
    I[Bounded input] --> E[Validate envelope and supported parameters]
    E --> A[Authenticate and decrypt]
    A --> P[Validate payload identity and invariants]
    P --> S[Protected staging]
    S --> C[Explicit atomic activation]
```

Reject unsupported or unsafe KDF parameters before executing expensive work. Do not allow arbitrary attacker-supplied work factors. Reject ambiguous structures such as duplicate JSON member names, malformed encodings and invalid field types according to the contract.

Decrypted bytes are not trusted until authentication completes. Validate the intended data identity, compatibility, references and business invariants before changing active state. Unauthenticated input must not alter authorization, connection identity or persistent compatibility requirements.

Differentiate unsupported format, resource limits, permissions/provider failures and authentication failure without disclosing credentials or raw provider diagnostics. Wrong passwords and failed authentication should not expose unnecessary distinctions that the product does not need.

## Budget complete files and peak workspace

Define limits on actual streamed input bytes, decoded fields, nesting, records and final serialized output. Reported provider lengths and filename extensions are hints, not proof. Base64 expansion, authentication data and metadata count toward the complete file limit.

Accepting a byte size does not guarantee enough heap/storage to process it. Account for provider buffering, ciphertext/plaintext representations, parser/model data, staging and existing live state. Avoid multiple simultaneous full-file copies; use bounded operations and conservative preflight. Do not rely on catching out-of-memory failures as the normal resource strategy.

Keep staging private and protected. Do not write decrypted credentials or backups to ordinary plaintext temporary files. Close every owned stream and define cleanup/recovery for success, failure, cancellation and abandoned stages. Do not claim that every immutable/provider copy of a password was erased merely because one mutable buffer was cleared.

## Make export success meaningful

Capture a consistent export source, include the promised retained data/history and apply the documented exclusions. The export must be readable by its supported reader contract; a writer-only format acceptance is insufficient.

Validate/count complete output and require a successful destination close before reporting success or advancing a reminder/maintenance prerequisite. A partial provider file may remain after failure even when the app retains its original data. Do not truncate history silently to fit a cap; reject clearly or require an explicit retention policy established independently of export.

## Restore without destroying the recovery path

Authenticate and stage before replacing active storage. Keep original keys/data until activation commits. Use an atomic replacement boundary where possible and a durable protected journal for multi-step external/protected-storage transitions.

Persist enough identity and phase information to distinguish a retry from an already committed operation. After interruption, inspect actual protected/local/remote state before claiming rollback. Cancellation after commit cannot honestly be reported as if nothing happened.

Restored content and pending operations may conflict with newer live data. Pause automatic publication, reconcile against an authenticated live source and request current authorization under the product's rules. Never rewind a monotonic publication identity merely because a backup is older.

## Keep deletion and external state current

A restore that includes deleted user data can undo a valid privacy decision. If the system tracks durable deletion intents independently, preserve that journal across backups and restore using the current journal against validated object identity. Keep its contents minimal. Define the policy for a missing, corrupt, or newer journal, and verify that replay cannot resurrect a deleted item or affect a reused ID. Stop or isolate writers around activation.

For database-plus-files backups, verify the manifest covers only the referenced attachments and abort publication when a required file is missing. Review credentials, queued messages, session state and provider identities separately from user content. Retain the prior runtime until a staged restore and its representative checks complete. Lects documents six isolated integration tests including a disposable SQLite backup/restore drill. Its record scopes the result to the disposable environment. (Used in Lects.)

## Rotate credentials with resumable checkpoints

For an operation that can revoke access, establish an authorized maintenance owner, reconcile current state, preserve a fresh recoverable backup and bind its receipt to the exact source state. If the source changes, invalidate the checkpoint and repeat the necessary reconciliation/export.

Retain old/new credentials securely only for the period needed to recover the staged transition. Authenticate read-back with the intended new credentials before activating them or distributing replacement connection files. A lost response is an uncertain result, not proof the external write failed.

Reissuing an encrypted file with a new password does not revoke old files or already imported credentials. Revocation must occur at the authority that grants access. Rotation cannot recall cached plaintext or old backups already held by others; explain that limit directly.

## Verify the contract and recovery boundaries

Use explicitly public, non-production interoperability fixtures for exact bytes, domain separation, normalization rules and malformed input. Verify actual size/resource preconditions, provider-close failure, cancellation, corruption and identity mismatch before claiming support.

Exercise staging, activation and post-commit cleanup interruptions separately. Fresh-process verification matters for durable recovery. Controlled heap pressure, forced process death and power loss establish different claims; keep unavailable environments explicit.

Related: [signing and credential roles](../android/signing-and-release/android-signing-keys-and-github-secrets.md), [verification evidence](verification-test-scope-evidence-and-recovery.md).

<a id="source-backups-and-consistent-restore"></a>

<a id="source-backups-and-consistent-restore--backups---consistent-snapshots-and-safe-restore"></a>

## Backups - Consistent Snapshots and Safe Restore

[Backend index](../backend/README.md) · [Write recovery](durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes)

Define what a backup preserves, excludes and can actually restore. A folder copy, Git bundle, application export, encrypted draft and full operational backup are different artifacts. This guide combines reusable patterns from Clinic and Lects; their exact restore commands and data inventories are project-specific.

<a id="source-backups-and-consistent-restore--capture-a-coherent-inventory"></a>

### Capture a coherent inventory

Include the selected database snapshot, referenced media/document bytes, stable IDs, timestamps at their original precision, schema/format identity, source revision and the required authenticated manifest. Record member names, hashes, sizes and counts. Abort rather than publish an archive missing referenced files.

For a live SQLite database, use a consistent online-backup mechanism rather than copying just its main file while WAL writes continue. Database consistency does not automatically make accompanying media consistent; coordinate file writers/cleanup and the manifest inventory too. For a transactionally gated app, participating HTTP requests and background jobs must enter the same shared/exclusive operation protocol; external writers still need deliberate quiescence.

A process-local mutex cannot coordinate all workers/hosts. PostgreSQL session advisory gates or a suitable shared/exclusive file-lock mechanism are possible designs. Verify actual filesystem/network-lock semantics on every deployment profile. Do not replace a missing shared-lock implementation with an unlocked or exclusive-only substitute and claim equivalent behavior.

Publish completed backups atomically; use destination-level non-overlap and rotate only completed archives. A successful archive write or integrity check is not a successful restore drill.

<a id="source-backups-and-consistent-restore--deliberate-exclusions-and-secrets"></a>

### Deliberate exclusions and secrets

Choose whether live sessions, refresh/push tokens, queued email/notifications, uploaded credentials, logs, `.env`, TLS keys and signing keys belong in a given artifact. They frequently require separate handling. Removing secrets from a logical snapshot may leave old values in database free pages; use the engine's appropriate snapshot sanitization/compaction procedure without modifying the original database.

An HMAC/signature detects tampering but does not encrypt records. Encryption also needs protected key recovery. Keep original keys required for older archives, independently protected release/TLS/backup secrets, and off-device access-controlled copies. A same-disk safety copy does not protect against disk/host failure; synchronized deletion can propagate loss to a remote mirror.

<a id="source-backups-and-consistent-restore--preview-bind-and-confirm"></a>

### Preview, bind and confirm

Authenticate archive identity and validate paths/types, member and expanded-byte limits, hashes/counts, schema compatibility, foreign/reference integrity and required media before changing live state. Reject traversal, links/unexpected member types, unsupported or incomplete inventories and empty replacement scopes.

Bind a preview token to actor, file digest, scope, options and relevant current inventory/revisions. Expire it. Recheck before execution; explicit confirmation should state what will be replaced. Catalog merge is not full recovery, and a flat spreadsheet is not automatically lossless backup.

Make and verify a safety archive before destructive replacement. Keep ordinary and restore-specific receipts outside inventories whose replacement would erase them. Replaying a completed receipt must not execute restoration again or confuse a restored account ID with the original authorized principal.

<a id="source-backups-and-consistent-restore--restore-offline-into-a-fresh-target-when-possible"></a>

### Restore offline into a fresh target when possible

Stop all writers: API processes, timers, workers, maintenance jobs and backup cron. Use a fresh target that refuses existing contents, then inspect it offline before activation. Initially use the recorded compatible source revision; a restore must not guess schema upgrades or silently run setup.

Clear/revoke stale authentication/device sessions and suppress old queued side effects according to the app's recovery policy. Review accounts, roles/bans, ownership/stewardship, registrations, media, immutable signed bytes and reference integrity. Then deliberately select the reviewed runtime and update supervisor writable-path configuration before resuming services. Keep the original runtime available for recovery.

Point-in-time restore does not merge post-backup signups, edits, role changes or deletions. Preserve necessary later changes through an explicit plan rather than assuming they survive.

<a id="source-backups-and-consistent-restore--do-not-resurrect-deleted-data"></a>

### Do not resurrect deleted data

One pattern (used in Lects) is a separate persistent deletion journal: minimal object identity/creation/request metadata, outside restored snapshots and without names, contact details or credentials. Backup records the journal identity; recovery requires the **current** matching journal, including later deletion intents.

Replay those intents before exposing recovered data. Never replace the current journal with an older backup's copy or erase it to bypass a validation failure. A conservative intent may survive a rolled-back deletion; that source policy favors honoring the request. This is a documented design tradeoff, not a universally required journal format or a legal-erasure guarantee.

Coordinate journal durability, access failures, account stewardship, shared-file cleanup, and credential reapplication if excluded documents cannot be restored. Missing/corrupt journal storage should fail closed under that design.

<a id="source-backups-and-consistent-restore--failure-boundaries-and-retention"></a>

### Failure boundaries and retention

Before commit, compensate newly staged files on rollback. After commit, retain the committed media and durable receipt even when cache cleanup/bookkeeping fails. An interrupted restore may require operator reconciliation of **both database and media** from the safety copy. An acknowledgement command can record that reconciliation without performing the repair; label that distinction clearly.

Define retention by backup class. Examples in the sources include last-four completed weekly archives and age-tiered daily/weekly/monthly/yearly retention. Safety-before-restore archives may sit outside normal filename rotation and need their own capacity policy. Dry-run cleanup first; never generalize one project's retention windows.

Restore drills need synthetic isolated data and their own authorization. Validate interrupted copies, malformed archives, wrong keys, missing media, session revocation, deletion replay and actual recovery; source checks or prior unrelated passes do not establish operational readiness. [Source map](../library/guide-sources-and-checks.md#historical-project-extraction).

<!-- Original source metadata
---
title: Backups - Consistent Snapshots and Safe Restore
---
-->

## Public test vectors

Commit synthetic vectors holding the password, salt, key, nonce, associated data, plaintext, ciphertext and tag. Then, in each implementation:

- Derive the key and encrypt to the **exact** expected bytes, then decrypt.
- Require authentication failure for each other domain prefix, empty associated data, a flipped first ciphertext byte, a flipped tag byte and a wrong key.
- Verify with a second implementation (for example Python and Java) reading the same file.

The verifier is a test of the specification. It should not double as a reader for real files.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*

## What a restore must not bring back

- Do not restore administrator authorization, the installation identity or platform-keystore wrappers.
- Keep restored shared state paused until the user confirms the destination and reconciles with the live copy. Restoring never publishes by itself.
- Check the current remote verifier: an old backup must not revive an old PIN.
- Count a backup as successful only after it is fully written and the destination closed. Remind after a period without one, and keep reminder timestamps out of the backup.
- Cap the size of backups separately from ordinary files, and never omit data silently to fit.

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*

## Example parameters

PBKDF2-HMAC-SHA256 with AES-256-GCM, at 200,000 rounds with 10 MiB (connection file) and 64 MiB (backup) limits (used in Aqaqeer), or 210,000 rounds with separate extensions for join files and backups (ShiftReport). These record what was used; choose the work factor from current guidance.
