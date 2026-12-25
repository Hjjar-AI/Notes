# Native app resilience, recovery and edge-case review

Project-independent guidance for reviewing an Android app's hard paths: backups and recovery, version/schema compatibility, access revocation, single points of failure, build/APK hygiene, offline and error UX, localization, intents and sensitive-screen security. Distilled from a source-reading review of one Android Telegram-edition catalog app. Use it as a checklist before a real dataset exists and as a drill afterwards. The source review was source-based (no builds or tests), so confirm device behavior before acting.

See also the [encrypted backup format and recovery design](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md), [durable writes and offline recovery](../../verification-and-recovery/durable-writes-and-offline-recovery.md), [isolated demos and cross-client parity](../../verification-and-recovery/isolated-demos-and-client-parity.md), and the related [encrypted-backend guide](../../networking/telegram/telegram-encrypted-backend.md) (setup diagnostics, error taxonomy, rotation/migration, acceptance). The [native UI and device checks](native-ui-and-device-checks.md) cover screen ownership and adaptive review.

<!-- Original source metadata
title: Native app resilience, recovery and edge-case review
source: distilled from a source-reading review of an Android Telegram-edition app (Munassiq-style), December 2026; no builds or tests run, not re-tested on a device.
-->

## When to use this guide

- Before any real user data is created: protect against unrecoverable loss first.
- When adding a new snapshot/schema version, a new role, or a new distribution channel.
- When a screen "works on the happy path" but you have not asked what happens when the backup is wrong, the device is old, the group is lost, or the invite password is mistyped.

## Review method (carry this into the review)

- **Classify findings by urgency, not by file.** Separate *critical-before-real-data* (backup verification, nag-for-backup, version compatibility, revocation warning, loss-of-group survival, preview-APK hygiene) from *quick wins* (ordering, search, error copy, tappability) and *longer-term* (revocation architecture, schema bumps, scale). Do the critical set before any production data exists.
- **Source-based first.** Read the relevant modules, manifests, build scripts, tests and docs; mark each finding `[Read]` (observed directly) or `[Inferred]` (reasoned, needs confirming on a device/runner).
- **Honor project rules about builds.** If the adopting repo says the user runs Gradle and agents supply commands, do not compile; provide the commands and the expected check.
- **Record decisions as applied/deferred.** Keep a one-line log; a deferred item is not reopened next round.
- **Batch by dependency.** Group changes so you run as few builds as possible (e.g. tokens/components first, then screens).
- **Run a verification drill on a disposable environment** (see below) before trusting the recovery path.

## Backup and recovery

- **Never trust a password you have not verified.** A typed-blind backup password with no confirmation lets one typo create a file nobody can open while the app believes recovery is safe. Add a confirm field and a show/hide toggle, then add a *Verify* step: the user re-picks the saved file and re-enters the password; the app decrypts it, checks the format, and (where a published recovery hash exists) confirms the secret hashes to it before marking the backup saved. Failures keep the gate and the warning banner in place and say which step failed.
- **Nag until a backup exists.** A hint is not a gate. Show a persistent warning banner while the user is the owner/super-admin and no verified backup exists, with an action that opens settings. Dismiss only for the session. Copy must state the consequence plainly: "If this phone is lost, the owner role cannot be recovered."
- **Keep a recovery secret and publish its hash.** The first super-admin backup should generate a recovery secret, publish its hash in the snapshot, and export an encrypted file containing the connection and the secret. Verification decrypts and checks the hash.
- **Decrypt-and-verify applies to invites too.** An invite password typed blind has the same flaw: the recipient can never open a mistyped invite. Reuse the confirm-only flow (no verify step needed for an invite).
- **Atomically and durably store local secrets.** Seal the workspace with a hardware-backed key and write atomically; deleting the app deletes the key and therefore the workspace. Treat this as expected behavior to disclose, not a bug.

## Schema and version compatibility

- **Handle a newer schema with a clear "update the app" state.** If the reader accepts schemas 1–N and rejects anything else with a generic "could not verify," un-updated devices keep their last offline copy but see a meaningless error, and old admins cannot publish. Add a distinct `OUTDATED` problem with a message and, where possible, a link to the distribution page.
- **Show the app version.** Display version name, version code and the supported schema range in settings (use `PackageManager` if `BuildConfig` fields are uncertain).
- **One required-update announcement per schema bump.** Bundle any future schema change (e.g. adding "published by") with one "update everyone first" procedure: update all devices, then publish. Admins can confirm versions on a checklist before the first owner backup.
- **Map the right exception to the right message.** A decryption failure (wrong password / not a valid file for this feature) falling into a generic catch yields a misleading error. Map `AEADBadTagException` specifically to "wrong password or not a valid file."

## Access revocation

