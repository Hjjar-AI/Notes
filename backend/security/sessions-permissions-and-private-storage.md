---
title: Sessions, Permissions, and Private Storage
---

# Sessions, Permissions, and Private Storage

[Backend index](../README.md) · [Hosts, CSRF and SPA cookies](web-security-django-hosts-csrf-and-spa-cookies.md)

## Identity and current authority

Resolve capabilities, resource ownership, visibility and lifecycle separately. A role label, disabled button or filtered autocomplete is not server authorization. Caller identity and authorship attribution can differ; a helper's author argument must not silently stand in for the actor. Recheck current authority under the transaction's lock before mutation, including shared-parent resolution, imports, admin actions and alternate routes.

Scope list counts, search predicates, nested objects, linked siblings, duplication, exports and recovery reads as carefully as detail pages. Redacting a secret after filtering by it can still reveal it through result membership/counts. A visible child must not become a path to a hidden parent. Equal or omitted parent text can mean reuse; changing an existing parent needs its own authorization/versioned write.

Distinguish default role definitions from saved role rows: changing code defaults need not overwrite existing accounts. Explicit deny/inherit/allow semantics require a canonical capability catalogue. Account expiry, disabled state, password changes and renewal must use fresh state. A stale renewal decision can overwrite an administrator even if only the expiry column is saved; recompute all decision inputs under lock or use an equivalent conditional write.

## Sessions and credentials

Keep password hashes and refresh-token hashes server-side; avoid writing reusable bearer secrets to logs, receipt payloads or session inventories. Rotate/revoke according to the existing token/session contract, with explicit expiry and password-change policy. Rate-limit credential checks and recovery operations without treating approximate throttling as a transactional quota.

Cookie-based login needs CSRF protection even before an authenticated session exists. In Django the CSRF secret changes at login; clients must stop reusing an earlier token. CSRF, browser origins, CORS, cookie policy and TLS solve different boundaries. See the linked web-security guide for configuration.

An own-session inventory should return opaque nonbearer handles, scoped to the caller and checked against current owner/auth state. Password-confirmed revocation of another session must not accept arbitrary session keys. Presence is best effort, not hardware attestation; in-flight requests may complete. Session-engine support is explicit: a stateful inventory/revocation design cannot assume the same guarantees for stateless signed cookies.

Client logout/account/server changes invalidate pending callbacks, timers and cached private state. Request cancellation alone cannot undo a server commit. Preserve uncertain-operation identities only within their correct caller/origin/base-path scope and reconcile through authorized reads. [Write recovery](../../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes).

## Private documents and deletion

Keep private files outside public static/media serving. Authorize every download/open, bound file sizes and streaming, check trusted paths/identities, and audit access without duplicating sensitive contents into diagnostic records. Declared MIME/extension checks do not certify malware safety. Provider-secret rotation requires provider revocation; replacing a local text file is insufficient.

Separate file generation, committed document metadata and external delivery. Preserve exact issued bytes/fingerprints and report confirmed delivery independently of later local bookkeeping failures. [Immutable documents](../../design-and-documents/arabic-and-offline-pdf.md#source-arabic-pdf-layout-and-immutable-exports).

Deletion, pseudonymization, deidentification and erasure have different meanings. Removing a display name does not remove identifying free text, documents, audit payloads, exported copies or old backups. Define explicit retention and authorization for each. Prevent restoring already-deleted private data from an older backup through an independently retained deletion journal. [Restore guide](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md#source-backups-and-consistent-restore).

## Policy limits

A workflow capability does not itself enforce cumulative download volume. If a product requires a lifetime/period budget, enforce it server-side across every eligible request, including selected downloads and privileged-to-revoked transitions. Revoking access cannot erase already downloaded offline material. Use fixed resource IDs and a declared accounting policy; product numbers such as 200 IDs are examples, not security standards.

Protected content must remain protected across all delivery paths. Completing an operation and releasing confidential review material can be separate outcomes: persist an authorized completion once, return a clear saved/withheld state, and later read retained results without repeating side effects.

## Patterns for accounts, uploads and browser sessions

**Roles.** Keep grants independent (for example organizer, moderator, admin) rather than one ladder, and do not equate an application admin with a framework superuser. Protect the last active admin from being banned, deleted or demoted.

**Tokens and lockout.** Store only token hashes and rotate on refresh inside a write transaction. Persist failure counters per account and per IP, with a stricter threshold for staff. Accept client-IP headers only from a configured proxy. Tell a banned user the reason only after correct credentials.

**Consent.** Make each policy change a new immutable version and keep every signup attached to the version that was accepted.

**Uploads.** Stop oversized data while streaming, re-encode images to strip metadata, store under random names outside public media and audit each download. Type validation is not malware scanning.

**Review queues.** Claim atomically and let only the lock holder decide. Show the holder's name and give admins an unlock. Delete identity documents after the decision is committed.

**Server-rendered web client on a token API.** Keep tokens in HttpOnly, SameSite cookies (Secure outside local development), require CSRF on every mutation including logout, forward only allowlisted operations (never a URL from the browser) and keep tokens out of HTML and JavaScript storage.

**Account export and deletion.** Exclude password and token hashes from exports. On deletion, anonymize audit actors, release held reservations, decide who stewards published items and clean private files after the commit.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Sources

Clinic contracts/operations/UI records; Lects accounts/notifications guides; Mukhtabir agent, contracts and archived relationship/learning reviews. [Django CSRF reference](https://docs.djangoproject.com/en/5.2/ref/csrf/) · [source coverage](../../library/guide-sources-and-checks.md#historical-project-extraction). These are design patterns, not a claim that any current deployment has been security-certified.
