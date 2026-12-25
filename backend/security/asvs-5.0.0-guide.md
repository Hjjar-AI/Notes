---
title: OWASP ASVS 5.0.0 — Comprehensive Guide
created: 2026-12-25
---

# OWASP ASVS 5.0.0 — Comprehensive Guide

The [OWASP Top 10:2025](owasp-top-10-2025-guide.md) names the risks of an application. It cannot be tested — it does not say how much, or at what level. The **OWASP Application Security Verification Standard (ASVS)** turns the list into verifiable requirements. This guide is the full reference for that standard — the [web Top 10 guide](owasp-top-10-2025-guide.md) §9 is the ten-line version.

> Project-neutral: keep each project's exact acceptance criteria, results and evidence in that project's repository. Cite `v5.0.0-<chapter>.<section>.<requirement>` — e.g. `v5.0.0-1.2.5` — because requirement numbers change across major releases.

## Contents

- [1. What ASVS is](#1-what-asvs-is)
- [2. Version history and release status](#2-version-history-and-release-status)
- [3. Levels](#3-levels)
- [4. The 17 chapters](#4-the-17-chapters)
- [5. Top 10:2025 → ASVS mapping](#5-top-102025--asvs-mapping)
- [6. Acceptance criteria and verification](#6-acceptance-criteria-and-verification)
- [7. CI usage](#7-ci-usage)
- [8. References](#8-references)

## 1. What ASVS is

The ASVS is an open standard maintained by the OWASP Foundation, providing a list of security requirements for designing, developing, testing and verifying modern web applications and services. Every requirement is testable — each can be checked in a design review, a code review or a test, and each carries an identifier in the form `<chapter>.<section>.<requirement>` (e.g. `1.2.5`). Because identifiers change between versions, reports and tools should write requirements in the versioned form: `v5.0.0-1.2.5`.

It is a verification standard — not a process model, not a maturity framework. It tells you **what must be true**. The [OWASP Top 10:2025](owasp-top-10-2025-guide.md) tells you where attacks land, and [SAMM](owasp-top-10-2025-guide.md) (Software Assurance Maturity Model, referenced in §8 of the web guide) tells you how to build the program over time.

## 2. Version history and release status

| Version | Status |
| --- | --- |
| **5.0.0** | **Current.** Published 30 May 2025 (released live at Global AppSec EU, Barcelona). 345 requirements across 17 chapters. |
| 5.0.1 | **Next target** — patch release expected (removed duplicates/outdated requirements, possibly less stringent). An app that complied with 5.0.0 will comply with 5.0.1. |
| 4.0.3 | Superseded (October 2021). |

ASVS 5.0 is a major release from 4.x — requirements were reorganized and renumbered, so an ASVS 4.x checklist cannot be treated as a subset of 5.0.

## 3. Levels

| Level | Requirements | What it covers | Who it suits |
| --- | --- | --- | --- |
| **Level 1** | 70 (~20%) | First-layer controls that need no other weakness to succeed | Any application — the floor |
| **Level 2** | 183 more (253 of 345, ~70%) | Less common attacks or stronger protection of common ones — **the default target** | Most applications |
| **Level 3** | 92 more (345 total, high assurance) | Defense-in-depth and hard-to-implement controls | High-impact systems; explicit decision by the team |

An application that satisfies all Level 1 and Level 2 requirements is Level 2. Level 3 is not a "better Level 2" — it adds controls for extraordinary assurance, and OWASP says a per-project decision.

## 4. The 17 chapters

| Chapter | Name | What it verifies |
| --- | --- | --- |
| **V1** | Encoding and Sanitization | Untrusted data is never interpreted as code: injection prevention, output encoding, safe deserialization, memory-safe string handling |
| **V2** | Validation and Business Logic | Input matches business expectations; flows run in order and cannot be skipped; anti-automation limits (V2) |
| **V3** | Web Frontend Security | Browser protections: cookie setup, security headers, origin separation (CSRF/CORS), external resource integrity |
| **V4** | API and Web Service | Generic web service security, HTTP message structure, GraphQL and WebSocket controls |
| **V5** | File Handling | Upload, storage, download: size and type limits, safe storage, safe filenames |
| **V6** | Authentication | Passwords, brute force, recovery, MFA, identity providers (47 reqs) |
| **V7** | Session Management | Unique, non-guessable, expiring, invalidated sessions |
| **V8** | Authorization | General + operation-level + object-level access control |
| **V9** | Self-contained Tokens | Token source, integrity, content |
| **V10** | OAuth and OIDC | Clients, servers, consent |
| **V11** | Cryptography | Inventory, approved algorithms, hashing, random values, public key, in-use data |
| **V12** | Secure Communication | TLS for external and internal traffic, current protocol versions, trusted certificates |
| **V13** | Configuration | Secure defaults, backend component authentication, secrets management, unintended information leakage |
| **V14** | Data Protection | Sensitive data identification, classification, protection — server and client side |
| **V15** | Secure Coding and Architecture | Dependency and component risk, defensive coding, safe concurrency |
| **V16** | Security Logging and Error Handling | Security events, log protection, error handling — note: L1 = 0 |
| **V17** | WebRTC | TURN servers, media, signaling |

## 5. Top 10:2025 → ASVS mapping

The Top 10 names the risks; ASVS turns each into acceptance criteria. This mapping is a practical reading (not an official OWASP mapping):

| Top 10:2025 category | Primary ASVS chapters |
| --- | --- |
| A01 Broken Access Control | V8, V10, V7 |
| A02 Security Misconfiguration | V13, V3, V12 |
| A03 Supply Chain Failures | V15, V13 |
| A04 Cryptographic Failures | V11, V12, V14 |
| A05 Injection | V1, V2 |
| A06 Insecure Design | V2, V15 |
| A07 Authentication Failures | V6, V7, V10, V9 |
| A08 Software or Data Integrity | V13, V15, V12 |
| A09 Logging and Alerting Failures | V16 (with V13 for log integrity) |
| A10 Mishandling of Exceptional Conditions | V16, V2 |

## 6. Acceptance criteria and verification

**Acceptance criteria**: write them per Top 10 category (see §5) at Level 2 for your application. Level 3 applies to the classic high-assurance cases — mission-critical systems, financial systems, critical-infrastructure — decided per project, not by default.

**Verification**: the Top 10 says nothing about how the criteria are checked. ASVS defines what must be true; the checks come from the adopting organization:
- Design review — does the requirement apply? What level is it?
- Code review — is the requirement implemented?
- Test — has the requirement been verified in a running system?

ASVS does not certify — a passing ASVS audit does not mean the application is secure; it means the specified requirements were verified.

## 7. CI usage

ASVS is a verification standard, not a gate itself — the §11 CI gate in the web Top 10 guide (authz smoke test, configuration diff, SBOM diff, fault injection, detection smoke test) is the right place to evidence it. Section-level checks:

- **Two-account authz test** (A01 / V8) — two API identities; cross-account read must be denied.
- **Configuration baseline diff** (A02 / V13) — drift report and header/TLS scan against the hardened baseline on every deploy.
- **SBOM and dependency audit** (A03 / V15) — SBOM diff on each release; fail on a new transitive dependency without review.
- **Fault-injection smoke tests** (A10 / V16) — kill, delay, malform or exhaust the top dependencies; the system must deny and degrade predictably.
- **Detection smoke test** (A09 / V16) — simulate an auth-failure burst in a test environment; assert the alert fires.

## 8. References

- OWASP ASVS project — `owasp.org/www-project-application-security-verification-standard`
- OWASP Top 10:2025 project — `owasp.org/www-project-top-ten`
- OWASP ASVS 5.0.0 PDF — `asvs.owasp.org/v5.0.0/`
- OWASP/ASVS repository — canonical source (v5.0.0 branch, next target 5.0.1)
- In-library companion: [web Top 10:2025 guide](owasp-top-10-2025-guide.md) (the ten-line §9)
