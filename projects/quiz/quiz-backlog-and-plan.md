---
title: Quiz - Plan
updated: 2026-10-11 15:55:40Z
created: 2026-10-11 14:46:34Z
---

# Quiz - Plan

## Existing backlog

- [ ] Internationalization
- [ ] User Registration: public registration endpoint; currently users are created by admins (source note; verify against the application before implementation).
- [ ] Nice-to-have / proposed killer features: use the feature catalog to choose and scope candidates.
  - [ ] قسم تعليمي للأساسيات: «تعلم كيف تؤدي كذا».

## Define the next item

Record the target user, behavior, dependencies, acceptance criteria, priority, and current status before implementation. Preserve unknowns as questions; do not promote historical catalog estimates/status to verified implementation facts.

## Project material

- Feature catalog: overview and eight detailed domain guides under `ميزات`.
- Question extraction: two separate importer contracts under `استخراج الأسئلة`; select the contract before using a prompt.
- Participant invitation draft under `تواصل`; [Windows launch script and setup guide](../../tools/launchers/windows-launcher-waitress-and-nginx.md) under `تقنية/Scripts/Launchers`.

Database migration: [SQLite to MariaDB and Memcached](../../backend/databases/django-sqlite-to-mariadb-and-memcached.md). Migration work requires a separate explicit request.
