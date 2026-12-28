# Use a private Telegram group as a small shared store

For a few trusted editors and non-sensitive data. It is not a database or a security boundary.

## Limits to design around

- There is no atomic compare-and-set on the pinned message, so two writers can race. Use turns or accept last-write-wins, and read back after publishing.
- Anyone holding an invite that contains the bot token and data key has the underlying access, even a "reader". Removing a role in the app does not remove it: rotate credentials and reissue invites.
- Bot token changes and recovery need a plan before launch. BotFather revocation affects every installation.

## Setup

Use a dedicated bot and a private supergroup with no public username or existing pin. Give the bot administrator and pin rights, stop ordinary members posting or pinning, and leave auto-delete off.

## Publishing

- Publish complete snapshots after review and explicit confirmation.
- Record an uncertain result as unknown and verify it before another write.
- Keep the files referenced by both the current and previous index entries.
- Offer a repair path for a missing pin, and never overwrite another catalog's pin.

## Invites, backup and export

Encrypt invite files and send the password by a separate route. Make the owner save a backup and verify it by reopening it. Also offer a readable export without credentials, so the data can move if the bot or group is lost. Keep an offline demo mode with fictional data for practice and testing.

Related: [bot setup, IDs and permissions](bot-setup-ids-topics-and-permissions.md), [reviewed snapshot publication](../../verification-and-recovery/durable-writes-and-offline-recovery.md#reviewed-snapshot-publication) and the concrete [encrypted-backend guide](telegram-encrypted-backend.md) — setup diagnostics, error taxonomy, export/import, rotation/migration and the acceptance checklist.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Example protocol

One arrangement, used in ShiftReport:

- A pinned JSON pointer with a type name and version names an encrypted snapshot; a separate encrypted join file (`.srjoin.json`) provisions devices.
- Publish in this order: record the result as unknown, upload, recheck the pointers, update the pin, read back.
- Never retry an uncertain send automatically. An extra copy needs a one-use permission for that exact file.
- Fetch replaces local data in one transaction and keeps one local undo.
- Destinations (one group, or separate topics for reports) live in the join file, so changing them means issuing a new one. With no destination configured, nothing is sent.
- Decide which outputs stay readable by design, such as PDFs and captions.

*From project documents supplied on 23 December 2026; not re-tested here.*

[Telegram index](README.md)

## Reading safely

- Accept only a bot-owned, non-forwarded document in a private group without a public username.
- Recheck the pin and file identity around the download. Authenticate the payload; the caption is only a hint.
- Skip a download only when the cached copy re-validates and every identity field matches.
- Honor `retry_after`, apply a manual-refresh cooldown and share one in-flight request between callers.
- Keep the last good data when a read fails, and show when it was last checked, separately from when it was published.
- Android may delay background work, especially on Android 6, so offer manual refresh.
- Rely on platform TLS trust for services you do not run: a stale certificate pin would cut off every device.

## When someone leaves the team

1. Remove them from the group and pause other publishers.
2. Save a fresh encrypted backup.
3. Revoke the bot token and rotate the data key; publish under the new key and read it back.
4. Change any admin PIN they knew.
5. Issue new connection files, sending files and passwords separately.

This protects future data only. It cannot erase copies, caches or old backups they already have. Issuing a new file or password alone revokes nothing.

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*
