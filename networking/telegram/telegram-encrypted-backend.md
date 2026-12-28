---
title: Telegram as a private encrypted backend
created: 2026-12-25
---

# Telegram as a private encrypted backend

<!-- Original source metadata
title: Telegram as a private encrypted backend
source: distilled from a source-only review of an Android-flavored Telegram-edition catalog app, December 2026; no builds or live runs, not re-tested on a device.
-->

A small, genuinely private server shared by a handful of trusted devices — a private Telegram group used as the transport, with a bot as the writer and a small app as the operator. No server to provision or host, no subscriptions, no infrastructure — which also means no database guarantees.

Use it for a small crew and non-sensitive data with a real formatting and backup need. It is **not** a database: no compare-and-swap, no permission model, no durability promise beyond the group. Everything in this guide is design guidance distilled from a source-only review — nothing here is verified behavior. Confirm it on a real device before relying on any step.

Project-neutral: no project names, real keys, group IDs or findings appear in this guide. Any project may adopt the pattern; every concrete name below — keystore, Gradle, API level — describes Android-flavoured mechanics as the original pattern; iOS/web equivalents follow the same logic.

## Contents

- [1. Shape and limits](#1-shape-and-limits)
- [2. Identity, keys and rotation](#2-identity-keys-and-rotation)
- [3. Storage model: index, snapshot and export](#3-storage-model-index-snapshot-and-export)
- [4. Roles and turn enforcement](#4-roles-and-turn-enforcement)
- [5. Publishing and interrupted publication](#5-publishing-and-interrupted-publication)
- [6. Setup: first-run diagnostics and group handling](#6-setup-first-run-diagnostics-and-group-handling)
- [7. Error taxonomy](#7-error-taxonomy)
- [8. Capacity and pruning](#8-capacity-and-pruning)
- [9. Operational decisions](#9-operational-decisions)
- [10. Acceptance drill](#10-acceptance-drill)
- [11. References](#11-references)

## 1. Shape and limits

One bot in a private supergroup holds encrypted snapshots and one pinned index message. The writer (the app) encrypts and uploads, edits or pins the index, and reads back. Readers fetch the pinned message, download the current snapshot, and decrypt locally.

```
writer:  refresh → check the turn → encrypt → upload → confirm pin unchanged
         → save attempt locally → re-check turn → commit (edit/pin)
         → read back, keep ONLY the verified result

reader:  read the pin → download the snapshot → decrypt and validate
         → check project, parent chain, sequence → show the cached copy on failure
```

Hard limits, from the protocol itself:

- **No atomic write.** Telegram offers no compare-and-swap on the pinned message — two writers race the pointer. Serialize writes (turns) or accept last-write-wins and verify.
- **Every invite is full access.** An invite carries the bot token and the snapshot key. Anyone with it can write through the Telegram API directly — removing a role in the app does not revoke anything.
- **Single point of failure.** The group, the bot or the token can be lost. A local verified backup and a readable export make the system recoverable; without them, a lost group is a lost catalog.
- **Offline is read-only.** Once Telegram is unreachable, only the last verified copy works — keep its timestamp visible.
- **At scale, wrong tool.** Do not push hundreds of members or thousands of records through a private group. Realistic ceiling: a few dozen people, a few thousand records.
- **Data lives on Telegram's servers.** State this plainly in the privacy notice; Telegram has no contract that your data stays yours for a long period.

## 2. Identity, keys and rotation

| Secret | Used for | Strength |
| --- | --- | --- |
| **Bot token** | Authenticates the bot to Telegram — every invite carries it | Full token kept secret; never logged or embedded in plain text outside the invite file |
| **Snapshot key** | Encrypts the catalog snapshot and backups | Generated once per catalog; bound to the project ID; stored only in the workspace and invites |
| **Invite password** | Encrypts an invite file for one device | 12–256 characters; sent out of band from the file; never in the message that carries it |
| **Local workspace key** | Seals the local workspace on the device | Hardware-backed storage (Android Keystore / iOS Keychain class), never a fixed constant or device data |
| **Recovery secret** | Gates the owner backup | Generated at first owner-backup creation; its hash is published in the snapshot; never shown in any exports |

Defaults that work well — this is a starting set, not a mandate:

- **Snapshots:** `AES-256-GCM`, associated data binding the project ID and snapshot ID (so a snapshot cannot be swapped for another project's).
- **Invites and owner backups:** `PBKDF2-HMAC-SHA256`, **600,000 iterations**, password of 12–256 characters, then `AES-GCM`. Measure derivation time on the slowest supported device — if it takes tens of seconds, consider lowering it with a documented reason.
- **Recovery secret:** generated once at owner-backup creation. Publish only its hash in the snapshot. Verifying a backup = decrypt the file, recompute the hash, compare. A wrong password or wrong file must fail loudly at this step.
- **Fingerprint logging:** record the token/key fingerprint in the app's work log so "which key was used" is answerable after a failure, without recording the secret itself.
- **Rotation and migration is an owner-only operation**, not a casual settings toggle: the owner revokes the old credential, re-encrypts the current snapshot with a new key (bumping the schema), re-issues invites, and logs the event. Old invites and old snapshots must fail loudly after rotation; until re-issued, the old invite still works — say so in the copy. A rotated key is never restored from a previous snapshot without an explicit owner decision.
- **Never derive** the workspace key or snapshot key from device data, installation IDs, or a simple secret like a PIN — they must be independent, random values.

Require authenticated encryption with explicit wrong-key and tamper failures; never fall back to plaintext or encoding-only protection. Keep secrets out of content payloads, logs and receipt summaries, and state separately when PDFs or captions are intentionally readable. Preserve purpose-specific formats, associated data and key-derivation parameters for compatibility.

Bind the project fingerprint to the actual server, channel, group, topics and data key. Validate a reconnect candidate before replacing working settings and reject cross-project, key or topic substitution; preserve draft and receipt history. Replacing a token locally does not revoke it at the provider: issuer-side revocation and redistribution of protected connection material are separate operations.

## 3. Storage model: index, snapshot and export

**Index message** (pinned in the group): a small, readable pointer message carrying the schema version, project ID, current snapshot ID, previous snapshot ID and sequence number. Read it and verify it before trusting anything — the pin is a hint, not a statement of fact.

**Snapshot:** one encrypted file per publication. A typical shape carries: project ID, snapshot ID, parent snapshot ID, sequence, publication time, the records, the editor roster and (optionally) the recovery verifier. Validate before trusting a fetched snapshot:

1. Project ID matches the configured group/project.
2. Schema version is supported (newer than the app: refuse with an update-required state, never a generic failure).
3. Parent snapshot ID matches the published index (the parent chain is unbroken).
4. Sequence is monotonically increasing — a lower or equal value is a stale or replayed snapshot.
5. Size is bounded; the record count and editors match the ACL and edit model you expect.

**Export** (single point of failure mitigation): also keep a readable export — full JSON, optionally CSV for the records — with an explicit unencrypted-file warning in the file name, the docs and the UI. Keep the export schema-bearing and test a JSON round trip.

**Import** ("create catalog from file"): bootstraps a fresh local workspace from a previously exported file, under a new project ID, key, group and invites. Import must validate the schema and checksums before replacing anything; an import must never silently overwrite an existing catalog — refuse or ask first. Older devices then need new invites.

**Schema versioning.** A version-bearing export/import pair (schema 1–N today, never a silent downgrade) is what makes "update everyone first" possible: bump the schema, run one "update everyone first" procedure, then publish. A decoder must refuse unknown future values with `UPDATE_REQUIRED`, never a generic "could not verify".

**Bounds to design around** (examples — an adoption picks its own): ~2,000 records per snapshot, ~60 editors, ~365 dated write-window overrides, ~12 MB per snapshot, ~48 MB workspace. Bound every dimension — unbounded content in a pinned-message system is how a publish silently fails.

## 4. Roles and turn enforcement

Roles: an **owner** (controls roster, invites, restore) and **editors and readers**. One workable scheme: a weekly edit window plus dated overrides decides who may edit at what hour.

A local unlock may permit offline drafting, but remote mutation still requires fresh current membership, grants and destination authorization. Token possession, cached roles, payload author fields and a local PIN are not fresh shared-write authority.

- **Never trust the device clock for writes.** Read the provider's own time (the `Date` header, or the server time the API returns) and apply a margin before and after the boundary (project decision — minutes, not seconds). A device with the wrong clock must fail closed, not open.
- **The owner always keeps the recurring slot** and is the only role allowed to change the edit windows, roster, invites and restore action.
- **Identity lives in the roster, not in display names.** An editor's slot is tied to a provider identity (the user ID or the bot's admin rights), not a display name. Renaming an editor must not change their role, and an invite tied to the old identity must not silently map onto the renamed identity.
- **Replay protection.** Every snapshot carries a monotonic sequence and a parent snapshot ID; a write whose sequence is stale or whose parent does not match the published index is rejected. A rollback is an explicit owner action, not a free replay.
- **One writer at a time.** Concurrent writes race the pinned pointer. Keep one active device per editor and make publish verify the pin before and after committing.
- **Drafts are free; only publishing is gated.** Let drafting happen any time, but block publishes outside the permitted turn. A gate that blocks drafting misroutes the first-run fix.
- **Stale drafts:** when a refresh returns a different snapshot ID mid-edit, warn — "the catalog changed; review before publishing" — and rebase rather than silently conflicting. Confirm on Back when dirty.

## 5. Publishing and interrupted publication

A publish is not a single command. The safe flow, always in this order:

1. Refresh; verify the pin and the current snapshot.
2. Check the turn — the on-duty person (never the device clock) and the margin.
3. Encrypt the candidate; upload it.
4. Confirm the pin has not changed (nobody else published).
5. Save an attempt locally — *before* committing.
6. Re-check the turn with the margin.
7. Commit: edit the pinned message (or send and pin it the first time).
8. Read back and accept only the verified result.

If the connection drops between the upload and the commit, the locally saved attempt stays and a **Verify** action resolves it without duplicating or silently dropping work. **Never auto-retry an uncertain send;** a retry requires a one-time permission for that exact file.

**Restore is a publication:** restore to a previous snapshot, verify it, and record it as a publication. It must be owner-only.

## 6. Setup: first-run diagnostics and group handling

A good setup names the first failing requirement, not a generic error. Run the checks in order and report the first failure:

1. **Token accepted** — `getMe` returns this bot's identity.
2. **Group reachable** — the chat exists and the bot can see it.
3. **Supergroup** — the group ID starts with `-100`; a basic group's ID changes when it becomes a supergroup, and every device and invite pointing at the old ID breaks. Require a supergroup at setup.
4. **No public username** — a public group exposes the data.
5. **Bot is an administrator** — a non-admin bot cannot read or pin.
6. **Bot has the pin right** — a missing pin right is the classic trap: setup saves a pending attempt and then fails. Fix the right, then run Verify.
7. **No foreign pinned message** — the pin must belong to this catalog, not a leftover from an earlier setup.
8. **Provider time within a sane skew** — the device's and the provider's time must agree within a window, or every write will fail closed.

**Recovery and abandonment:** if the bot lacks pin rights or another hard failure occurs, allow a recovery path — but never let a pending attempt block an owner from abandoning the whole setup. Deleting local data must remain possible when nothing has ever been published, since no backup exists yet.

**Supergroup migration.** When a group migrates (basic → super), Telegram changes the ID. If the API returns a migration value (`migrate_to_chat_id`), read it and require a supergroup at setup or follow the migration explicitly, with a new invitation. An old ID must fail with a specific "group migrated" message, not a generic access error.

## 7. Error taxonomy

One catch-all is not enough — a failed publish, a wrong password and an expired TLS session look identical and point at different fixes. Read the provider's own error text before choosing the message; `Bad Request` with a `migrate_to_chat_id`, an HTTP `401`/`403` and an unreadable body are three different failures.

| Category | Message to show | Trigger |
| --- | --- | --- |
| `WRONG_PASSWORD` | "Wrong password or not a valid file" | Decryption fails (wrong password / tampered file) — map this specific failure, not a generic one |
| `TLS_FAILURE` | "TLS error — the connection could not be established" | SSL handshake or certificate failure (distinct from being offline) |
| `TOKEN_REJECTED` | "Token is rejected by the provider — recreate it" | `401`/`403` on `getMe` |
| `GROUP_MIGRATED` | "The group changed — update the group ID" | `Bad Request` with `migrate_to_chat_id`, or a `404` for a known-old ID |
| `BOT_NOT_ADMIN` | "The bot is not an administrator of this group" | Pinned/admin operation returns 403 |
| `NO_PIN_RIGHT` | "The bot lacks the pin right" | Pin/edit returns 403 |
| `PUBLIC_GROUP` | "The group is public — pick a private one" | `getChat` reports a public username |
| `FOREIGN_PIN` | "The pinned index belongs to a different catalog" | Pinned message points to an unrelated project or schema |
| `UPDATE_REQUIRED` | "Update the app to read this catalog" | A newer schema or version than this release understands |
| `CONNECTION` | "Could not reach the transport" | Real network failure |

The app must never show a generic "check the invite and permissions" for all of these — the specific message is what tells the user which requirement to fix.

## 8. Capacity and pruning

Every input has a bound. Beyond the bound either reject up front (with the limit in the message) or refuse at merge. Two dimensions are worth pruning instead of refusing:

- **Dated write-window overrides** — beyond ~365, heavy use eventually blocks publishing. Prune past overrides automatically (with a confirmation and an archive trail) or deny new overrides past the cap with an explanation.
- **Records** — keep the bound low (~2,000). At the cap, the honest behavior is "this catalog is full" — not a silent truncation.

**Record schema and presentation gaps.** Bounds are what an app can publish, not what a record must carry. Check what a record should carry before locking the schema — categories/type of thing, phone/contact, hours/time window, price, speaker/topic/link, photos/attachments, filters and sort order — and note what is out of scope: **server-side reminders are out of scope** — reminders are local notifications only and must never promise push to disconnected devices. Export and search must handle every field the schema carries, not a subset.

## 9. Operational decisions

Each item below is a decision to make and document — not a mandate.

- **Owner backup prompt.** The owner must be prompted to save a verified backup — not just never be able to delete local data. Block editor invites and publish until a verified backup exists, and warn loudly if the owner's phone is lost and no backup exists.
- **Distribution channels.** Debug/preview builds and signed release builds sign with different keys and cannot update each other. Pick one channel and document it; reinstalling a preview build deletes the sealed workspace and its hardware-backed key. Keep a version-code floor at or above the locally distributed code.
- **Group advice.** Humans do not need to be members. Restrict members from posting and pinning, keep any auto-delete timer off (it can delete the older snapshots needed for restore), and make sure no foreign pinned messages exist.
- **Single point of failure.** An export (full JSON or CSV) plus a "create catalog from file" path removes the single point of failure and supports migration.
- **API origin.** Do not hardcode one provider host. Make the origin configurable (build-time or settings) so a proxy can be used if any reader's network filters or throttles it.
- **Privacy notice.** The app may show only professional/operational content, but must still say where it lives. A short notice — in the app's languages — stating what the data is, where it lives, and how invites are shared should appear at first launch, in the editor and at publish time.
- **Invite sharing.** Invites are files plus a password sent via a separate channel. Add a share action for the file and support opening an invite from a file elsewhere on the device. Readers need the app, the file and the password through three separate channels.
- **App lock.** Hide the screen from recents and screenshots (`FLAG_SECURE`-style) and consider an optional local PIN or biometric gate on the on-call owner's device. These are not a lock for everyone — document what the gate covers.
- **Reader-side lookups.** Optional lookups a reader needs (e.g. a group ID lookup by name) must never require the reader to understand application internals; keep the lookup inside the authorized app.
- **CI matrix.** CI runs the round-trip and schema-gating tests across the supported schema range and the supported platform baselines, so a schema bump cannot silently break the reader path.
- **Docs and log reconciliation.** The work log and docs must be updated when implemented behavior changes; a stale log is a false claim.

## 10. Acceptance drill

Use disposable resources — disposable bot, private group, a small owner and editor roster. No synthetic success: run the steps for real and record what happened per step.

**Deterministic (no device, no network):**

1. Unit tests for the snapshot round trip, schema gating, ACL/turn model edge cases, export/import, and credential-fingerprint logging — across the supported schema range. CI must fail a schema bump that breaks the reader path.
2. Source checks for credential leakage, hardcoded origins, and status-compose/string-store mismatches outside a build.

**Device drill (disposable resources):**

3. Build and install on the oldest supported platform baseline and a recent device. Record package, API/version, build.
4. Create the bot, then a supergroup following §6; bootstrap. Expect the empty catalog and the pinned index message to appear.
5. Negative setup tests: wrong token, wrong ID, public group, bot not administrator, no pin right, existing foreign pin, group migrated. Expect the specific §7 messages, never a generic one.
6. Save the owner backup. Expect a schema-bearing publication and the delete button enabled.
7. Add a second editor; publish the edit window and an entry; export invites (one editor, one reader).
8. Join as the editor on a second device; as a reader on a third. Expect the right roles and a read-only reader.
9. Publish an entry with a map pin; the reader sees it after refresh and resume.
10. Publish outside the editor's turn — expect refusal with the turn message; then publish inside the turn — expect the pin to advance and the read-back to match.
11. Interrupt a publish (airplane mode right after upload). Expect the pending state, and Verify to resolve it without duplication.
12. Restore a previous snapshot. Expect the previous records and state; expect the owner to be the only role allowed to do it.
13. Read offline. Expect the cached copy and its timestamp; retry must not corrupt it.
14. Wrong password, tampered invite file, wrong group ID in an invite. Record the §7 messages.
15. Wrong clock; confirm writes still follow the provider time.
16. Localize and scale: languages, themes, 200% font scale, screen-reader-on list, a wrong-clock handoff.
17. Measure password-derivation time on the slowest supported device; document the result.
18. On the oldest platform, confirm TLS to the backend host and to any tile/map host.
19. Rotate credentials (or use the rotation procedure in §2); confirm the old invite and old snapshot now fail loudly.
20. App lock: verify the optional gate for the owner's device, and that screenshots of setup and backup screens are hidden.

## 11. References

- [Telegram as a shared store](telegram-as-a-shared-store.md) — the general pattern
- [Reviewed snapshot publication](../../verification-and-recovery/durable-writes-and-offline-recovery.md#reviewed-snapshot-publication) — the general write protocol
- [Native app resilience review](../../android/devices-and-ui/native-app-resilience-review.md) — device-level review
- [Durable writes and offline recovery](../../verification-and-recovery/durable-writes-and-offline-recovery.md) — uncertain-outcome handling
- [Encrypted backups format and recovery design](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md) — backup design
- [Telegram bots, IDs, topics and permissions](bot-setup-ids-topics-and-permissions.md) — bot setup