- **Removing a role is not revoking access.** If every invite (even a reader invite) carries the bot token and snapshot key, a removed admin's device still holds them and can write directly. Warn next to "Remove" and when publishing a rota that drops an admin: "Removing an admin stops the app from giving them turns. It does not revoke their access. Rotate the bot token to revoke it."
- **Real revocation needs credential rotation.** Today a leak means revoking in the provider console and every device deleting local data and re-importing, because the connection is immutable. Design a read-only credential or token-rotation path; document that a dropped admin's old invite still works until rotation.

## Single point of failure, export and migration

- **Assume the group, bot token or account can be lost.** If catalog creation always starts empty and local copies exist only as keystore-sealed workspace data, listings cannot be exported or moved. Provide a readable export (current verified snapshot as JSON, optionally a CSV of listings, with a warning that the file is unencrypted) and a "create catalog from file" path that bootstraps with the imported data under a new project ID/key/group. Old devices then need new invites.
- **Make the API origin configurable.** A hard-coded `api.telegram.org` (or any single provider endpoint) has no fallback if it is filtered or throttled on readers' networks. Replace the origin constant with a build-time value so a reverse proxy can be used if needed; treat operational acceptance of that as a separate decision.

## Build and APK hygiene

- **Keep debug/preview builds away from real data.** Debug-signed, debuggable preview APKs can fail to install over a properly signed delivery build (signature mismatch) and the fix (uninstall) deletes the keystore-bound workspace, including drafts and the owner role if no backup exists. Debuggable apps are also easier to inspect with `adb`.
- **Use disposable groups for previews.** Previews only against disposable groups; never install a preview over a real workspace. State this in the contributor/git docs.
- **Reserve a version-code floor.** Keep a `VERSION_FLOOR` constant at or above any locally distributed code, and keep the original signer for an edition that has already shipped.
- **Before any update install, confirm the owner backup is verified.**

## Offline and error UX states

| State | Anti-pattern | Preferred |
| --- | --- | --- |
| Offline with a cached catalog | Red error *plus* a plain "offline" text both render | One info banner: "Showing saved copy from <date>" + Retry |
| Rate limited | Red error | Info banner that auto-clears after the wait |
| Uncertain publish (commit interrupted) | Plain text + text button | Warning banner with a Verify action |
| Outdated app | Generic "invalid" | Dedicated `OUTDATED` message (schema/version policy) |
| Storage unreadable | Red error | Keep, with the settings reset path |

- **One notice at a time.** Two overlapping messages (one red, one plain) read as a bug. Use a single `InlineBanner` with a tone and one action.
- **Throttle resume refreshes.** A refresh-on-resume that fires on every `onResume`, calls the pointer twice and rewrites the whole encrypted workspace even when nothing changed is chatty and wasteful. Skip refreshes within ~60s of the last; skip the second pointer call when the local copy was reused.
- **Show the saved date, not just "offline."** Users need to know how stale the cached copy is.

## Localization (Arabic/English, RTL)

- **Normalize both sides of search.** Apply a pure function to query and fields: strip diacritics (tashkeel) and tatweel; fold `أ إ آ` → `ا`, `ى` → `ي`, `ة` → `ه`; map Arabic-Indic and Persian digits to ASCII; lowercase with `Locale.ROOT`; collapse whitespace. Sort titles with `Collator.getInstance(Locale("ar"))`. Unit-test the normalizer with Arabic and English pairs; port the rule if a backend already normalizes.
- **Sort with a Collator, not lowercase + ROOT.** `contains(ignoreCase)` and `sort` with `lowercase(Locale.ROOT)` mishandle Arabic. Use the locale collator for ordering.
- **Label event times in their own zone.** Show "Sat 20 Dec · 17:00–19:00" for single-day events, or `from`/`until` strings, label the catalog's zone (e.g. Damascus time), and optionally add device-local time when the device offset differs (e.g. a `your_local_time` string already exists).
- **Split upcoming vs past.** Sort events by start ascending with no split so past events pile at the top. Show upcoming/ongoing first (end ?: start >= now), then past collapsed behind a chip. Include a coarse time key in the `remember` keys so recomputation is correct.
- **Write Arabic date ranges in words** ("من … إلى …"); a dash gets reordered in RTL text.
- **Check old-device time-zone data.** A fixed zone rule may be needed where device tz data is outdated.

## Intents, geo and external handling

- **Open pins with a `geo:` URI first.** On de-Googled phones, Organic Maps and OsmAnd handle `geo:lat,lon?q=lat,lon(title)`. Fall back to the OSM/web link.
- **Share and add-to-calendar need no Internet.** `ACTION_SEND` text (title, time, place, pin link) and a `CalendarContract` `ACTION_INSERT` intent (no permission) work offline; the demo is unaffected.
- **Don't fail external intents silently — including phone-call intents.** A phone-call intent (`ACTION_DIAL`, no permission) deserves the same failure feedback as share and calendar. A `startActivity` wrapped in `runCatching` with no feedback leaves the user confused. Show a "no app handles this" message (e.g. `R.string.no_handler`).
- **Unique, conflict-free filenames.** Exporting all invites under one filename invites collisions; use `<app>-invite-<name or reader>.json`.

