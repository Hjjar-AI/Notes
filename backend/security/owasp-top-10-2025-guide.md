---
title: OWASP Top 10:2025 - Comprehensive Guide
created: 2026-12-25
---

# OWASP Top 10:2025 — Comprehensive Guide

The OWASP Top 10 is an awareness document — a broad, data-driven consensus on where attacks actually land — maintained by the Open Worldwide Application Security Project since 2003. The 2025 edition is the first major revision since 2021, built on analysis of more than 175,000 CVE records, 589 examined CWEs, and surveys across thousands of organizations. It was announced in November 2025 at the OWASP Global AppSec Conference in Washington, D.C., and finalized in January 2026.

What makes 2025 different is not just a reshuffling of familiar names: **two entirely new categories entered the list** (A03 Software Supply Chain Failures, A10 Mishandling of Exceptional Conditions), and the underlying message shifted — risk increasingly originates not inside a single line of code, but across the software supply chain and in how systems behave when the unexpected happens.

This guide is project-neutral. Use it to prioritize controls and tests; keep each project's exact findings, decisions and evidence in that project's repository.

## Contents

- [1. About OWASP and how to use this list](#1-about-owasp-and-how-to-use-this-list)
- [2. What are application security risks?](#2-what-are-application-security-risks)
- [3. Establishing a modern application security program](#3-establishing-a-modern-application-security-program)
- [4. The categories](#4-the-categories)
  - [A01:2025 Broken Access Control](#a012025--broken-access-control-remains-1)
  - [A02:2025 Security Misconfiguration](#a022025--security-misconfiguration-up-from-5)
  - [A03:2025 Software Supply Chain Failures](#a032025--software-supply-chain-failures-new--3)
  - [A04:2025 Cryptographic Failures](#a042025--cryptographic-failures-down-from-2)
  - [A05:2025 Injection](#a052025--injection-down-from-3)
  - [A06:2025 Insecure Design](#a062025--insecure-design-down-from-4)
  - [A07:2025 Authentication Failures](#a072025--authentication-failures-stable-at-7)
  - [A08:2025 Software or Data Integrity Failures](#a082025--software-or-data-integrity-failures-stable-at-8)
  - [A09:2025 Security Logging and Alerting Failures](#a092025--security-logging-and-alerting-failures-stable-at-9-renamed)
  - [A10:2025 Mishandling of Exceptional Conditions](#a102025--mishandling-of-exceptional-conditions-new--10)
- [5. What the 2025 changes signal](#5-what-the-2025-changes-signal)
- [6. Adoption plan (30-60-90)](#6-adoption-plan-30-60-90)
- [7. Category-to-control mapping table](#7-category-to-control-mapping-table)
- [8. Relationship to other OWASP documents](#8-relationship-to-other-owasp-documents)
- [9. ASVS 5.0.0 as acceptance criteria](#9-asvs-500-as-acceptance-criteria)
- [10. LLM and agentic applications](#10-llm-and-agentic-applications)
- [11. Putting it into CI: a minimal gate example](#11-putting-it-into-ci-a-minimal-gate-example)
- [12. References](#12-references)

---

## 1. About OWASP and how to use this list

OWASP is a nonprofit foundation producing freely available tools, standards and community knowledge in application security. The Top 10 is its most recognized artifact, but it is deliberately **not a standard**: it is a ranked awareness list, not a complete testing methodology or a requirement set. Organizations that need testable requirements are directed to **OWASP ASVS** (Application Security Verification Standard).

The process blends empirical vulnerability data with community intelligence:

1. OWASP ranks categories by contributed test data (incidence rates across tested applications).
2. It then reserves places for risks the community identifies as critical — even when those risks are underrepresented in scanner data because testing for them is hard.

This hybrid methodology is why supply-chain failures can debut at #3 despite low CVE-signature coverage, and why exceptional-condition handling enters at #10 despite being largely invisible to standard SAST and DAST tools.

**How to use the list well:**

- Treat each category as a *root cause* to design against, not a scanner rule to silence.
- Map every category to a concrete control in your SDLC (see §3 and §7).
- Use ASVS when you need verifiable requirements; use the Top 10 to decide which requirements matter most in your context.
- Revisit annually — the list is a living map, not a certificate.

## 2. What are application security risks?

An application security risk is the probability and impact of a threat actor exploiting a weakness in how software is built, configured, deployed or operated. The Top 10 frames risk around **root causes rather than individual symptoms**, so teams fix systems instead of chasing isolated bugs.

Three characteristics distinguish the 2025 risk landscape:

1. **Attacks reach production faster than scanners detect them.** A03 shows the highest incidence rate on the list (5.19%) yet very low CVE-signature coverage — exploitation is happening in environments no scanner was watching.
2. **Configuration is now a primary attack surface.** A02 rose from #5 to #2 because misconfigurations appeared more frequently in contributed data than any risk except broken access control — cloud services, infrastructure-as-code, feature flags and environment settings now determine much of an application's posture.
3. **Failure modes matter as much as features.** A10 captures vulnerabilities that emerge only under abnormal conditions — timeouts, resource exhaustion, malformed input — and are missed by tests that exercise only happy paths.

Incidence rates reported for 2025 (share of tested applications with at least one mapped CWE):

| Category | Incidence | Direction vs 2021 |
| --- | --- | --- |
| A03 Software Supply Chain Failures | 5.19% avg incidence | New (highest avg incidence rate; fewest CVEs mapped) |
| A04 Cryptographic Failures | 3.80% | Down from #2 |
| A01 Broken Access Control | 3.73% | Still #1 |
| A02 Security Misconfiguration | 3.00% | Up from #5 |

(Remaining categories were not re-stated with incidence figures in this edition's summary material; ranks below are as listed by OWASP.)

## 3. Establishing a modern application security program

The Top 10 pays off only when mapped to concrete engineering practices, not treated as an annual reading exercise. A modern program should:

1. **Map each category to a testable control in the SDLC**: a threat-modeling prompt, a CI/CD gate, a code-review checklist item, or a runtime assertion. §7 is the starting matrix.
2. **Prioritize A01 and A02 first.** Broken access control and misconfiguration recur across the majority of applications; closing them yields disproportionate risk reduction.
3. **Treat the supply chain as an ongoing inventory problem, not a version-check problem.** Know not just which dependencies you use, but *how they arrive* — through which build systems, package registries and update channels (A03).
4. **Test error paths deliberately.** Timeouts, malformed inputs, permission-denied branches and downstream failures must be exercised in CI, not discovered in production (A10).
5. **Instrument, then alert.** Logging without alerting is theater (A09) — every security-relevant log class needs a rule and a responder.
6. **Shift left past code into requirements and design** (A06): abuse cases, threat models and business-risk profiling belong in the definition of done.
7. **Use ASVS for requirements, the Top 10 for prioritization.** Coverage is measured against ASVS chapters; urgency comes from this list.

Sizing note for small teams: you cannot do everything at once. The 30-60-90 plan in §6 sequences the work so the highest-incidence, lowest-effort controls land first.

## 4. The categories

### A01:2025 — Broken Access Control (Remains #1)

Broken access control holds the top spot for the fourth consecutive edition. Approximately **3.73%** of tested applications exhibited at least one of the **40 CWEs** mapped to this category.

**What changed in 2025:**

- Server-Side Request Forgery (SSRF) no longer exists as a standalone category; it has been **absorbed into A01**.
- A01 now explicitly names the two API authorization failure patterns that dominate modern exploitation:
  - **BOLA** (Broken Object Level Authorization): attackers manipulate object references in API calls to access another user's data (`GET /api/orders/12345` after changing the ID).
  - **BFLA** (Broken Function Level Authorization): lower-privileged users invoke admin-level functions by calling endpoints directly (a regular user hitting `DELETE /api/users/1`).

These are not edge cases. In API-heavy architectures — especially open banking and healthcare — they are among the most exploited patterns, and exactly the surface traditional DAST tools were not built to test.

**Typical failure patterns:**

- Missing object-level checks: per-ID authorization verified in the UI but not in the API handler.
- Privilege escalation via parameter tampering (`role=user` → `role=admin`), mass assignment.
- Metadata manipulation: JWT `alg`/`role` claims trusted without verification; cookies trusted as authorization.
- CORS misconfiguration granting attacker origins; path traversal / forced browsing to unlisted routes.
- Directory listing, force-browsing to archived or backup pages, SSRF reaching internal services.

**How to test:**

- For every object-capable endpoint, authenticate as user A, request user B's object — expect 404/403. Automate this with an authenticated API scan and a two-account fixture.
- Enumerate functions per role (including method override: GET→POST→DELETE) and assert deny-by-default.
- SSRF: make the server fetch attacker-controlled URLs; verify allowlists block `169.254.169.254`, `localhost`, RFC1918 targets.
- Regression-test the authorization layer as code (unit tests on policy functions), not only via HTTP scans.

**Prevention checklist:**

- [ ] Deny-by-default access control at object *and* function level; fail closed.
- [ ] Authorization enforced server-side on every request — never inherited from UI visibility.
- [ ] Deny by default for record access; use unguessable IDs *and* real permission checks (IDs are not a control).
- [ ] Disable directory listing; log and alert on authorization failures as security events, not application errors.
- [ ] CORS: explicit allowlist of origins; no `*` with credentials.
- [ ] SSRF: URL allowlists for server-side fetches; egress rules; block link-local metadata endpoints.

**In this library:** the CSRF/host-header controls in [Web security — Django hosts, CSRF and SPA cookies](web-security-django-hosts-csrf-and-spa-cookies.md) and the permission patterns in [Sessions, permissions and private storage](sessions-permissions-and-private-storage.md) implement parts of this category for Django apps.

---

### A02:2025 — Security Misconfiguration (Up from #5)

Security misconfiguration jumped three places to #2: roughly **3.00%** of tested applications carried at least one of the **16 CWEs** in this category. OWASP attributes the rise to software engineering's shift toward configuration-driven behavior — cloud services, infrastructure-as-code, feature flags and environment-specific settings now determine much of an application's security posture.

**Scope:** default credentials and accounts, verbose error messages/stack traces, unnecessary features enabled (directories, services, cloud buckets), missing security headers, open cloud-storage permissions, permissive CORS, unhardened containers and orchestrators, missing OS/service hardening, unnecessary admin endpoints, and configuration drift after deployments.

The rise signals a deeper problem: **continuous deployment without continuous configuration scanning creates active exposure windows.**

**How to test:**

- Scan every environment against a hardened baseline (CIS Benchmarks, vendor hardening guides) and diff continuously — drift, not initial state, is the risk.
- Fingerprint responses for stack traces, server versions, framework debug modes, default pages.
- Check security headers (HSTS, CSP, X-Content-Type-Options, frame policy) and TLS configuration per environment.
- Inventory cloud storage/queues/functions for public exposure; run IAM least-privilege analysis.

**Prevention checklist:**

- [ ] Configuration as code, reviewed and tested like code; no manual console-only changes.
- [ ] Hardened baseline per environment; automated drift detection with alerts.
- [ ] Default credentials and demo accounts removed at provisioning; secrets from a secrets manager (see [secrets management](../../operations/server-administration/secrets-management.md)).
- [ ] Debug mode off, verbose errors off in production; custom error pages.
- [ ] Minimal installs: unused features, services, ports and accounts removed as aggressively as you would patch a vulnerable library.
- [ ] Security headers and TLS set from a maintained template, verified in CI.

**In this library:** [Server hardening checklist](../../operations/server-administration/server-hardening-checklist.md), [new Linux server checklist](../../operations/server-administration/new-linux-server-checklist.md), [Nginx hardening](../../operations/deployment/django-spa-workstation/nginx-hardening.md), and [Django hosts/CSRF/SPA cookies](web-security-django-hosts-csrf-and-spa-cookies.md).

---

### A03:2025 — Software Supply Chain Failures (NEW — #3)

A03 is the most consequential addition to the 2025 list. It expands the 2021 category "Vulnerable and Outdated Components" into the entire software ecosystem: **third-party dependencies, build systems, CI/CD pipelines, package registries, update mechanisms, and even developer workstations.**

The data is striking: A03 has the **highest average incidence rate on the list (5.19%)**, but only ~11 CVEs map to its CWEs — attacks are happening in production while scanners lack the signatures to flag them. OWASP lead author Tanya Janca summarized the shift: *"It is no longer a problem of including a library that has a questionable dependency."* There are now active attacks against the IDE, the build process, and the delivery pipeline itself.

The category was voted overwhelmingly as a top community concern in the OWASP survey, even though contributed data underrepresents it because testing supply chains at scale remains difficult.

**Attack patterns in scope:**

- Compromised or typosquatted packages in public registries (npm, PyPI, Maven, Go proxy, container registries).
- Malicious maintainers, dependency confusion (internal name claimed publicly), and star/jacker campaigns.
- Build-system compromise: poisoned CI runners, workflow injection via untrusted PR content, self-hosted runner abuse.
- Update-channel attacks: unsigned auto-updaters, mirror tampering.
- Developer-workstation compromise feeding into artifacts (stolen signing keys, malicious IDE plugins).

**How to test:**

- Produce an **SBOM** (SPDX or CycloneDX) for every release and diff it against the previous release; review every new transitive dependency.
- Run SCA (software composition analysis) in CI *with reachability/context*, knowing signature coverage is incomplete for this class.
- Audit CI/CD: who can modify workflows, what secrets workflows can read, whether workflow files from forks execute with privileges.
- Verify artifact provenance: does the binary match a reproducible build or a signed attestation?

**Prevention checklist:**

- [ ] SBOM for every application and release; know not just versions but **how each dependency arrived** (registry, build system, update channel).
- [ ] Lockfiles + pinned versions + integrity hashes; private/mirrored registry for internal packages.
- [ ] Least privilege for CI/CD: short-lived credentials, no long-lived PATs in secrets, protected environments with required reviewers.
- [ ] Signed commits/artifacts where feasible; verify signatures on install (see A08).
- [ ] Treat build systems and developer environments as attack surface: monitor them, not just runtime.
- [ ] Separate build from deploy; deploying requires a human gate for sensitive environments.

**In this library:** CI patterns live in [GitHub Actions guides](../../git/github-actions/README.md); secret handling in [secrets management](../../operations/server-administration/secrets-management.md).

---

### A04:2025 — Cryptographic Failures (Down from #2)

Cryptographic failures fell two places to #4, but the underlying risk remains severe: **3.80%** of applications exhibited at least one of the **32 CWEs** in this category, and the category typically leads to sensitive data exposure or system compromise.

**Scope:** weak or broken algorithms (MD5/SHA-1 for security purposes, RC4, DES), homemade crypto, improper key management (hardcoded keys, no rotation, keys in source), missing encryption of data in transit or at rest, weak/random misuse (`java.util.Random` for tokens), padding-oracle-prone constructions, missing or broken certificate validation, and sensitive data retained longer than needed.

The drop in ranking is relative — cryptographic failures appear less frequently in contributed data than misconfiguration and supply-chain issues, not that they got safer.

**How to test:**

- Inventory where sensitive data lives (transit, at rest, logs, backups, URLs, client storage) and confirm encryption and expiry for each.
- Scan for weak algorithm usage and hardcoded keys in code and ICAO-style config (SAST + grep of common patterns).
- TLS: verify protocol/cipher baseline with testssl.sh or equivalent; check certificate validation is not disabled anywhere (`trust manager` overrides, `verify=False`).
- Verify token/nonce generation uses a CSPRNG.

**Prevention checklist:**

- [ ] Classify data by sensitivity; classify once, enforce everywhere (including exports and logs).
- [ ] TLS 1.2+ with modern ciphers; HSTS; no certificate-validation bypasses, ever.
- [ ] At-rest encryption for sensitive stores (disk/db/file-level as appropriate); plan key storage and rotation before launch.
- [ ] Never roll your own cryptography — vetted libraries only (libsodium/NaCl-style APIs are hard to misuse).
- [ ] Deprecated algorithms retired by policy, not by incident.
- [ ] Random: CSPRNG for session tokens, password resets, CSRF nonces.

**In this library:** [Self-signed certificates](self-signed-certificates.md) for local TLS, [secrets management](../../operations/server-administration/secrets-management.md), and [encrypted backups design](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md).

---

### A05:2025 — Injection (Down from #3)

Injection fell two places to #5 but remains the most extensively tested category, with the **largest number of associated CVEs among its 38 CWEs**. The relative decline reflects improved framework-level defenses (parameterized queries, auto-escaping templating) and broader adoption of input validation — but injection is far from solved.

**Scope:** SQL/NoSQL/ORM injection, OS command injection, LDAP/XPath injection, expression-language injection, template injection (SSTI), email/SMTP header injection, and cross-site scripting (XSS) in its stored/reflected/DOM forms. Impact ranges from high-frequency/lower-impact XSS to lower-frequency/high-impact SQL injection (full data exfiltration, auth bypass).

Any place where **untrusted data reaches an interpreter** — SQL, OS shell, LDAP, expression language, template engine — remains in scope. Second-order injection (payload stored now, executed later by another code path) is a recurring blind spot.

**How to test:**

- SAST for string-built queries/commands; taint tracking where available.
- Authenticated DAST with injection payloads per context (SQL metacharacters, `{{7*7}}` template probes, command separators).
- Fuzz input boundaries: filenames, headers, JSON fields, upload contents.
- Verify output encoding per context (HTML body, attribute, JS, URL) with XSS probe strings.

**Prevention checklist:**

- [ ] Parameterized APIs everywhere (prepared statements/ORM query builders) — never string concatenation for queries or commands.
- [ ] Context-aware output encoding at the render layer; prefer frameworks that auto-escape; CSP as defense-in-depth.
- [ ] Input validation on a positive (allowlist) basis at trust boundaries — validate format, length, range, type.
- [ ] Allowlist OS commands or avoid the shell entirely (exec arrays).
- [ ] Treat injection defense as a property of the data-access layer, not an afterthought per controller.
- [ ] Sanitize file uploads: type/extension/content checks, random server-side names, storage outside the web root.

---

### A06:2025 — Insecure Design (Down from #4)

Insecure design dropped two places to #6, overtaken by misconfiguration and supply chain failures. The category was introduced in 2021, and OWASP notes visible industry improvement in threat modeling and secure design attention since then.

Crucially, **insecure design is not the same as insecure implementation**: *"A secure design can still have implementation vulnerabilities, but an insecure design cannot be fixed by a perfect implementation because the necessary security controls were never created."* The root cause is a lack of business risk profiling during design — failure to determine what level of security the application actually requires.

**Scope:** missing or ineffective control design — no rate limiting on credential or business endpoints by design, resource-consumption not bounded, trust relationships assumed rather than verified, single-factor flows where the business risk demands more, business-logic abuse (negative quantities, coupon reuse, workflow skipping), and no segregation between tenants/tiers.

**What the category calls for:**

- Threat modeling of authentication, access control, business logic and key data flows — including failure states, not just the happy path.
- **Abuse cases written alongside use cases** ("attacker wants to redeem the same voucher twice" is a requirement, not an incident report).
- Plausibility checks at every layer (business rules re-verified server-side).
- Segregation of tiers and tenants by design; secure design patterns and reference architectures.

**How to test:**

- Threat-model review as a gate for features touching authn/authz, payments, PII or cross-tenant data.
- Business-logic test cases: replay, reorder, batch, race (double-spend style), negative/zero quantities, out-of-order workflow transitions.
- Ask at design review: "what does an attacker *want* here, and which control stops them?" — if no answer exists on paper, the design is insecure regardless of code quality.

**Prevention checklist:**

- [ ] Security requirements and abuse cases in the definition of done for risky features.
- [ ] Threat model per significant feature; record decisions and residual risk with the project.
- [ ] Server-side enforcement of business rules (never trust client-computed prices, totals, roles).
- [ ] Rate limits, quotas and concurrency controls designed in — not bolted on after the first incident.
- [ ] Reference patterns for tenancy, auth and file handling reused across the codebase instead of reinvented per screen.

**In this library:** [scoping small-team apps](../../software-design/scoping-small-team-apps.md) and the [pre-project checklist](../../vibe-coding/pre-project-checklist.md) are where design-stage risk questions belong.

---

### A07:2025 — Authentication Failures (Stable at #7)

Authentication failures remain at #7; the name changed from "Identification and Authentication Failures" to better match the weakness types it contains.

**Scope:** credential stuffing and brute force, weak or missing MFA, weak password policies (composition rules that *reduce* entropy), insecure credential recovery ("knowledge-based" reset questions), default/known passwords, missing or broken session lifecycle (long-lived sessions, no invalidation on password change, predictable session IDs), and allowing weak legacy authentication.

**How to test:**

- Attempt credential stuffing/brute force against login, reset and MFA endpoints; verify lockout/throttling behaves as designed (and cannot be trivially bypassed or turned into a DoS of victims).
- Session handling: fixate, expire, logout-invalidate, cookie flags (`HttpOnly`, `Secure`, `SameSite`).
- Recovery flows: can an attacker enumerate users, reset without the second factor, or reuse reset tokens?

**Prevention checklist:**

- [ ] MFA where feasible; phishing-resistant factors (WebAuthn/passkeys) for high-risk accounts.
- [ ] Rate limiting and adaptive lockout with care — avoid denial-of-service side effects on victims; prefer exponential delays and risk signals over hard lockouts.
- [ ] Password checks against breach corpora (k-anonymity lookup e.g. Have I Been Pwned style) rather than arbitrary composition rules; minimum length 8+ (NIST-aligned guidance: length over complexity).
- [ ] Centralized authentication logic — endpoints must not reimplement it.
- [ ] Session tokens as high-value secrets: server-side invalidation on privilege change, reasonable idle/absolute timeouts, secure cookie flags.
- [ ] User enumeration resistance in reset/registration responses (uniform messages and timing).

**In this library:** [Sessions, permissions and private storage](sessions-permissions-and-private-storage.md).

---

### A08:2025 — Software or Data Integrity Failures (Stable at #8)

This category focuses on trust boundaries and the integrity of code and data *below* the supply-chain-ecosystem level. It covers insecure deserialization, unsigned or unverified updates, CI/CD pipeline integrity gaps, and assumptions that data from an upstream system can be trusted without verification.

**A08 vs A03:** A03 is about the *ecosystem through which software arrives*; A08 is about *whether the software and data you receive are what they claim to be*. A malicious-but-signed-looking package is A03's problem; a serialized object that executes attacker code on parse is A08's.

**Scope:** insecure deserialization (Java/PHP/Python pickle-style gadget chains), unverified auto-update channels, tamperable CI artifacts, unsigned firmware/config pushes, trust in webhook payloads without signature verification, and cache/CDN poisoning of integrity-sensitive content.

**How to test:**

- Map every deserialization entry point; attempt known gadget-chain payloads in a controlled test.
- Verify update/install flows reject unsigned or modified artifacts (tamper a byte, expect refusal).
- Webhooks/callbacks: replay signed-but-old payloads? Signature checked before parsing?

**Prevention checklist:**

- [ ] Sign artifacts and verify signatures on install/update — treat integrity checks as mandatory gates, not optional hardening.
- [ ] Avoid native deserialization of untrusted data; use data-only formats (JSON) with schema validation.
- [ ] Verify webhook/provider signatures (HMAC) and replay protection (timestamp + nonce).
- [ ] Pin what your build pulls (commits/hashes) and attest what it produces (provenance attestation).
- [ ] Apply the same trust-boundary scrutiny to internal data pipelines as to user input.

---

### A09:2025 — Security Logging and Alerting Failures (Stable at #9, Renamed)

Renamed from "Security Logging and Monitoring Failures" to **"Security Logging and Alerting Failures."** The change is deliberate: it stresses that **logging without alerting is incomplete**. A system that records an attack but never surfaces it to a responder has not detected the attack in any operationally meaningful sense.

**Scope:** audit events not logged (logins, failed auth, permission changes, high-value transactions), logs without sufficient context or stored only locally (trivially wiped by the attacker), no log correlation/centralization, no alerting on suspicious patterns, no monitored uptime/integrity baselines, and blind spots where monitoring exists but nobody watches it (SOC fatigue by another name).

**What to log (minimum):** who (user/actor/session), what (action + outcome), which object, when, from where (source), and the request correlation ID. Never log secrets, passwords, full card numbers, or tokens — logging is not a license to leak.

**How to test (detection engineering):**

- Simulate an incident (failed-auth burst, privilege escalation attempt, mass object reads) and ask: *would anyone know before a customer reported it?*
- Verify alert rules fire end-to-end into a channel with a human owner and a response procedure.
- Confirm logs are centralized/tamper-evident and retained per policy.

**Prevention checklist:**

- [ ] Log security-relevant events with sufficient context; define the event catalog per application.
- [ ] Centralize logs off the app hosts; restrict and monitor access.
- [ ] Alerting rules tied to response procedures — every alert has a runbook and an owner.
- [ ] Test detection deliberately (purple-team style) after major changes.
- [ ] Uptime and integrity baselines monitored (unexpected process/file/egress changes).
- [ ] Time sync (NTP) and correlation IDs across services so multi-step attacks reconstruct.

**In this library:** [Logging and monitoring basics](../../operations/server-administration/logging-and-monitoring-basics.md).

---

### A10:2025 — Mishandling of Exceptional Conditions (NEW — #10)

A10 is the second new category: a class of vulnerability long underappreciated — **what happens when the application encounters something it did not expect.** It consolidates **24 CWEs**, including:

- **CWE-209**: generation of error messages containing sensitive information (stack traces, SQL, internal paths in responses).
- **CWE-476**: NULL pointer dereference (crash → denial of service, sometimes memory-disclosure paths).
- **CWE-636**: not failing securely — **failing open** (an error in an access-control check results in access being *granted* rather than denied).

**Scope:** inconsistent or nonexistent exception handling, logical errors under abnormal conditions, resource exhaustion (unbounded queues/memory), timeout mishandling (upstream slow → bypass or crash), error responses leaking internals, and the classic fail-open patterns: catch-block that swallows an authorization failure, fallback to "allow" when the policy service is unreachable, debug handler left reachable after an exception.

These vulnerabilities are often invisible to standard SAST and DAST scans because they surface only under conditions outside normal test runs. As OWASP puts it: *"Any time an application is unsure of its next instruction, an exceptional condition has been mishandled."* Consequences include system crashes, unexpected behavior and long-lasting vulnerabilities — impacting confidentiality, availability and integrity.

**How to test:**

- **Fault injection in CI:** kill the dependency (DB, auth service, payment gateway), delay it past timeout, return malformed data, exhaust a queue — assert the system *denies* and degrades predictably.
- Raise/throw at every layer boundary; assert responses are generic (no stack traces, no SQL, no internal hostnames).
- Verify timeouts exist on every outbound call and that timeout paths preserve authorization decisions.
- Fuzz with malformed input (truncated JSON, wrong types, huge sizes, unicode edge cases) and watch for 500s with debug bodies.
- Memory-safety review for native/NDK code around the null-deref class (CWE-476).

**Prevention checklist:**

- [ ] **Fail closed.** Default-deny in every error path of authn/authz code; policy service unreachable → deny, not allow.
- [ ] Centralized error handling with one consistent pattern app-wide; top-level handler returns generic errors with a correlation ID.
- [ ] Never expose stack traces, internal state or debug pages in production error responses.
- [ ] Timeouts and bounded retries on all outbound calls; circuit breakers so dependencies fail predictably.
- [ ] Resource bounds: request size limits, queue caps, pagination everywhere, memory ceilings per job.
- [ ] Test error paths on purpose — timeouts, malformed input, downstream failures, permission-denied branches — as CI tests, not production discoveries.
- [ ] Treat exception handling as a security control with its own review, not a code-quality nicety.

## 5. What the 2025 changes signal

The 2025 list is not simply a new ranking. It reflects a structural shift in where application risk lives:

1. **From code to ecosystem.** A03's debut at #3 says the build pipeline, the package registry and the update channel are now first-class attack surfaces.
2. **From features to failure modes.** A10 says how a system behaves when it does not know what to do is a security property.
3. **From implementation to configuration.** A02's rise to #2 says the settings layer — cloud, IaC, environment variables — now determines much of the security posture.
4. **From monitoring to action.** A09's rename says detection without response is incomplete.
5. **From per-endpoint to per-object authorization.** A01's absorption of SSRF and explicit BOLA/BFLA naming says API authorization is the default battleground.

An organization still training developers on a pre-2025 threat map is likely missing two categories now explicitly listed, and may still be prioritizing injection above risks that have overtaken it in the data. Using the Top 10 well means treating it as a living map of where attacks actually are — and moving defenses accordingly.

## 6. Adoption plan (30-60-90)

A pragmatic sequence for a small team (adjust for context; record decisions with the adopting project):

**Days 1–30 — Stop the bleeding (A01, A02):**

- Two-account authorization test harness for your top APIs (BOLA/BFLA checks).
- Production configuration baseline + drift alerting; remove default/debug artifacts.
- Security headers and TLS baseline verified in CI.
- Alert routing for existing auth/authorization log events (A09 quick win).

**Days 31–60 — See the pipeline (A03, A08):**

- SBOM generation on every release; dependency pinning and registry hygiene audit.
- CI/CD least-privilege review: workflow permissions, secret scope, environment protection rules.
- Artifact signature/verification for the update or install path.
- Fault-injection smoke tests for the top three dependencies (A10 first slice).

**Days 61–90 — Design and depth (A04–A07, A10):**

- Threat model + abuse cases for the next risky feature (A06 gate).
- Session/auth hardening pass against the A07 checklist.
- Crypto inventory: algorithm and key audit, TLS baseline retest (A04).
- Centralized error handling review: fail-closed audit of auth code paths; generic production errors (A10).
- Injection regression suite (A05) wired into CI.

**Then:** annual re-baselining against the next Top 10 edition, quarterly detection tests (A09), and continuous SBOM/drift watching (A03/A02).

## 7. Category-to-control mapping table

| Category | Primary SDLC gate | Evidence to keep with the project |
| --- | --- | --- |
| A01 Broken Access Control | Authz unit tests + two-account API scan | Test run output; denied-case list per endpoint class |
| A02 Security Misconfiguration | Baseline-as-code + drift scan in CI | Baseline version, drift alerts, header/TLS scan report |
| A03 Supply Chain Failures | SBOM + SCA + workflow-permission review | SBOM files, SCA results, CI permission audit |
| A04 Cryptographic Failures | Crypto/key review + TLS scan | Algorithm inventory, key rotation record, TLS report |
| A05 Injection | Parameterized data layer + DAST injection suite | Scan report, encoding-rule review notes |
| A06 Insecure Design | Threat model/abuse-case review per risky feature | Threat model doc, accepted residual risks |
| A07 Authentication Failures | Auth flow test plan (brute force, reset, session) | Test results, MFA coverage statement |
| A08 Integrity Failures | Signature verification tests + deserialization review | Tamper-test results, signing key procedure |
| A09 Logging and Alerting | Detection test (simulated incident → alert) | Alert fired with timestamp, runbook link |
| A10 Exceptional Conditions | Fault-injection suite in CI | Failing-path test results, fail-closed audit |

## 8. Relationship to other OWASP documents

The Top 10 names the risks; the other OWASP documents define how to verify them. A confusing part of the landscape is that the editions are out of sync — this table pins each to its current version:

| Document | Edition / version | Use when you need… |
| --- | --- | --- |
| **OWASP Top 10** | **2025** (final) | Awareness: where attacks land as a top-level signal |
| **ASVS** | **5.0.0** (May 2025; 5.0.1 is the next target) | Testable requirements at L1/L2/L3 — the acceptance-criteria baseline (see §9 and the [ASVS 5.0.0 guide](asvs-5.0.0-guide.md)) |
| **OWASP API Security Top 10** | **2023** (current; no newer edition) | API-specific risks beyond BOLA/BFLA depth; A01 now absorbs key SSRF patterns — see the [API Security Top 10 2023 guide](api-security-top-10-2023-guide.md) |
| **OWASP LLM Top 10** | **2026** (v1.0, August 2026) | LLM features: prompt injection, sensitive disclosure, excessive agency, vector weaknesses, output handling — see §10 and the [LLM Top 10 2026 guide](llm-top-10-2026-guide.md) |
| **OWASP Agentic Applications Top 10** | **2026** (Dec 2025) | Agents that plan, act, call tools and delegate — ASI01–ASI10 — see §10 and the [Agentic Applications Top 10 2026 guide](agentic-applications-top-10-2026-guide.md) |
| **Cheat Sheet Series** (~121 sheets) | current | Concise, sheet-level guidance per topic; **index maps to ASVS 5.0.x and the 2021 Top 10** — treat the Top 10 cross-map as advisory when the web edition changed |
| **SAMM** (Software Assurance Maturity Model) | current | A maturity model to improve the program over quarters/years |
| **CWE Top 20 / CWE catalog** | current | The precise weakness IDs behind each category for tracker tickets |
| **Mobile Top 10 (MASTG)** | current | Android/iOS-specific controls; pair with the [Android guides](../../android/README.md) in this library — and the [native app resilience review](../../android/devices-and-ui/native-app-resilience-review.md) for Android-specific backup/schema/revocation failure modes |
| **Dependency-Check / SBOM tooling** (SPDX, CycloneDX) | current | Operationalizing A03 (full SBOM + SCA + drift diff) |

Two gaps worth knowing:
- OWASP's Top 10 repository confirms the 2025 edition as final (`2025/` folder; no 2026 edition); blog posts claiming a "2026 RC1" for the web Top 10 are **not** corroborated by official sources and should not be cited.
- The Cheat Sheet Series index still cross-references the **2021 Top 10**; when you cite a 2025 category, verify the mapping against the ASVS chapters or the category page rather than the sheet index.

## 9. ASVS 5.0.0 as acceptance criteria

> **Full reference**: [ASVS 5.0.0 guide](asvs-5.0.0-guide.md) — the same material as this section, with the 17 chapters, acceptance-criteria verification method and full Top-10→ASVS map. This section is the quick version.

The Top 10 cannot be directly tested — it says nothing about how much, or at what level. The OWASP Application Security Verification Standard turns the list into verifiable requirements. **ASVS 5.0.0** (May 2025) holds **345 requirements across 17 chapters**, each requirement tagged with a verification level; the **5.0.1 patch** is the next expected release. There are no alternate edition years — cite `v5.0.0-<chapter>.<section>.<requirement>` if you cite individual IDs (e.g. `v5.0.0-1.2.5`).

| Level | Requirements | What it means |
| --- | --- | --- |
| **Level 1** | 70 (~20%) | First-layer controls that need no other weakness to succeed — the standard floor |
| **Level 2** | 183 more (253 of 345, ~70%) | **The default target** — most applications should aim for this |
| **Level 3** | 92 more (100%, high assurance) | Defense in depth for systems whose loss would be severe |

Current chapter set (v5.0.0):

| Chapter | Covers |
| --- | --- |
| **V1** | Encoding and Sanitization — injection prevention, output encoding, safe deserialization |
| **V2** | Validation and Business Logic — input validation, business rules, anti-automation |
| **V3** | Web Frontend Security — cookies, security headers, origin separation (CSRF/CORS) |
| **V4** | API and Web Service — generic web-service security, HTTP message structure, GraphQL, WebSocket |
| **V5** | File Handling — upload/storage/download, size and type limits, safe filenames |
| **V6** | Authentication — passwords, brute force, recovery, MFA, identity providers (47 reqs) |
| **V7** | Session Management — unique, non-guessable, expiring, invalidated sessions |
| **V8** | Authorization — general + operation-level + object-level access control |
| **V9** | Self-contained Tokens — token source, integrity, content |
| **V10** | OAuth and OIDC — clients, servers, consent |
| **V11** | Cryptography — inventory, approved algorithms, hashing, random values |
| **V12** | Secure Communication — TLS, current protocol versions, trusted certificates |
| **V13** | Configuration — secure defaults, secrets management, info-leakage controls |
| **V14** | Data Protection — identification, classification, protection incl. client devices |
| **V15** | Secure Coding and Architecture — dependency/component risk, defensive coding, safe concurrency |
| **V16** | Security Logging and Error Handling — events, protection, errors (note: L1 = 0) |
| **V17** | WebRTC — TURN servers, media, signaling |

**Mapping the Top 10 to ASVS chapters** (for acceptance-criteria checklists):

| Top 10 category | Primary ASVS chapters |
| --- | --- |
| A01 Broken Access Control | V8, V10, V7 (session integrity) |
| A02 Security Misconfiguration | V13, V3, V12 |
| A03 Supply Chain Failures | V15, V13 (+ SBOM/SCA tooling — see §11) |
| A04 Cryptographic Failures | V11, V12, V14 |
| A05 Injection | V1, V2 |
| A06 Insecure Design | V2, V15 |
| A07 Authentication Failures | V6, V7, V10, V9 |
| A08 Software or Data Integrity | V13, V15, V12 |
| A09 Logging and Alerting Failures | V16 (with V13 for log-integrity) |
| A10 Exceptional Conditions | V16, V2 |

**Adoption path**: write acceptance criteria at Level 2 for each category in §7; verify that the code actually satisfies them (design and code review, not just tests); treat Level 3 as a per-project decision, not a blanket upgrade. Keep the requirement set current — an ASVS 5.0.0 requirement will not survive a major ASVS revision.

## 10. LLM and agentic applications

The web Top 10 2025 does not cover a model as an actor. Two sibling OWASP lists exist, both version-aligned:

**OWASP Top 10 for LLM Applications 2026 (v1.0, August 2026)** — from OWASP GenAI Security Project (CC BY-SA 4.0). Ranked from 7,714 real incidents across vulnerability and AI-harm databases (6,639 with enough detail to sort), weighted a quarter incident data to three quarters community vote:

| ID | Risk | One-line meaning |
| --- | --- | --- |
| LLM01 | Prompt Injection | Instructions smuggled into ordinary content (documents, tool outputs) steer the model past its safeguards |
| LLM02 | Sensitive Information Disclosure | The model leaks data it was not meant to reveal — via prompt, training data, or context |
| LLM03 | Excessive Agency | The model is granted more authority than the task needs — tools, data, autonomy |
| LLM04 | Supply Chain | Model, prompt, dataset, or tool components arrive compromised or unvetted |
| LLM05 | Data and Model Poisoning | Training, fine-tuning, or in-context data deliberately corrupted to plant behavior |
| LLM06 | Unbounded Consumption | Uncontrolled inference — denial of service, runaway cost, service degradation |
| LLM07 | Misinformation | Model output presented as fact that is false, out of date, or ungrounded |
| LLM08 | Hidden Context Exposure | Secrets or system prompts embedded in context are surfaced to the model or the user |
| LLM09 | Vector and Embedding Weaknesses | Retrieval pipelines leak or surface poisoned context — embeddings and indices are attack surfaces |
| LLM10 | Improper Output Handling | Model output is consumed without validation — XSS, SSRF, RCE downstream |

**OWASP Top 10 for Agentic Applications 2026** (December 2025) — ten risks specific to autonomous, tool-using agents (ASI01–ASI10): Agent Goal Hijack (ASI01), Tool Misuse and Exploitation (ASI02), Identity and Privilege Abuse (ASI03), Agentic Supply Chain Vulnerabilities (ASI04), Unexpected Code Execution / RCE (ASI05), Memory and Context Poisoning (ASI06), Insecure Inter-Agent Communication (ASI07), Cascading Failures (ASI08), Human-Agent Trust Exploitation (ASI09), Rogue Agents (ASI10).

**Read them together.** The LLM list describes risk at the model-as-component stage; the agentic list describes risk once the model becomes an actor — planning, acting, and delegating across agents and tools. A team shipping an LLM feature is typically in scope for LLM01–LLM10; a team shipping a tool-using agent is in scope for **both**. The agentic list entries map back to the web Top 10 in obvious ways (LLM03 Excessive Agency ≈ A01/A03 territory; ASI05 ≈ A08; LLM10 ≈ A05/A10), and it cross-references the web Top 10 and the session/identity-related chapters of ASVS.

**Do not cite an older edition by accident.** The web Top 10 2025 and the LLM Top 10 2026 use different naming (A01 vs LLM01) and different scope — never conflate the two or copy an LLM citation into a web checklist.

**In-library companions**: the [lightweight local AI runners guide](../../ai/local-models/lightweight-local-ai-runners-on-linux.md) covers the local-serving side (Llama Chat, Ollama, KoboldCpp) relevant to LLM09/LLM10 when a model runs on your own hardware; the [LLM Top 10 2026 guide](llm-top-10-2026-guide.md) and [Agentic Applications Top 10 2026 guide](agentic-applications-top-10-2026-guide.md) carry the full per-risk tables.

## 11. Putting it into CI: a minimal gate example

The controls in §7 become real when a merge cannot land without them. A minimal, readable gate for a small team:

- **Two-account authz smoke test** (A01) — two API identities; one account reading another's object must be denied. Runs on every PR that touches handlers.
- **Configuration baseline diff** (A02) — drift report and header/TLS scan against the hardened baseline on each deploy.
- **SBOM and dependency audit** (A03/A08) — generate the SBOM every release; diff against the previous one; fail on a new transitive dependency without review.
- **Fault-injection smoke tests** (A10) — kill, delay, malform or exhaust the top dependencies in a test run; the system must deny and degrade predictably.
- **Detection smoke test** (A09) — simulate an auth-failure burst in a test environment and assert the alert fires into a channel with a human owner.

Sketch (adapt action names and shell steps to the adopting project):

```yaml
name: Security gate
on: pull_request
permissions:
  contents: read
jobs:
  gate:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        # Pin to a full commit SHA in a real workflow, per the library's
        # action-pinning rule; a bare action reference here is only a placeholder.
        uses: actions/checkout
        with:
          persist-credentials: false
      - name: Install toolchain
        run: echo "replace this step with the project's toolchain setup"
      - name: Two-account authz smoke test (A01)
        run: echo "run the two-account harness; fail on any cross-account read"
      - name: SBOM and dependency audit (A03)
        run: echo "generate the SBOM; diff against last main; review new transitive dependencies"
      - name: Fault-injection smoke tests (A10)
        run: echo "kill/delay/malform the top dependencies; fail closed"
```

Two rules:

- **Gate on what matters, not on everything.** A 30-minute gate that blocks every PR trains people to bypass it. Keep gates fast and loud.
- **Fail closed.** No "soft warning" mode that passes on error. A gate that passes when its check fails is worse than no gate, because it reports green.
- **Keep the evidence.** The §7 table of "evidence to keep with the project" is the record a gate proves. Attach the SBOM diff and the authz scan output to the release, not just the exit code.

## 12. References

- OWASP Top 10:2025 project — `owasptopten.org` (2025 list, introduction and category pages)
- Main project page and historical editions — `owasp.org/www-project-top-ten`
- Qualys: "What Changed in OWASP Top 10 2025? Full Breakdown & Recommendations"
- Parasoft: "OWASP Top 10 2025: What Changed & New Vulnerabilities"
- SecureCodeWarrior on A10 ("Expecting the Unexpected")
- OWASP ASVS — `owasp.org/www-project-application-security-verification-standard` (v5.0.0, 345 reqs, 17 chapters)
- OWASP LLM Top 10 2026 — `genai.owasp.org/resource/owasp-top-10-for-llm-applications-2026/` (v1.0, CC BY-SA 4.0, Zenodo DOI 10.5281/zenodo.22109015)
- OWASP Agentic Applications Top 10 2026 — `genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/`
- OWASP API Security Top 10 2023 — `api-security.owasp.org` (current API edition)
- OWASP Cheat Sheet Series — `owasp.org/projects/cheat-sheet-series` (~121 sheets; index cross-maps ASVS 5.0.x and the 2021 Top 10 — verify against ASVS for the current web edition)
- In-library companions: [API Security Top 10 2023](api-security-top-10-2023-guide.md), [LLM Top 10 2026](llm-top-10-2026-guide.md), [Agentic Applications Top 10 2026](agentic-applications-top-10-2026-guide.md), [web security (hosts/CSRF/SPA)](web-security-django-hosts-csrf-and-spa-cookies.md), [server hardening checklist](../../operations/server-administration/server-hardening-checklist.md), [secrets management](../../operations/server-administration/secrets-management.md), [logging and monitoring](../../operations/server-administration/logging-and-monitoring-basics.md), [backup strategy](../../operations/server-administration/backup-strategy-and-restore.md)
