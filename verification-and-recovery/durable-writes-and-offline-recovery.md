# Recover interrupted writes and offline work

## Put recovery at the write boundary

Persist the user's draft, intended operation identity and relevant baseline before dispatch where recovery is supported. Bind the identity to the account, action, target and canonical intent. A backend can commit that identity, mutation, and receipt atomically. An identical request may return the recorded result under the actual caller/visibility checks. Reuse with changed intent should surface a conflict.

Use explicit desired values for retryable setters, such as “bookmark on.” A toggle can reverse a change that already succeeded before a response was lost. For edits to mutable data, use the expected revision observed by the user and recheck under the write transaction or equivalent compare-and-swap. Keep the original draft available when a revision is stale.

## Reconcile before retrying

| Observable state | Action |
| --- | --- |
| Request failed before any effect and this is established | Keep the saved draft and allow an intentional retry. |
| Request may have committed | Query the receipt and current authorized state. Keep the original operation ID while the result is uncertain. |
| Same owner and intent committed | Show the recorded result and close that pending intent. |
| Receipt exists and the target was later removed | Explain that the original operation succeeded and the result is gone. A new object requires a new explicit intent. |
| Visibility denied or a temporary read failed | Keep the pending record and distinguish this condition from an absent receipt. |
| Stale baseline or different intent | Present a comparison and require an explicit rebase, edit, or discard decision. |

Apply a received result only to the matching route/entity, owner, and active request generation. Guard late callbacks after a user changes account, signs out, or closes the editor. Protect saved drafts, cached downloads and receipts by account/server. Define what stays readable with an offline or expired session and what requires fresh authorization.

## Merging offline edits and destructive maintenance

- Merge three ways (common base, local, server) and surface real conflicts. A later timestamp alone must not win.
- Read the published result back before marking local changes as acknowledged.
- Require a fresh backup receipt, tied to the current data state, before irreversible cleanup.
- Do not wipe data or keys to get past a mismatch; stop and keep the evidence.
- Make Undo recheck the current values and record a new edit, so it cannot overwrite a later change.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Verify the exact interruption

Use synthetic fixtures to force a pause before commit, after durable commit but before acknowledgement, and during a subsequent read. Check separate handling of stale revision, repeated same intent, modified intent, removed target and inaccessible result. Observe the actual precondition and mutation count. Verify after reopening the app where durability is the claim. Keep identifiers and timings in evidence without logging private request bodies.

Project source patterns include Mukhtabir write recovery and concurrency, Mukhtabir Android offline behavior, ShiftReport desktop interop, and Aqaqeer operations. These sources define the actual project behaviors. See [test scope and evidence](verification-test-scope-evidence-and-recovery.md) for evidence limits and [backup design](encrypted-backups-format-and-recovery-design.md) for staged restore.

<a id="source-versioned-writes-and-uncertain-outcomes"></a>

<a id="source-versioned-writes-and-uncertain-outcomes--apis---versioned-writes-and-uncertain-outcomes"></a>

## APIs - Versioned Writes and Uncertain Outcomes

[Backend index](../backend/README.md)

A client can lose a response after the server committed a write. A timeout therefore does not establish failure, and automatically replaying a toggle/create can reverse or duplicate successful work. These patterns are extracted from the Clinic and Mukhtabir contracts and ShiftReport's explicit publication receipts; they are design choices to implement, not APIs every project already has.

<a id="source-versioned-writes-and-uncertain-outcomes--separate-the-outcomes"></a>

### Separate the outcomes

| Outcome | Client behavior |
| --- | --- |
| Confirmed rejection before commit | Retain the draft; explain the typed rejection and permitted correction |
| Confirmed success | Retain success even if a follow-up refresh fails |
| Unknown response/transport failure | Freeze original intent; reconcile current state or a supported receipt |
| Failed reconciliation read | Retain uncertainty, draft and recovery; do not reinterpret as absence |
| Target deleted after confirmed creation | Do not silently recreate it under the old operation identity |

<a id="source-versioned-writes-and-uncertain-outcomes--opening-revisions-and-preconditions"></a>

### Opening revisions and preconditions

Retain the resource revision shown when editing, not a newly fetched revision silently substituted just before Save. Send it through the actual contract, such as a strict integer version or quoted `If-Match`. Validate types without accepting booleans/fractional coercion; reject disagreeing header/body revisions.

Compare after acquiring the appropriate locks and re-read current ownership/grants. Parent/child and multi-resource operations need a stable lock order; bulk SQL/CAS paths must advance revisions consistently with ORM/service writes. Include identity as well as version where delete/recreate can reuse a logical slot.

A conflict should offer explicit compare/use-server/keep-draft decisions. A fresh GET is not consent to overwrite it. Preserve unchanged fields, omit untouched values where omission means “preserve”, and distinguish omitted, null, empty, false and zero. A payload echo of server-controlled metadata is not authority to rewrite it.

<a id="source-versioned-writes-and-uncertain-outcomes--durable-idempotency-receipts"></a>

### Durable idempotency receipts

Where supported, bind a stable operation UUID to caller, action, target and canonical body digest. Reservation, mutation and receipt should commit atomically. An identical retry can return the original stored response; the same key with changed intent conflicts. Reauthorize replay using current action/resource access rather than granting access forever through an old receipt.

Define receipt retention and expiry; don't reuse an expired operation key as though it still guarantees deduplication. Store installation-local recovery receipts outside data inventories that a restore replaces, especially if restoration changes account identities. Distinguish a missing receipt, a deleted committed target, access denial and a failed read.

Canonical hashing is part of compatibility: changing JSON separators, escaping, field normalization or signed-body construction can invalidate existing hashes. Preserve frozen legacy bodies or handle a deliberate format transition; do not casually recompute them from editable display metadata.

