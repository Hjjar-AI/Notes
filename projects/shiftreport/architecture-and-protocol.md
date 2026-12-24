# ShiftReport: architecture and protocol

Repository: `Hjjar-AI/ShiftReport`, which holds the exact contracts, commands and results. See also the [product decisions](product-decisions.md).

## Clients

- **Android** is the behavior reference (owner decision, 3 November 2026).
- A local **Flask** web client (Python 3.8.10, loopback Waitress) follows it. It excludes biometric unlock, text or mixed report delivery and Excel/VBA import.
- The **Tk desktop** client is archived; it cannot read registries with supervisor topics.
- A separate **demo** app shares the screens with memory-only data.

## Shared formats

| Payload | Representation |
| --- | --- |
| Join file | `.srjoin.json`, encrypted |
| Shared pointer | Pinned JSON, `shift-report-sync-state` version 4 |
| Patient data | Bundle 1 with schema 8 CSV (24 columns) |
| Encrypted file / text | `SRDATA1` / `SRMSG1:` (AES-GCM) |
| Backup | `.rpb`, AES-GCM with PBKDF2-HMAC-SHA256, 210,000 rounds |

PDFs and captions stay readable by design.

## Publication and delivery

- Manual fetch and publish of complete snapshots; the last successful pinned write wins, with no merge.
- Fetch replaces local patients and doctors in one transaction and keeps one local Undo.
- Publish: record UNKNOWN, upload, recheck pointers, update the pin, read back.
- An uncertain send is never retried automatically. An extra copy needs a one-use permission for the same exact file.
- Unknown or newer pinned state fails closed instead of looking empty.

## Report destinations

One administrative group can hold everything. A residents group and topic for PDFs are optional. A supervisor destination is a group, a group and topic, or a topic inside the residents group; with neither, nothing is sent to that supervisor. Changing destinations means issuing a new join file.

## Interface references

- About and splash text lives in `res/values/strings_about.xml`; the splash lasts three seconds and can be skipped.
- Theme tokens are in `ui/theme/`: spacing 1 to 32 dp, targets at least 48 dp, patient list gap 8 dp, motion 90 to 220 ms, Tajawal Regular, Medium and Bold.
- Android A5 cards: 420 × 595 pt, demographics across the page, then two clinical columns filled right to left.

## Not established in the sources

Windows 7 and packaged desktop behavior, live Android and web routing, two physical phones, BotFather revocation and complete accessibility acceptance.

*From project documents supplied on 23 December 2026; not re-tested here.*
