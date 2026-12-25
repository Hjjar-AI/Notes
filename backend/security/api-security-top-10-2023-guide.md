---
title: OWASP API Security Top 10 2023 — Comprehensive Guide
created: 2026-12-25
---

# OWASP API Security Top 10 2023 — Comprehensive Guide

This guide is the API-specific companion to the [OWASP Top 10:2025](owasp-top-10-2025-guide.md). It covers the risks that are specific to APIs — while the web Top 10 describes where attacks land across a whole application, this list ranks what happens when the attack surface is an API called programmatically by many clients and many other systems.

> Project-neutral: keep each project's exact findings, decisions and evidence in that project's repository. Cite `API1:2023`, `API2:2023`, etc. — the IDs are the stable identity of each risk.

## Contents

- [1. About the 2023 edition](#1-about-the-2023-edition)
- [2. How it differs from the web Top 10:2025](#2-how-it-differs-from-the-web-top-102025)
- [3. The ten risks](#3-the-ten-risks)
  - [API1: Broken Object Level Authorization](#api1-broken-object-level-authorization)
  - [API2: Broken Authentication](#api2-broken-authentication)
  - [API3: Broken Object Property Level Authorization](#api3-broken-object-property-level-authorization)
  - [API4: Unrestricted Resource Consumption](#api4-unrestricted-resource-consumption)
  - [API5: Broken Function Level Authorization](#api5-broken-function-level-authorization)
  - [API6: Unrestricted Access to Sensitive Business Flows](#api6-unrestricted-access-to-sensitive-business-flows)
  - [API7: Server-Side Request Forgery](#api7-server-side-request-forgery)
  - [API8: Security Misconfiguration](#api8-security-misconfiguration)
  - [API9: Improper Inventory Management](#api9-improper-inventory-management)
  - [API10: Unsafe Consumption of APIs](#api10-unsafe-consumption-of-apis)
- [4. What changed from 2019](#4-what-changed-from-2019)
- [5. Testing approach](#5-testing-approach)
- [6. Mapping to the web Top 10:2025 and ASVS 5.0.0](#6-mapping-to-the-web-top-102025-and-asvs-500)
- [7. References](#7-references)

---

## 1. About the 2023 edition

The OWASP API Security Top 10 is an awareness document from the OWASP API Security Project. The 2023 edition is the **current** edition — OWASP has published only two editions (2019 and 2023), and no newer edition exists as of this writing. Each risk carries a stable identifier (`API1`–`API10`), which is the recommended way to cite the list, e.g. `API7:2023`.

The list is maintained by a community effort built on real-world API breach and bug-bounty data, consulted specialists and OWASP's Risk Rating Methodology. The ranking reflects OWASP's prioritization — API1 first does not mean it is the most frequent failure in every system; it is the risk most likely to be exploited in practice.

## 2. How it differs from the web Top 10:2025

| Aspect | Web Top 10:2025 | API Security Top 10:2023 |
| --- | --- | --- |
| Scope | Whole application | The API as a programmatic attack surface |
| Clients | Browsers, users | Programmatic clients, scripts, third-party integrations, server-to-server |
| Ranking basis | 2021-2025 data, community survey, expert review | Bug-bounty/breach incidents + Risk Rating Methodology |
| Leading risks | A01 Broken Access Control (#1) | API1 Broken Object Level Authorization (#1) |
| Dedicated risk families | Few — injection, misconfiguration | Built around authorization boundaries: object, property, function |
| Dedicated risk families beyond | Supply chain, exceptional conditions | Inventory/lifecycle, safe consumption, business-flow automation |

They overlap — A01, A02, and the SSRF-related patterns appear in both — but they are not interchangeable. Treat the web Top 10 as the overall program baseline (see the [web Top 10:2025 guide](owasp-top-10-2025-guide.md)) and this list as the API-specific testing checklist.

## 3. The ten risks

### API1: Broken Object Level Authorization

**What goes wrong.** An endpoint fetches an object by an ID supplied by the client but never verifies that the requesting caller owns the object.

**Typical failure.** `GET /api/orders/1234` returns another user's order when the ID is changed (`1235`); the endpoint authorizes the action but not the object.

**Test.** Request another user's private object with the current user's token, and after the change, confirm the response is denied. Repeat with object IDs in every path and query parameter, including vector/pagination parameters.

**Mitigation.** Enforce object-level authorization on every read and write, not just at list boundaries; use opaque references (or signed/time-stamped tokens) instead of predictable sequential IDs; derive ownership from the authentication context, never from client-supplied fields; add tests that prove cross-account access is denied.

**Cross-references.** Web Top 10:2025 A01 — same category, broader scope. ASVS 5.0.0 §V8/V10.

### API2: Broken Authentication

**What goes wrong.** Login, token, or credential handling lets attackers act as a different user — weak tokens, session gaps, predictable credentials, missing expiry.

**Typical failure.** Session tokens that never expire or that are reused across contexts; credentials in query strings; bearer tokens accepted from any source.

**Test.** Try to replay, reuse, or extend a captured credential; verify expiry, rotation, revocation and password-reset behavior; check that expired or revoked credentials are rejected.

**Mitigation.** Strong credentials and tokens; server-side session and token expiry; rotation on privilege changes; opaque/signed tokens; never pass credentials in URLs; rate-limit credential endpoints.

**Cross-references.** ASVS 5.0.0 §V6, §V7 (sessions), §V10 (OAuth/OIDC).

### API3: Broken Object Property Level Authorization

**What goes wrong.** The API authorizes access to an object but not to its individual properties — callers read or write fields they should not touch.

**Typical failure.** Extra fields sent in a PATCH are honored (mass-assignment-style), or a response includes fields the caller is not entitled to see.

**Test.** Compare response fields by role; add an extra writeable field and see whether the API honors it; confirm enum/list filter fields behave the same way.

**Mitigation.** Filter both read and write at the property level; reject unknown or read-only fields; keep response documents minimal (only the fields the caller is entitled to); test boundary conditions on enums, IDs and nested objects.

**Cross-references.** Web Top 10:2025 A01 (object-level scope) — property level is the deeper variant. ASVS 5.0.0 §V8.

### API4: Unrestricted Resource Consumption

**What goes wrong.** Missing limits let requests exhaust CPU, memory, bandwidth, or paid services — denial of service or runaway cost.

**Typical failure.** No request size cap, no rate limit, no per-tenant or per-identity budget; paginated responses without pagination bounds.

**Test.** Send bursts, oversized inputs, huge page sizes and long-running queries; observe whether the server cancels, rejects, or degrades; verify response time remains bounded.

**Mitigation.** Per-identity and per-tenant budgets; rate and size limits; bounded pagination; timeouts and circuit breakers; operational monitoring on consumption metrics.

**Cross-references.** Web Top 10:2025 A09 (detection/alerting) and A10 (exceptional conditions). ASVS 5.0.0 §V1/V2.

### API5: Broken Function Level Authorization

**What goes wrong.** Regular users can call administrative or privileged functions — clear separation between regular and admin functions is missing.

**Typical failure.** A `GET /admin` endpoint reachable by any authenticated caller; an internal operation accidentally exposed to external clients.

**Test.** Call admin endpoints with a normal user token and with the wrong method; test every HTTP method (GET/POST/PUT/DELETE) for the same function; verify authz fails at the function boundary.

**Mitigation.** Separate regular and privileged routes (or gates) — not just flag checks inside handlers; fail-closed access control; test method-mismatch and unmatched-endpoint behavior.

**Cross-references.** Web Top 10:2025 A01. ASVS 5.0.0 §V8.

### API6: Unrestricted Access to Sensitive Business Flows

**What goes wrong.** Automation (scripts, bots) abuses legitimate flows — sign-up, checkout, password resets, payment — at scale.

**Typical failure.** A "free signup" endpoint at 10,000/minute; a checkout flow with no per-account or per-device cap.

**Test.** Script the flow (sign-up, password reset, coupon redemption, checkout) and observe whether per-account and per-device limits, honeypots, and human-verification slow it down.

**Mitigation.** Velocity and budget caps per account/device; human-interaction checks; CAPTCHA or keyholder flows for sensitive steps; monitor and alert on unusual flow rates.

**Cross-references.** Web Top 10:2025 A10 (exceptional conditions), A09 (detection).

### API7: Server-Side Request Forgery

**What goes wrong.** The API fetches a URL the attacker controls — and reaches internal systems, metadata services, or private networks.

**Typical failure.** A "fetch this URL" endpoint where the attacker supplies `http://169.254.169.254/latest/...` or an internal host.

**Test.** Submit internal, metadata and localhost URLs to every URL-bearing parameter; confirm the API rejects or does not follow them.

**Mitigation.** Allowlisted outbound hosts; resolve-then-check (block internal IP ranges and private ranges); isolate egress behind a proxy; do not honor arbitrary URLs in production flows; fail-closed if a URL cannot be validated.

**Cross-references.** Web Top 10:2025 A01 (SSRF folded in). ASVS 5.0.0 §V1/V2.

### API8: Security Misconfiguration

**What goes wrong.** Insecure defaults, loose CORS, verbose errors, missing hardening — security misconfiguration is present at every level of the stack.

**Typical failure.** CORS open to any origin; default error pages leaking stack traces; unnecessary HTTP methods enabled; missing security headers.

**Test.** Check headers, CORS behavior, enabled methods, verbose errors, and default configuration against a hardened baseline.

**Mitigation.** Hardened defaults (headers, methods, TLS, CORS allowlist); deny-by-default; never ship demo-mode configuration; configuration diff in CI (see §11 of the web Top 10 guide).

**Cross-references.** Web Top 10:2025 A02. ASVS 5.0.0 §V13.

### API9: Improper Inventory Management

**What goes wrong.** Forgotten old versions and undocumented endpoints stay reachable — the exposed surface is larger than what the docs describe.

**Typical failure.** `/v1/` still serving despite `/v2/` being documented; forgotten webhooks, debug endpoints, or internal-only routes exposed to the internet.

**Test.** Compare the documented inventory (OpenAPI/Swagger, internal docs) against what is actually exposed; test discovered endpoints.

**Mitigation.** Inventory every API route — public and internal; retire or disable unused versions; make the documented and actual inventories identical in CI; alert on unexpected routes.

**Cross-references.** Web Top 10:2025 A02/A06. ASVS 5.0.0 §V13.

### API10: Unsafe Consumption of APIs

**What goes wrong.** The application trusts data from third-party APIs without validating it — a malicious or malformed upstream response can poison the client.

**Typical failure.** Parsing an upstream JSON response without schema validation; assuming types, ranges and enum values from a foreign service.

**Test.** Feed the client hostile or malformed responses from a mocked upstream (wrong types, oversized payloads, injection strings, unexpected enum values) and confirm the client rejects or safely degrades.

**Mitigation.** Validate every upstream response against a schema; bound response size; reject unknown enum values; isolate third-party calls; treat every upstream response as untrusted.

**Cross-references.** Web Top 10:2025 A08 (integrity), A09 (logging). ASVS 5.0.0 §V1/§V2/§V15.

## 4. What changed from 2019

| 2019 category | 2023 category | Status |
| --- | --- | --- |
| API1 Broken Object Level Authorization | API1 Broken Object Level Authorization | Unchanged |
| API2 Broken User Authentication | API2 Broken Authentication | Renamed |
| API3 Excessive Data Exposure | API3 Broken Object Property Level Authorization | Merged with API6 Mass Assignment |
| API6 Mass Assignment | API3 Broken Object Property Level Authorization | Merged |
| API4 Lack of Resources & Rate Limiting | API4 Unrestricted Resource Consumption | Renamed |
| API5 Broken Function Level Authorization | API5 Broken Function Level Authorization | Unchanged |
| (no 2019 equivalent) | API6 Unrestricted Access to Sensitive Business Flows | New |
| (no 2019 equivalent) | API7 Server-Side Request Forgery | New |
| API7 Security Misconfiguration | API8 Security Misconfiguration | Unchanged |
| API8 Injection | (folded into API8 guidance) | Removed |
| API9 Improper Assets Management | API9 Improper Inventory Management | Renamed |
| API10 Insufficient Logging & Monitoring | (no direct successor — covered by §8's web/monitoring controls) | Removed |
| (no 2019 equivalent) | API10 Unsafe Consumption of APIs | New |

## 5. Testing approach

API security is mostly an authz and integrity exercise. A practical test loop:

1. **Inventory the routes.** Document every endpoint — including internal routes — and the identity boundary of each.
2. **Two-account authz test.** Use two identities with different roles; assert that no identity can read or write another account's objects (API1).
3. **Property-level test.** Send unexpected fields in and inspect unexpected fields in responses (API3).
4. **Function-level test.** Exercise privileged endpoints with ordinary credentials (API5).
5. **Resource test.** Burst and oversize — observe timeouts and limits (API4).
6. **SSRF test.** Feed every URL-bearing parameter internal/localhost/metadata addresses (API7).
7. **Inventory test.** Compare the actual routes against the documented inventory; fail on the delta (API9).
8. **Upstream validation test.** Mock a hostile upstream; confirm the client rejects or safely degrades (API10).

These map to CI gates in §11 of the [web Top 10:2025 guide](owasp-top-10-2025-guide.md) (authz smoke test, configuration diff, SBOM diff, fault injection, detection smoke test).

## 6. Mapping to the web Top 10:2025 and ASVS 5.0.0

| 2023 API risk | Web 2025 category | ASVS 5.0.0 |
| --- | --- | --- |
| API1 Object Level | A01 Broken Access Control | V8 (and V10) |
| API2 Authentication | A07 Authentication Failures | V6, V7, V10 |
| API3 Property Level | A01 Broken Access Control | V8 |
| API4 Resource Consumption | A10 Mishandling of Exceptional Conditions | V1, V2 |
| API5 Function Level | A01 Broken Access Control | V8 |
| API6 Business Flows | A10 Mishandling of Exceptional Conditions | V2, V1 |
| API7 SSRF | A01 Broken Access Control (SSRF folded into A01) | V1, V2 |
| API8 Misconfiguration | A02 Security Misconfiguration | V13, V3, V12 |
| API9 Inventory Management | A02 Security Misconfiguration | V13 |
| API10 Unsafe Consumption | A08 Software or Data Integrity Failures | V1, V2, V15 |

## 7. References

- OWASP API Security Project — `api-security.owasp.org` (current edition: 2023)
- Official table of contents — `api-security.owasp.org/editions/2023/en/0x00-toc/`
- OWASP Top 10:2025 — `owasp.org/www-project-top-ten`
- ASVS 5.0.0 — `owasp.org/www-project-application-security-verification-standard`
- In-library companion: the [OWASP Top 10:2025 comprehensive guide](owasp-top-10-2025-guide.md) (web-scope baseline; §11 CI gate example)