Prefer explicit set-state endpoints to toggles when retries should be idempotent. A PUT/POST label alone does not make a particular implementation retry-safe. Lost-response recovery must use the actual available receipt/state endpoint; do not invent one in a client guide.

<a id="source-versioned-writes-and-uncertain-outcomes--client-ownership-and-partial-workflows"></a>

### Client ownership and partial workflows

Bind pending reads/writes and saved operation identities to account, server, route, resource and workflow/attempt. Busy guards prevent duplicate local dispatch; generation checks reject late callbacks. Share an identical pending operation where intended instead of cancelling the first request and launching a replacement write.

A multi-file import/upload/save sequence needs stage-level outcomes: confirmed successes, confirmed rejections, unattempted and unknown items. Retain rejected/unattempted selections and pending files. Retry only the failed permitted stage; do not resend a confirmed import because the next attachment or refresh failed. Stop batch progression on unknown authorization/rate-limit/transport outcomes where continued mutations would be unsafe.

Use typed semantic errors for automated actions. A source client retries CSRF only on its server's typed CSRF rejection, not every HTTP 403. Ordinary permission failures and lost responses must not trigger an automatic write retry. Preserve meaningful field-validation details without exposing raw exception messages, file paths or secrets.

<a id="source-versioned-writes-and-uncertain-outcomes--publication-and-external-side-effects"></a>

<a id="reviewed-snapshot-publication"></a>

### Publication and external side effects

A database receipt cannot make an external provider transactional, and a storage channel built from uploaded immutable content and a mutable pointer is not a transactional collaboration server. Treat upload, pointer update and readback, report delivery, and local bookkeeping as separate phases. Persist UNKNOWN before an irreversible send where required; a confirmed network send remains confirmed if local bookkeeping fails, and a failed report delivery does not roll back an already published snapshot.

Describe each write as a complete snapshot replacement, a merge, or a field operation. Last-successful-pointer-write-wins can lose another writer's intervening changes; a local mutex does not make independent clients atomic. Fetch time, local timestamps and a healthy network do not establish current remote freshness. Compare relative order among shared stable IDs so inserting or deleting one row does not mark every later row reordered; capture comparison clocks once and use stable ID tie-breakers.

Before replacing local work, resolve, decrypt and validate the index, registry and referenced payload. Retain a protected local backup and explicit Undo where supported. Preserve stable IDs, ordering, metadata and app-only fields; filters and grouping are presentation, not permission to drop unpublished rows.

Capture the complete intended snapshot, including deletions, order and assignments, plus actor/role, destination, pointers, registry and relevant local-draft generation. Any change invalidates review. Authorize below the UI at dispatch and final publication. Uploading immutable content is not publication: validate authority/pointers → review → persist durable UNKNOWN → upload → recheck → update the pointer while preserving unrelated fields → read back the exact pointer/payload → confirm the receipt. Creation or bootstrap can have its own multistep uncertainty; never use silent retry or workspace deletion to bypass it.

Retain an immediate previous immutable publication and bounded history where supported. A matching history entry can confirm success; absence from bounded history cannot prove failure. An older fetch or rollback needs an explicit policy and retained local drafts and receipts. Bound a small serialized pointer journal independently of payload size, preserve required current and previous pointers and compatibility fields, trim only eligible oldest entries, and reject oversized required state explicitly.

Bounded remote journals can positively confirm a matching event; absence from a truncated journal does not prove failure. Exactly-once behavior requires more than a local mutex or device-local receipts. Cross-device retry and review need explicit protocol support. See [Telegram snapshot implementation](../networking/telegram/telegram-encrypted-backend.md#3-storage-model-index-snapshot-and-export) for transport-specific validation and [report delivery](../operations/data-and-reliability/notifications-and-scheduled-jobs.md#reviewed-report-publication-and-delivery) for exact-byte review and multipart delivery.

<a id="source-versioned-writes-and-uncertain-outcomes--authorization-cache-and-status-bodies"></a>

### Authorization, cache and status bodies

Enforce capabilities and resource scope below the UI and at the service boundary. Re-read mutable actor grants for sensitive commits. Cached roles, list visibility, token possession or attributed author IDs are not current authority.

Commit cache-generation invalidation with the domain mutation, or publish invalidation only after commit; rolled-back writes must not make caches claim success. Cache cleanup failure must not erase a successful durable receipt. Do not globally clear shared preview/receipt caches as routine “stale data” repair.

Preserve the API's envelope and falsy values. Downloads are file responses; bodyless 204/205/304 and replayed responses must stay bodyless through middleware/proxies. Logging can include generated operation IDs, fixed semantic reason, status, bounded timings and exception type; avoid tokens, bodies, private identities and raw exception messages.

<a id="source-versioned-writes-and-uncertain-outcomes--evidence-and-limits"></a>

### Evidence and limits

Backups, new machines and decrypted draft files do not prove non-delivery. Preserve local receipt ledgers across restore and reconnect and refuse unsafe replay. Preview/open/readback, network acceptance, local bookkeeping and user-visible delivery are distinct evidence categories; bounded protocol or unit checks do not certify live two-client behavior or exactly-once sends.

Sequential SQLite or mocked client checks do not establish PostgreSQL lock behavior, deployed middleware, worker termination recovery or real lost-response handling. Test the relevant topology only under its authorization. Source contracts in the [extraction map](../library/guide-sources-and-checks.md#historical-project-extraction) retain project-specific endpoints, limits and policies.

<!-- Original source metadata
---
title: APIs - Versioned Writes and Uncertain Outcomes
---
-->

Source: consolidated from a source-only review of an archived snapshot-publication record and existing recovery guides; no live two-client or report-delivery test was run.
