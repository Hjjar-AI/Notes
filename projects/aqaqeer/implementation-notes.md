# Aqaqeer (عقاقير): implementation notes

Repository: <https://github.com/Hjjar-AI/Aqaqeer>, branch `Final`. Its `docs/` folder owns the requirements, file formats, operations, the Arabic user guide and the validation record.

Android app showing which medicines are available in each of 1–5 pharmacy sections. No quantities, patients or prescribing; no server.

## How it differs from the [early requirement notes](product-requirements.md)

| Early idea | Current documents |
| --- | --- |
| App as server, or Telegram | Telegram private group with one pinned encrypted snapshot |
| Quantities or low/out | Three states: available, low, out |
| Optional passcode or fingerprint lock | No reader lock; admin needs a PIN once per device |
| Optional prices | No prices |
| Connection file expires after 30 days | No expiry in the file; lockout needs token and key rotation |
| Admins create accounts | No accounts; readers and admins share credentials and a key |

## Design

- Kotlin, Compose, Hilt, Room with SQLCipher; key wrapped by Android Keystore. Minimum SDK 23, target 37.
- Arabic-only right-to-left interface; scientific names lead.
- Connection files (`.aqz`) and backups (`.aqbak`) use PBKDF2-HMAC-SHA256 (200,000 rounds) and AES-256-GCM, limited to 10 MiB and 64 MiB.
- Reader/admin limits are enforced by the app, not by Telegram.
- One administrator publishes at a time; there is no atomic lock. Change history stays on each device.
- Standard, demo and production have separate application IDs. The demo has 40 sample entries with fictional stock.

## Status recorded in the documents

- Release `0.0.13` passed signing and package inspection; Android 6 support is a preview.
- Open: signed APK installation and update rehearsal, backup and restore acceptance, printing and TalkBack.
- Later source changes, including the December 1 logo recolouring and the 21 December UI review work, are not in `0.0.13`.
- Licence: Apache-2.0, with third-party notices.

Related: [verification tooling](verification-tooling.md) and [Telegram as a shared store](../../networking/telegram/telegram-as-a-shared-store.md).

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*
