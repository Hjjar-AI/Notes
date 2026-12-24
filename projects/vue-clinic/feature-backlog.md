---
title: Vue Clinic - Feature Backlog
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# Vue Clinic - Feature Backlog

All entries are proposals from the source note; no implementation status is assumed. Preserve the shared Hospital/Clinic WebSocket requirement and the UI-only/combined scope labels.

## Scheduling, queues, and reminders

- Staff roster calendar
- WhatsApp integration for reminders
- Real‑time queue display (CronQ-Like)
- Real‑time notification via WebSocket *(single implementation for both Hospital and Clinic)*
- Export patient data in FHIR format
- Add a file‑lock guard to the scheduler – prevents duplicate reminders on any WSGI server.
- **Push notification infrastructure** – introduce a basic service that sends real‑time appointment reminders via SMS or email (start with a dummy logger; add a provider later).

## Clinical workflow and interoperability

- "Mark as Favorite" star for diagnoses and medications
- Quick‑add buttons for common medications
- Import from FHIR resources
- Allow drag‑and‑drop to reschedule appointments

## Billing, finance, and stock

- Inventory management for medications
- Multi‑currency support
- Interactive financial dashboards *(frontend‑backend combined)*
- Payment reminders UI *(frontend)*
- Stock level alerts *(frontend)*
- Billing history and invoices UI

## Localization and operations

- **Implement i18n** – replace all hardcoded Arabic strings with a proper translation system
- **Automated daily backup job** – add a scheduler task that calls `BackupService.create_full_backup()` and stores the ZIP in a configurable backup directory.

## Future architecture and tools

Original source IDs are retained for cross-reference; they are not priority or implementation-order numbers.

75. Standard feature blueprint: `api.ts`, `routes.ts`, `store.ts`, `types.ts`, `constants.ts`, `validation.ts`, `composables.ts`, `permissions.ts`, `components/`, `pages/`, `utils/`, `index.ts`.

76. Group files by feature, not by type – e.g., `features/billing/{components, composables, types}`.

31. **Response mapper** – transform raw API responses once, so components receive clean data.

32. **Global search engine with saved search framework** – unified search across patients, visits, etc.

28. **Schema‑driven form builder** – describe fields with metadata and auto‑generate forms.

23. **Barrel files (`index.ts`)** – simplify imports with re‑export files per folder.

16. **API response normalization** – flatten nested relational payloads into entity maps for O(1) lookups.

14. **Expose store state as `readonly()`** – force mutations through actions to prevent accidental direct writes.

15. **Versioned browser storage schemas** – add a version key and migration functions for `localStorage` data.

## Scope each proposal

Before implementation, record the user/problem, dependencies, acceptance criteria, priority, and status. Data/schemas under `بيانات ومخططات` are reference inputs, not generated replacements. Decide reminder provider, delivery guarantees, and backup retention from the actual project requirements rather than inventing them.

## Customer feature-selection checklist request

Carried over from notes exported on 30 November 2026.

- has a clinic app (uploaded as Clinic-frontend-main.zip and Clinic-backend-main.zip) with many features; wants customers to pick only the features they need, because maintenance will get harder and customers may not truly need edge features
- wants the feature checklist in Arabic
- wants an HTML page where customers tick features and it generates a PDF; the file must work offline
- wants the generated PDF in A5 size with a card design
- asked to add an introduction explaining why the list exists and how to balance the choices against added maintenance and implementation difficulty
