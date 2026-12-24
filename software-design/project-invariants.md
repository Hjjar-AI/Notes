# Rules worth fixing early

Candidate rules for a project's `AGENTS.md` or requirements. Adopt the ones that apply and change the values. The project named after a rule is an example of where it was used.

[Software design](README.md)

## Contracts and permissions

- The server owns permissions and contracts. Clients never invent endpoints, fields or capabilities (used in Quiz, Clinic).
- Personal history is scoped to its user; an all-users view is permitted separately (Quiz).
- Edits carry the version they opened, such as with `If-Match` (Clinic).
- A client connects only to the configured origin, with a valid certificate chain and hostname and no trust-all mode (Quiz).
- Join only with a password-protected connection file; keep credentials and chat IDs out of source, logs and exports (ShiftReport).

## Records

- Signed revisions and issued documents are immutable. Reprinting reuses the exact bytes (Clinic).
- Keep unknown and year-only birth dates, permanent record numbers and a duplicate review that does not block (Clinic).
- Archiving keeps history; pseudonymizing keeps signed identities (Clinic).
- A day label is only a label unless something is designed to depend on it (e.g., a shift rollover time on a report, ShiftReport).

## Publishing and formats

- Publishing needs review and confirmation, never a single tap (ShiftReport).
- Unknown or newer shared state fails closed instead of looking empty (ShiftReport).
- Decide whether old formats are read at all; "current formats only" is a legitimate choice that must be written down (ShiftReport).

## Interface

- Digits, direction and first layout are specified for RTL, such as digits shown as 123 and RTL on the first frame (ShiftReport).
- Touch targets are at least 48 dp. Severity colors are not reused for accent or diagnosis (ShiftReport).
- Exam and recall screens keep the reveal guard, and the case appears before its question in every reader and review (Quiz).
- Theme changes are coordinated across app, web and PDF palettes (Quiz).
- Demo data is offline, fictional and marked DEMO on every exported page (ShiftReport).
- Every new string is added in every supported language (Munassiq: Arabic and English).

## Roles, approvals and builds

- Role grants can be independent; an administrator may still need a second role to create content (Munassiq).
- Migrations, tests, builds and dependency changes each need permission (ShiftReport, Clinic).
- Production rejects development fallbacks, such as SQLite instead of the external database (Clinic).
- Hosted workflows run only by manual dispatch, and none publishes or deploys by itself (Munassiq, Clinic).

*Examples come from project notes and documents up to 23 December 2026; not re-tested here.*