## Sensitive-screen security

- **`FLAG_SECURE` on screens that show secrets.** Setup and Settings (invite and backup export) display the bot token and passwords. One `DisposableEffect` in the live flavor adds the flag and hides the screen from recents. Keep it flavor-scoped so the demo is unaffected.
- **Hold tokens in ViewModel memory, never the saved-state bundle.** A bot-token field kept in plain `remember` is wiped on recreation; hold it in the ViewModel (survives recreation, never enters saved state) and add a show/hide toggle.

## Map and tile hygiene

- **Identify the tile client.** A generic app-name `User-Agent` should carry version and a contact URL/email, checked against the tile provider's usage policy. The tile host should be configurable before distribution widens, since the policy restricts heavy use.
- **Mind preview sharpness vs request count.** A small bitmap stretched 2–3× can be doubled (≈12 tiles instead of 6), but fetched serially under a global lock. Leave unless it bothers you — a quality/request-count trade-off.

## Field validation and state

- **Return field-level errors, not one boolean.** One invalid boolean covering a blank/long title, missing start, end-before-start, bad contact and bad date hides the real problem. Have validation return a set of field errors and show `isError` + `supportingText`.
- **Hold editor drafts in the ViewModel.** Editors, schedule and original kept in plain `remember` discard a half-built schedule on rotation or language switch, and a refresh mid-edit can make publish return `CONFLICT`. Hold the draft in the ViewModel keyed by snapshot ID; on refresh with a new ID, warn "the rota changed; review before publishing" and rebase; confirm on Back when dirty.
- **Adaptive/monochrome launcher icon.** An empty `mipmap-anydpi-v26` means Android 8+ plates the PNG and Android 13+ themed icons cannot apply. Build an adaptive icon with a `<monochrome>` layer, and badge the demo so live and demo installs differ.
- **Heading semantics.** Screen titles as plain `Text` should use a `SectionHeader` that applies `heading()`.

## Test and verification plan

- **Unit tests (no emulator):** rota "next" including override expiry and horizon; listing validation (contact schemes, end-after-start, length limits); search normalizer and collation order; session pointer-call count after throttling; `OUTDATED` handling; backup verification against the published hash; JSON round trip and schema gating (1, 2, 3, and a future value). If a JSON library is stubbed on the JVM, a pinned test dependency enables the round-trip tests — a decision for the owner.
- **Instrumented tests:** extend demo tests for tappable cards and banners; add live-flavor tests for keystore storage, "delete local data" and owner recovery where feasible.
- **Source checks:** run the project's string/source validator after every string change; extend its regex to conditional `label(...)` forms it currently misses.
- **Manual drill (disposable group):** create with a disposable group/bot and confirm the owner banner; save a verified backup and confirm the banner clears; join with two admin + one reader invites and confirm the wrong-password message; hand over turns and publish with read-back; interrupt a publish (airplane mode after upload) and recover via Verify; resolve a competing edit; delete local data and recover with the backup file; install a newer-schema build on one device and confirm `OUTDATED` on the others; remove an admin and confirm the warning copy and that their old invite still works until rotation; reader offline launch shows one info banner; test API 24 and API 35 plus a de-Googled device for `geo:`; run Arabic/English, RTL/LTR, light/dark, large font, TalkBack.

## Roadmap phases (example ordering)

| Phase | Content | Why now |
| --- | --- | --- |
| 0 — before real data | Backup verify + nag, version compatibility, revocation warning, loss-of-group survival guidance, preview-APK hygiene; then the drill | Protects against unrecoverable loss |
| 1 — reader experience | Upcoming/past split, Arabic search, offline banner, wrong-password copy, tappable cards, date display, external-failure message, heading semantics | Largest day-to-day improvement, mostly one file |
| 2 — polish and hygiene | Refresh throttle, `geo:` first, share/calendar, `FLAG_SECURE`, tile UA, filename uniqueness, field validation, back-navigation, source-check regex | Small, independent |
| 3 — structure | Export/migration, configurable origin, date/time pickers, adaptive icon, token-in-ViewModel, week view, release shrinking, live-flavor tests | Needs design and device testing |
| 4 — later | Revocation architecture, "published by" schema, reader notifications, upload clutter, scale near limits | Architecture and schema work |

Sizing: S under half a day, M about a day, L several days.

## Open questions to raise with the owner

- Should a rota editor open outside the owner's turn, or is the gate deliberate?
- Is a pinned JSON test dependency acceptable?
- How will APK updates reach users, and who confirms versions before the first backup?
- If the provider is ever filtered for readers, is a reverse-proxy origin acceptable operationally?
- Should reader invites ever be made read-only? It changes the architecture.
- Are share/calendar intents acceptable in a demo that otherwise avoids outbound actions?
