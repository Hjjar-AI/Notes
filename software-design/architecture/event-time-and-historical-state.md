---
title: Event Time - Scheduling and Historical State
---

# Event Time - Scheduling and Historical State

[Programming index](../README.md)

Applications often need occurrence time, receipt time, commit time, publication time, display date and business day. Keep them distinct. These patterns come from learning/planner, registration/notification, and continuous-workspace records; do not copy their product-specific deadlines into unrelated apps.

## Instants, zones and business labels

Store aware instants and the intended IANA zone where local scheduling matters. Show event-local and viewer-local times explicitly. Reject ambiguous/nonexistent DST local times when the product has no declared disambiguation rule; do not silently choose one. Displaying Hijri dates or localized digits does not change Gregorian/ISO API values.

A business-day boundary can label work without creating a new record or imposing an edit deadline. One source uses 08:30 as the displayed/report day while a ward remains continuous across days. Capture that date when the report is reviewed and reuse it for headings, counts, filenames and confirmation, rather than letting a midnight/boundary crossing change the approved artifact. Preserve stored snapshot identity/date independently.

Year-only, missing and exact dates have different precision. Do not create a birthday from an age estimate or turn an unknown event date into “today”. Preserve timestamp precision in backups, fingerprints and identity checks.

## Scheduling and finite recurrence

Define finite recurrence bounds, skipped invalid monthly dates, zone rules, archive visibility, cutoff/reconfirmation and short-notice behavior. A source's maximum 52 occurrences or twelve-hour reconfirmation window is an implementation/product policy, not a general standard.

When rescheduling, move relevant reminder times and suppress stale queued messages. Capacity/waitlist allocation and durable transition intents should commit together; recheck current eligibility and proposed capacity at approval time. Rejoining can establish a new queue position while a temporarily banned waiter can retain its original position without becoming eligible. Those choices need explicit requirements.

External links can be informational while in-app registration remains authoritative; do not count an external URL as a reserved seat. Restoring an event does not necessarily restore its canceled registrations. Rendering an archive lazily can enforce time rules before a scheduled cleanup catches up.

## Reservation transitions

For event registration, define the states of a reservation and which actor can change each state. Allocate a seat, advance the waitlist and record the notification intent through the same durable decision. Make waitlist ordering deterministic, including ties. If rescheduling temporarily holds seats for reconfirmation, give each hold an expiry and make its release and promotion idempotent. Test two users competing for the last seat and a deadline crossing a reschedule or cancellation. The [Munassiq planning prompt](../../projects/munassiq/planning-prompt.md) preserves its original product choices.

## Immutable evidence and delayed receipts

Retain event/source identities separately from deletable UI History. Stable caller/source/content identities can prevent duplicate credit or repeated side effects even after a history row is deleted. Question/resource deletion may detach a live relation while preserving original identity and frozen evidence, subject to account privacy policy.

Content fingerprints should cover the fields that define assessed/approved meaning, with an explicit policy for translations, parent content, explanation-only edits and display metadata. A changed assessed fingerprint can invalidate current statistics while retaining frozen historical results. Keep exact hash encodings compatible with existing receipts.

Offline occurrence/answer/completion times need bounded validation relative to issue/receipt, a declared clock-skew policy, and immutable retry bodies. A client clock offset and signed issuance window can bound declarations; they cannot prove when a human acted. Legacy undated evidence may need receipt chronology. Invalid clocks should retain pending work rather than silently rewrite its identity.

Replay derived state in a deterministic occurrence/receipt/stable-ID order for the applicable content version. A scheduling system can distinguish early practice, actual due review, wrong-answer relearning and completed mastery. Domain thresholds such as variant counts belong to that product's contract, not a general algorithm guarantee.

## Scope history and read-only projections

Select an active workspace/section by stable identity independently of its stored date or current business-day label. Fetch/restore/reset can select their applied workspace, while Undo restores the prior selection. A legacy date fallback is a compatibility policy, not permission to rename/delete historical rows. Observe both selection changes and data changes without letting the selection observer cancel the data collector itself.

For a future multi-section model, define local selection, shared stable identity, per-section drafts/filters/roster/order, complete-snapshot replacement scope and report/delivery scope separately. A complete-project Fetch must guard pending work in every section. Do not reinterpret old dated lists as real sections or let an older one-section client overwrite an unsupported multi-section snapshot. These are reusable design questions from an unimplemented proposal, not a ready schema or authorized feature.

When a planner/subscription scope changes, retain the prior effective scope before changing scalar/M2M relations. Record the final combined scope/revision; derived daily ledgers should not become independent editable truth. Late evidence belongs to its historical scope using occurrence time and frozen tags/categories, not whatever filters happen to be current at upload.

Distinguish an explicit user reset/change from a taxonomy rename/merge that should preserve continuity. Define how multiple scopes contribute to today's and historical totals. Deleting a planner need not delete independent global evidence; deleting an account may require broader private-data removal.

Activity, answer volume, distinct questions/concepts, session completion, due reviews and net mastery are different metrics. A generated presentation is not proof of screen visibility, and an unsynchronized offline session is unknown to the server. Don't label one metric as another or fill unavailable totals with zero.

## Historical snapshots and confidentiality

Approved/signed/attempt snapshots must not silently read updated live parent content. Missing legacy snapshots remain a compatibility limit; do not manufacture historical answers/translations from current rows. Retain old signed/issued bytes during an unsigned amendment.

Withheld content must be protected through every delivery path: nested objects, linked siblings, duplication, search matching/counts, prefetch, exports, result/receipt reads and translations. You cannot recall content already delivered to a client. Confirmed completion and aggregate score visibility can be separate from detailed review; state that policy without claiming aggregates reveal nothing.

[Source trail](../../library/guide-sources-and-checks.md#historical-project-extraction). These are extracted design patterns, not verification of a deployed planner, clock, registration race or data-retention policy.
