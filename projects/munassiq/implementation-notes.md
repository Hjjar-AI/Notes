# Munassiq (مُنسِّق): implementation notes

Repository: <https://github.com/Hjjar-AI/Munassiq>, integration branch `Final`. A Django API with a server-rendered Arabic-first dashboard, plus Android editions. The repository holds the exact commands and current status.

## Editions

| Edition | Application ID | Storage |
| --- | --- | --- |
| Backend | `org.munassiq.app` | Own server |
| Telegram live | `org.munassiq.app.telegram` (debug preview adds `.preview`) | Private Telegram group |
| Telegram demo | `org.munassiq.app.telegram.demo` | Offline, fictional data |

## Decisions that refine the [requirements](requirements.md)

- Minimum Android is 7.0 (API 24), not Android 6, so Network Security Config is available.
- A Telegram-backed edition exists beside the server edition.
- All hosted workflows are manual dispatch.
- Android builds run on the owner's machine or in manual workflows, not by an agent without permission.
- Roles are independent grants; organizer is still required to create content, even for admins.
- Every new Android string goes in both Arabic and English resources.

## Status recorded in the sources

- Backend tests: 197 passed (workflow 11, 23 December 2026).
- Android emulator suites passed on API 24 and 35 for commit `eb006e3` (21 December 2026). Later UI changes were not compiled.
- Not verified: production HTTPS, real email and push delivery, real phones, backup restore.

## Data source

City data comes from GeoNames (CC BY 4.0); keep the attribution. See [seeding location data](../../backend/databases/seeding-location-data.md).

## Reusable guides fed by this project

[Home server deployment](../../operations/deployment/home-server-with-static-ip-https.md), [Android server connection](../../android/devices-and-ui/connecting-to-a-self-hosted-server.md), [Telegram as a store](../../networking/telegram/telegram-as-a-shared-store.md) and [accounts and sessions](../../backend/security/sessions-permissions-and-private-storage.md).

*From project documents supplied on 23 December 2026; not re-tested here.*
