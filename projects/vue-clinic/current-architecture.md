# Clinic: current architecture and decisions

Repositories: `Hjjar-AI/Clinic-backend` and `Hjjar-AI/Clinic-frontend`. This is newer than the earlier schema proposals in this folder. The repositories hold exact commands and contracts.

## Stack

- Django with DRF, API on port 5019 under `/api/v1/`. Supported Python 3.12 to 3.14.
- Vue with Vite on port 5173. Node 22.18+ or 24.12+, with pnpm.
- Development: SQLite and one launcher for both servers. Production: external database and shared cache; SQLite is rejected.

## Invariants to preserve

- The server owns permissions. Edits carry the opening version (`If-Match`).
- Signed revisions and issued PDFs are immutable. Printing again reuses the exact bytes.
- Unknown and year-only birth dates, permanent file numbers and nonblocking duplicate review are kept.
- Archiving keeps history; pseudonymization keeps signed identities.
- Migrations, tests, builds and dependency changes need explicit permission.
- Application migration files were removed on request; a fresh schema is a deliberate step and old databases are not compatible.

## Delivery

Windows and Linux folder bundles come from a manual workflow that needs an exact frontend commit, verifies each archive on its own system and can prepare a draft release. No workflow publishes or deploys.

Related guides: [release verification](../../operations/deployment/verify-release-bundles.md), [UI ownership](../../frontend/ui-ownership-themes-and-rtl.md) and [Waitress hosting](../../operations/deployment/host-and-update-python-web-app.md).

*From project documents supplied on 23 December 2026; not re-tested here.*
