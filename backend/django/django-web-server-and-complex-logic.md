---
title: Django - Web Server and Complex Logic
updated: 2027-01-02
created: 2026-10-11 14:46:35Z
---

# Django - Web Server and Complex Logic

This guide consolidates everything from our conversation and adds every critical detail you need to build a production-ready Django web server with complex business logic. No stone is left unturned.

---

## Parts

The guide lived as one file until 2 January 2027, then as two. It is now six documents, and each one carries a **current practice** section written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are unchanged, so a reference to "section 14" still means the same section.

| Part | Sections | What is in it |
| --- | --- | --- |
| [Setup, settings and project layout](django-setup-settings-and-project-layout.md) | 1–5 | Approach, framework choice, installation, project layout, settings per environment. |
| [Models, migrations and queries](django-models-migrations-and-queries.md) | 6 | Models, relationships, migrations and query performance. |
| [Views, templates, admin and forms](django-views-templates-admin-and-forms.md) | 7–10 | URLs and views, templates, the admin, forms and validation. |
| [Authentication, tokens and background work](django-auth-tokens-and-background-work.md) | 11–13 | Authentication, DRF and tokens, async views and task queues. |
| [Security and performance](django-security-and-performance.md) | 14–15 | Hardening, CSP, caching and query performance at scale. |
| [Testing, deployment and advanced topics](django-testing-deployment-and-advanced.md) | 16–20 | Tests, logging, the deployment checklist, advanced topics. |

## Table of Contents

1. [Choosing Your Development Approach: Instant vs. Expert Mode](django-setup-settings-and-project-layout.md#1-choosing-your-development-approach-instant-vs-expert-mode)
2. [Framework Selection: Django vs. Flask](django-setup-settings-and-project-layout.md#2-framework-selection-django-vs-flask)
3. [Installation and Environment Setup](django-setup-settings-and-project-layout.md#3-installation-and-environment-setup)
4. [Project Structure and Organization](django-setup-settings-and-project-layout.md#4-project-structure-and-organization)
5. [Settings Management (Development, Staging, Production)](django-setup-settings-and-project-layout.md#5-settings-management-development-staging-production)
6. [Models and Database](django-models-migrations-and-queries.md#6-models-and-database)
7. [Views and URL Routing](django-views-templates-admin-and-forms.md#7-views-and-url-routing)
8. [Templates and Frontend](django-views-templates-admin-and-forms.md#8-templates-and-frontend)
9. [Django Admin Interface](django-views-templates-admin-and-forms.md#9-django-admin-interface)
10. [Forms and Validation](django-views-templates-admin-and-forms.md#10-forms-and-validation)
11. [Authentication and Authorization](django-auth-tokens-and-background-work.md#11-authentication-and-authorization)
12. [Building REST APIs with Django REST Framework](django-auth-tokens-and-background-work.md#12-building-rest-apis-with-django-rest-framework)
13. [Asynchronous Views and Background Tasks](django-auth-tokens-and-background-work.md#13-asynchronous-views-and-background-tasks)
14. [Security Best Practices](django-security-and-performance.md#14-security-best-practices)
15. [Performance Optimization and Caching](django-security-and-performance.md#15-performance-optimization-and-caching)
16. [Testing Strategy](django-testing-deployment-and-advanced.md#16-testing-strategy)
17. [Logging and Monitoring](django-testing-deployment-and-advanced.md#17-logging-and-monitoring)
18. [Deployment Checklist](django-testing-deployment-and-advanced.md#18-deployment-checklist)
19. [Advanced Topics](django-testing-deployment-and-advanced.md#19-advanced-topics)
20. [Conclusion and Next Steps](django-testing-deployment-and-advanced.md#20-conclusion-and-next-steps)

## Current practice, added January 2027

Django 6.0 (December 2025) and 6.1 (August 2026) changed enough that the original text alone would mislead: native CSP, template partials, the `django.tasks` framework, `AsyncPaginator`, a higher PBKDF2 iteration count, and new Python and database floors. Each part ends with the update.

- [Current practice: which Django, and where the settings live](django-setup-settings-and-project-layout.md#current-practice-which-django-and-where-the-settings-live)
- [Current practice: migrations, N+1 queries and fetch modes](django-models-migrations-and-queries.md#current-practice-migrations-n1-queries-and-fetch-modes)
- [Current practice: template partials, streaming and admin discipline](django-views-templates-admin-and-forms.md#current-practice-template-partials-streaming-and-admin-discipline)
- [Current practice: tokens, async and the tasks framework](django-auth-tokens-and-background-work.md#current-practice-tokens-async-and-the-tasks-framework)
- [Current practice: CSP is built in, and the cost of secure defaults](django-security-and-performance.md#current-practice-csp-is-built-in-and-the-cost-of-secure-defaults)
- [Current practice: tests that fail in CI, deploys that roll back](django-testing-deployment-and-advanced.md#current-practice-tests-that-fail-in-ci-deploys-that-roll-back)

---

[Django](README.md) · [Backend index](../README.md) · [Main index](../../README.md)
