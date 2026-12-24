---
title: Synchronization - Reviewed Snapshot Publication
---

# Synchronization - Reviewed Snapshot Publication

[Backend index](../../backend/README.md) · [Uncertain outcomes](../../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes)

A storage channel built from uploads and a mutable pointer is not a transactional collaboration server. This pattern comes from ShiftReport's Telegram protocol; generalize its safeguards without copying app-specific wire markers, schemas, clinical rules or credentials.

## Explicit protocol limits

When a transport pointer has a small serialized-text budget, bound its journal independently of payload size. Preserve required current/previous pointers and compatibility fields, trim only eligible oldest journal entries, and reject oversized required state explicitly. A bounded journal cannot prove an older operation never happened. The latest source uses a 3,500-character budget as a project policy, not a universal Telegram payload limit.

Compare relative order among shared stable IDs when calculating changes: inserting or deleting one row should not mark every subsequent row reordered. Capture comparison clocks once and use stable ID tie-breakers. Keep per-destination delivery receipts separate from a general-channel sent pointer; one format's successful send must not erase another format's compatibility evidence.

Describe whether each write is a complete snapshot replacement, a merge or a field operation. Last-successful-pointer-write-wins can lose another writer's intervening changes; a local shared mutex does not make independent clients atomic. Fetch time, local timestamps and a healthy network do not establish current remote freshness.

Resolve/decrypt/validate the index, registry and referenced payload before replacing local work. Retain a protected local backup and explicit Undo where supported. Keep stable IDs, ordering, metadata and app-only fields; filters/grouping are presentation, not permission to drop unpublished rows.

## Bind a review to the actual operation

Capture the complete intended snapshot, including deletions, order and assignments; actor/role, destination, pointers, registry and relevant local-draft generation. Any change invalidates review. Authorize below the UI at dispatch and final publication, not merely when the screen opened.

Uploading immutable content is not publication. A typical sequence is: validate authority/pointers → review → persist durable UNKNOWN → upload → recheck → update pointer while preserving unrelated fields → read back exact pointer/payload → confirm receipt. Creation/bootstrap can have its own multistep sequence and uncertainty; no silent retry or workspace deletion should bypass it.

Retain an immediate previous immutable publication and a bounded history where the protocol supports it. A matching history entry can confirm success; absence from bounded history cannot prove failure. An older fetch or rollback needs an explicit policy and retained local drafts/receipts, not automatic replacement.

## Keep publication and report delivery separate

A workflow may publish pending data, then deliver the exact reviewed report. Cancellation before publication sends nothing; delivery failure afterward cannot undo the publication. Unchanged content can reuse an existing confirmed publication only when identity/destination checks still match.

Bind report review to the opened artifact's exact bytes/hash/options and destination, not a newly rerendered equivalent-looking file. Copy/Save/Share should reuse those bytes; regeneration invalidates prior opening/approval. Successful remote send remains sent even if local receipt persistence fails.

Persist uncertainty before the first part of a multipart message. Partial delivery stays unknown; no silent retry or automatic rollback. Scope duplicate guards across destination and logical report intent, including different formats/publications when necessary. Resolving UNKNOWN or sending an extra copy needs an explicit authorized decision after inspecting the actual destination. Device-local receipts cannot establish that another device did not send.

## Identity, encryption and reconnect

Token possession, cached role, payload author field or local PIN is not fresh shared-write authority. Recheck current membership/grants and destination below transport/UI boundaries. A local unlock can permit offline editing while remote mutation still requires fresh authority.

Bind a project fingerprint to server/channel/group/topics and the relevant data key. Validate a reconnect candidate before replacing working settings; reject cross-project/key/topic substitution. Preserve draft and receipt history. Replacing a token locally does not revoke it at the provider; issuer-side revocation and redistribution of protected connection material are separate operations.

Use authenticated encryption with explicit wrong-key/tamper failures; no plaintext/encoding fallback. Keep secrets out of clinical/content payloads, logs and receipt summaries. Some products intentionally leave PDFs/captions readable even when data bundles are encrypted; state the actual confidentiality boundary. Preserve purpose-specific formats/AAD/key-derivation parameters for compatibility rather than inventing a generic envelope.

## Recovery and evidence

Backups, new machines and decrypted draft files do not prove non-delivery. Preserve local receipt ledgers across restore/reconnect and refuse unsafe replay. Preview/open/readback, network acceptance, local bookkeeping and user-visible delivery are distinct evidence categories. Bounded protocol/unit checks do not certify live two-client behavior or exactly-once sends. [Source trail](../../library/guide-sources-and-checks.md#historical-project-extraction).
