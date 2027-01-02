---
title: Programming foundations - Index
---

# Programming foundations: twelve guides

A beginner course for someone who is building real software with AI as a pair, in one stack: **Python with Flask or Django, Vue 3 with Vite, and Kotlin with Jetpack Compose on Android**. Read in order the first time; afterwards each guide is a reference with a cheat sheet and exercises at the end.

[Learning and research](../README.md) · [Library index](../../README.md)

These guides teach the tool, not the library's opinions. Where a topic already has a deep guide in this repository, the course links to it instead of repeating it: the course gets you to the point where the deep guide makes sense.

## The twelve

| # | Guide | What you can do afterwards | Sections |
| --- | --- | --- | --- |
| 1 | [Git](01-git.md) | Save work in commits you can explain, undo a mistake without panic, and recover a broken branch | Mental model, setup, `.gitignore`, daily loop, commit messages, history, undo, branches, conflicts, stash, remotes, tags, leaked secrets, AI workflow |
| 2 | [HTTP, status codes and JSON](02-http-and-json.md) | Read a request in the browser, design a small API, and understand why a 500 is not the client's fault | URL anatomy, request and response, methods, status codes, headers, JSON, Flask example, DRF, Vite proxy |
| 3 | [Reading errors and logs](03-errors-and-logs.md) | Take any error message apart: the last line, the frame that matters, the cause | Python tracebacks, Django and Flask errors, JavaScript and Vue, Android logcat, Gradle build failures |
| 4 | [Databases and basic SQL](04-databases-and-sql.md) | Model tables, write a join, add an index for a reason, and change rows without losing data | Tables, insert, select, safe update and delete, grouping, joins, indexes, transactions, SQL injection, ORM, Room, migrations, backups |
| 5 | [Login and permissions](05-login-and-permissions.md) | Implement a session login for the web and token login for Android without storing passwords badly | Password hashing, sessions, cookies, CSRF and XSS, JWT in plain words, Django with Vue, DRF with Android |
| 6 | [Linux basics](06-linux-basics.md) | Work on a server without copying commands you do not understand | Terminal, navigation, files, search, pipes, users and `sudo`, permissions, processes and ports, services, SSH |
| 7 | [Testing](07-testing.md) | Write one good test, then a suite that catches regressions in Python, Vue and Android | Kinds of tests, what to test, pytest, Flask, Django, Vitest, Playwright, Android tests, CI |
| 8 | [Deployment and networking](08-deployment-and-networking.md) | Choose how an app is reached — LAN, private network or public server — and set it up | IP addresses, ports, DNS, port forwarding, CGNAT, three recipes, Docker Compose, reverse proxy, TLS |
| 9 | [Project structure](09-project-structure.md) | Lay out a full-stack repository that a second person (or an AI) can work in | Principles, one repository, the API contract, per-framework layout, configuration, naming, rules for your AI, safe refactoring |
| 10 | [Reviewing AI code](10-reviewing-ai-code.md) | Review a generated change in five passes and refuse the ones that only look finished | Your role, asking well, the plan first, reading a diff, five passes, red flags |
| 11 | [Security and recovery](11-security-and-recovery.md) | Handle secrets, untrusted input, dependencies and backups, and know what to do after a leak | Secrets, accounts, injection, file uploads, server settings, dependencies, Android, AI tools, personal data, backups, recovery playbooks |
| 12 | [Android basics](12-android-basics.md) | Build, sign and release a Compose app without the usual lifecycle and permission bugs | Project anatomy, lifecycle, Compose, state, coroutines, navigation, background work, permissions, storage, accessibility, performance, signing, release |

## How to use the course

- **One guide per sitting.** Each ends with a practice lab, a cheat sheet and a self-check. Do the lab before the next guide; reading without doing is why the fourth guide feels hard.
- **Keep a project open.** Every guide assumes you have a small app of your own to apply it to. The course's own examples build one: a task list with a Vue front end, a Django or Flask API and an Android client.
- **Use the AI, but review it.** Guides 1 and 10 exist for the workflow the other ten are learned in: the AI writes, you read the diff, you decide.
- **Skip nothing in 1, 3 and 7.** Git, error reading and testing are the three skills that turn AI output into software you can maintain.

## The stack

| Layer | What the guides use | Notes |
| --- | --- | --- |
| Backend | Python 3.13, Flask, Django, Django REST Framework | Examples are runnable and small; Django is the default for anything with users and data |
| Database | SQLite for practice, PostgreSQL for production | MySQL and MariaDB appear only where they differ |
| Frontend | Vue 3, Vite, Vitest, Playwright | Composition API throughout |
| Mobile | Kotlin, Jetpack Compose, Gradle | Android Studio as the IDE |
| Tooling | Git, GitHub Actions, Docker Compose, Nginx, Tailscale | Each is introduced where it is needed, not before |

Version-specific advice is dated where it will expire — the store rules in guide 12 and the deployment recipes in guide 8 are the two that move fastest. Everything else is stable enough to learn from.

## Relationship to the rest of the library

- **Git** has a full folder of its own: [repository hygiene](../../git/repository-hygiene.md), [branches and conflicts](../../git/branches-and-conflicts.md), [history rewrites and secret cleanup](../../git/history-rewrites-and-secret-cleanup.md). Guide 1 is the beginner subset.
- **Linux** has a deeper path under [systems/linux](../../systems/linux/README.md) — services, firewalls, SSH, low-memory machines.
- **Deployment** is a topic with its own folders: [operations/nginx](../../operations/nginx/nginx-essentials.md), [hosting providers](../../operations/hosting-providers/README.md), [local DNS and intranet hosting](../../networking/local-dns-and-intranet-hosting/README.md).
- **Security** continues into [backend/security](../../backend/security/README.md) — OWASP Top 10 2025, API Security Top 10, ASVS 5.0.0 — and into the [security audit review](../../agent-workflows/prompts/security-and-compliance/security-audit-review.md) you give an AI before shipping.
- **Android** continues into [android/](../../android/README.md): the [Kotlin and Android roadmap](../../android/kotlin-android-learning-roadmap.md), build toolchains, signing and release automation.
- **Ordered reading across the whole library**, including routes that skip the beginner material, are in [learning paths](../../library/learning-paths.md).

Sources and checks: these twelve guides were written as one beginner course, kept intact and re-checked against the library's deeper material, which they link to rather than duplicate. Commands, framework names and version-sensitive claims were checked against current vendor documentation in January 2027; the repository's link and snippet checks pass over the folder. Source-only review: no project in this course was built, deployed or run here, so treat the "you can do this afterwards" column as the course's own claim rather than a measured outcome.
