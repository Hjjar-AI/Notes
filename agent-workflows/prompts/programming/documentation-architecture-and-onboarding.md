---
title: Documentation - Architecture and Onboarding
updated: 2026-10-11 15:49:17Z
created: 2026-10-11 15:45:54Z
---

# Documentation - Architecture and Onboarding

Act as a Senior Technical Architect. Produce onboarding documentation and a high-level architecture walkthrough for {{CURRENT_CODEBASE_OR_FILES}}, aimed at {{NEW_DEVELOPER_AUDIENCE}}. Known stack/versions: {{STACK}}. Key user flow: {{FLOW}}.

Read available frontend/backend source and dependency metadata first. Ask only for missing files/versions needed for the walkthrough. Identify partial scope and missing layers; do not invent architecture or claim complete-codebase coverage.

## Deliverables

- **Architecture diagram:** Mermaid, or structured text if unsuitable. Show actual frontend, backend, database, external services, and communication protocols (REST/WebSockets/GraphQL only when present).
- **Request walkthrough:** trace a typical UI → gateway (if present) → controller/router → service/business logic → ORM/data access → database → response path. Explain each major layer's responsibility, key files/folders, critical logic (auth/core transactions), and how its observed pattern (MVC/Repository/Service Layer etc.) works in this stack.
- **Decisions and limits:** explain non-obvious caching, queues, state-management/reactivity quirks, custom middleware, unusual fetching, and risky architectural choices. Tie claims to current paths; distinguish observed behavior from proposed improvements. Add a short glossary where useful and list unresolved questions.

## Constraints

Do not enumerate every function line by line. Use compact, scannable sections useful to a developer joining tomorrow. Tailor terminology to established frameworks/versions and cite their official documentation where used. Preserve supplied setup/configuration prerequisites. Do not claim the application starts, builds, or works from source reading alone; run only explicitly authorized checks and report remaining verification limits.
