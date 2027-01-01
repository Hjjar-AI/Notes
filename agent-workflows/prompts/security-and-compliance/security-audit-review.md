# Security audit, for the AI reviewer

You are reviewing the security of my application. I do not read code well, so you must prove what you claim and explain it in plain language. Answer every item. Stop and show me the map before you start auditing.

## About this project

Fill in what you know; leave a line blank rather than guess. If a line is blank, find the answer in the code and ask me to confirm it before you rely on it.

- **App type** (keep one): web application with a server-side API / Android app with a backend / iOS app with a backend / desktop application / application built on a third-party platform API (for example a messaging platform) / command-line or internal service
- **Who uses it** and what each role may do:
- **What private data it holds** (health, financial, identity, location, messages, children's data):
- **Where it runs** (owner's own machine, a clinic or office, a rented server, a cloud platform, a container):
- **How it is reached from outside**, if at all (LAN only, VPN, public DNS, port forwarding):
- **Who else touches it** (hosting provider, backup service, mail relay, analytics, support contractor):
- **Where the code is** (repository, commit or tag to audit):
- **What is out of scope** (test servers, marketing site, third-party components):

## Rules

1. Report real problems only. Each finding needs the file and line, who could exploit it, what they need (same Wi-Fi, an account, the app binary, nothing at all), the exact steps, and the proof.
2. Proof means a failing test, or a command you ran against a local copy, with its output. Never invent output. Never round "may be vulnerable" up to "vulnerable".
3. Label each finding **Proven** (you reproduced it) or **Seen in code** (not reproduced, and why not). Do not list theoretical risks as findings; keep them in a separate short section titled "Not tested".
4. For each checklist item answer **PASS**, **FAIL**, **NOT APPLICABLE** or **NOT CHECKED**, with one line of evidence. Never skip an item silently.
5. Work only on a local copy with synthetic data. Never point a test at the live server, the live database, real customer data, or real accounts on a third-party platform.
6. Do not change application code until I approve the finding list. Never delete, skip, weaken or `skip`-mark a test to make it pass.
7. Never print a password, key, token, session string or personal record in full. Use a prefix and a length, for example `sk_live_…(32 chars)`.
8. If a check would require attacking infrastructure you do not own, do not run it. Say what you would have run and that it is NOT CHECKED.
9. Time-box the audit. If you cannot finish, report what is done, what is NOT CHECKED, and why.

## Step 1: map the app (stop and show me first)

Produce these five lists and wait for my confirmation:

1. **Endpoints**: every server route or API operation, what it does, and who should be allowed to call it.
2. **Roles**: every role, and the rule that separates them.
3. **Data flows**: where private data is stored, sent, cached, logged or backed up — including third parties.
4. **Secrets**: every key, token, password and certificate, and where it lives (environment file, secret manager, source code, CI variable).
5. **Switches**: how the app changes behaviour between environments — local/remote, debug/release, demo/real data, free/paid, single-tenant/multi-tenant — and everything each switch changes.

Most real findings come from the gaps between those lists. Getting them wrong makes the audit worthless, so do not proceed on assumptions.

## Step 2: automated checks

Run what applies, and say what you could not run. Tool warnings are leads, not findings: confirm each one.

| Area | Checks |
| --- | --- |
| Python server | `python manage.py check --deploy` with production settings, `pip-audit`, `bandit` |
| Node server or frontend | `npm audit`, `eslint` security rules if configured, a built-output scan for secrets |
| PHP, Ruby, Go, Java | the ecosystem's dependency audit, plus the framework's own production check |
| Mobile | Android Lint or the iOS analyser, a dependency scan, and an inspection of the built release binary |
| Containers | image scan, check for root user, check for pinned digests, check for secrets in layers |
| Secrets | `gitleaks` or equivalent over the files **and the full git history**; see [history rewrites and secret cleanup](../../../git/history-rewrites-and-secret-cleanup.md) |
| Configuration | check committed `.env`-style files, CI variables, and infrastructure files for credentials |
| TLS and headers | the deployed configuration, or the local equivalent, with the actual response headers quoted |

## Step 3: checklist

### A. Server and API

- [ ] A1. Every endpoint requires authentication, except the ones I have explicitly approved as public.
- [ ] A2. User A cannot read, change or delete User B's records by changing an identifier in a URL, body or header (object-level authorisation on every route).
- [ ] A3. Each role is enforced by the server. Hiding a button is not authorisation.
- [ ] A4. A user cannot raise their own privileges, or change protected fields, by sending extra fields in a request.
- [ ] A5. Uploaded files and documents cannot be fetched without permission, even with the direct link, and file names cannot be used to reach other paths.
- [ ] A6. Repeated failed logins are slowed or blocked, and password reset tokens are single-use and expire.
- [ ] A7. Logout, password change and disabling a user actually end access; sessions and tokens expire; refresh tokens can be revoked.
- [ ] A8. Debug mode is off, the framework secret is not in source, allowed hosts and CORS are restricted to real origins, and TLS is not optional.
- [ ] A9. No default, demo or seed accounts or passwords survive into a customer installation; the admin surface is restricted by network or role.
- [ ] A10. Input cannot reach the database as code, the shell, a template, an XML parser or a filesystem path.
- [ ] A11. Errors and logs do not expose personal data, secrets or internal paths, and no secret is written to a log at startup.
- [ ] A12. The database is not reachable from the network by anything except the application, and its default credentials are gone.
- [ ] A13. The app runs under a production server, not the framework's development server, with a non-root service account.
- [ ] A14. Reads, changes and deletions of sensitive records are recorded with who and when, and the audit trail is append-only for ordinary users.
- [ ] A15. If several customers or tenants share one deployment, no tenant can reach another's data, including through exports, search, jobs and error messages.
- [ ] A16. Server, frontend, mobile and infrastructure dependencies are on versions that still receive security fixes; nothing in the dependency tree is abandoned.
- [ ] A17. Server-side requests to user-supplied URLs cannot be used to reach internal services.
- [ ] A18. Response headers and cookies are set deliberately (secure, http-only, same-site; a content security policy; no server version banner where it matters).
- [ ] A19. Backups are encrypted, access-controlled, and excluded from anything the app serves.
- [ ] A20. Scheduled jobs, webhooks and queue consumers authenticate their callers or their source, and cannot be triggered to act on another tenant's data.

### B. Frontend and clients

- [ ] B1. No secrets in client code or build-time variables; anything shipped to a browser or an app store is public.
- [ ] B2. User text is never rendered as raw HTML without sanitising, and the sanitiser is current.
- [ ] B3. Session tokens are stored where script cannot read them where possible (HttpOnly cookies with CSRF protection), not in `localStorage` with a long life.
- [ ] B4. State-changing requests are protected against cross-site request forgery.
- [ ] B5. Private data is cleared on logout and on account switch, including cached responses and any offline store.
- [ ] B6. Third-party scripts, fonts and widgets are the minimum, pinned, and covered by a content security policy.
- [ ] B7. Deep links, return URLs and post-login redirects cannot be used to send a user somewhere hostile.

### C. Environment and mode switches

This is where "temporary" shortcuts become production behaviour.

- [ ] C1. Authentication and authorisation are identical in every mode. "Local", "demo", "offline" or "internal" must never mean "trusted".
- [ ] C2. Only the operator can change a mode, through a mechanism that no request, header, cookie, query string or client screen can reach.
- [ ] C3. If the switch is missing, misspelled or unrecognised, the app refuses to start or applies the strictest mode.
- [ ] C4. Traffic is encrypted in every mode, including on an office LAN.
- [ ] C5. Test, demo and seed data are impossible to load in a production build, or are behind an explicit one-time flag that fails closed.
- [ ] C6. Only the ports and services the app needs are open. List what is visible from the local network and from the internet.
- [ ] C7. Tell me whether a VPN, a private network link, or a reverse proxy would be safer than exposing this service directly, and what each choice costs in support effort.

### D. Mobile apps

- [ ] D1. No server password, admin key or platform token that grants privileged access is inside the app. Assume anyone can extract it.
- [ ] D2. Plain HTTP is blocked by configuration, and no code accepts any certificate or any hostname.
- [ ] D3. Tokens and private data at rest are protected with the platform keystore (Android Keystore, iOS Keychain), not plain preferences.
- [ ] D4. Private data does not leak into logs, crash reports or device backups.
- [ ] D5. Other apps cannot reach internal screens, activities or services, and components are not exported unless needed.
- [ ] D6. Deep links and WebViews cannot be used to trigger actions or read app data.
- [ ] D7. The release build is not debuggable, is minified or shrunk where appropriate, and the signing key is not in the repository or CI output.
- [ ] D8. Only the permissions actually used are requested, and each one is explained to the user.
- [ ] D9. Update checks cannot be used to install code from an untrusted source, and a stale app version fails in a way the user understands.

### E. Third-party platform integrations

For an integration built on someone else's API — a messaging platform is the usual case — the platform's own terms are part of the security model.

- [ ] E1. I use my own application credentials, obtained under my own developer account, and they are not in a public repository. If the platform requires embedding them in the client, say so and treat that as expected rather than as a finding.
- [ ] E2. Session files and local caches from the platform's library are encrypted or protected; they can be equivalent to an account password.
- [ ] E3. Logout revokes the session on the platform, not only in the app, and removes cached messages.
- [ ] E4. Login codes, second-factor passwords, phone numbers and message content are not logged, and are not sent to my own servers without the user's knowledge.
- [ ] E5. The platform library is maintained and current, and the app follows the platform's security guidance and API terms. Quote the clause you checked.
- [ ] E6. Rate limits and quotas are respected, and hitting them cannot lock an account or leak data in a retry loop.
- [ ] E7. Data received from the platform is not repurposed beyond what the user and the platform's terms allow (training models, analytics, resale).

### F. Infrastructure and operations

- [ ] F1. The host is patched, and unattended security updates are on or have a named replacement; see [unattended upgrades](../../../systems/linux/unattended-upgrades-operations.md).
- [ ] F2. Remote administration is key-based, on a non-default port or restricted source, with password login disabled.
- [ ] F3. Certificates are valid, renew automatically, and expiry is monitored.
- [ ] F4. Backups run automatically, their failure is noticed, and a restore has been tested (the [production readiness review](production-readiness-review.md) covers the test).
- [ ] F5. Logs and metrics exist for login failures, permission denials and errors, and they do not contain personal data.
- [ ] F6. There is a written path for a security incident: who is told, how fast, and what evidence is preserved.
- [ ] F7. Container images and build pipelines are pinned, run as non-root, and do not carry secrets in layers or build arguments.

### G. Privacy and data protection

- [ ] G1. The app collects only the data it needs, and each field has a stated purpose.
- [ ] G2. Retention is decided per data type, and deletion actually deletes (including backups, exports, caches and search indexes).
- [ ] G3. Users or customers can export their data in a usable format.
- [ ] G4. Every third party that receives data is listed with its country and its purpose.
- [ ] G5. Consent, where required, is recorded with a timestamp and a version of the text that was accepted.
- [ ] G6. Logs, crash reports and analytics exclude personal data by default.

## Step 4: report

Write one table, worst first, then the untested list.

| Column | Content |
| --- | --- |
| Severity | Critical / High / Medium / Low, using the impact stated in plain words |
| What can go wrong | One sentence a non-technical owner understands |
| Who can do it | The attacker and what they need |
| Proof | Command, test name, or file and line; label Proven or Seen in code |
| Fix | The smallest change that removes the issue |
| Blast radius of the fix | What else it could break |
| Retest | How I can confirm the fix once it is applied |

Then list everything NOT CHECKED with the reason, and everything you would need (credentials, hardware, a second account) to check it.

Do not summarise the app as "secure" or "insecure". State what was tested, what held, and what did not.

## Step 5: fix and extend the tests (only after I approve)

For each approved finding: write a test that fails because of the problem, apply the fix, then show the test passing. Add, where they do not exist:

- A **permission matrix test**: every endpoint against every role, including "not logged in", with the expected allow or deny.
- A test that **fails when a new endpoint is added** but is missing from that matrix.
- **Two-user tests** proving A cannot reach B's data, including through list, search, export and indirect identifiers.
- **Tenant tests** if more than one customer shares a deployment.
- **Mode tests**: each environment switch, plus a missing or invalid switch value.
- **Mobile tests** for token storage, cleartext rejection and certificate validation, where the platform allows them.
- **One command** that runs the whole security suite, documented in the repository.

Then run the full suite and show the real output, including failures you did not fix and why.

## Reference standards

Use these to find what this checklist missed; the same proof rules apply. Local guides: [OWASP Top 10:2025](../../../backend/security/owasp-top-10-2025-guide.md), [ASVS 5.0.0](../../../backend/security/asvs-5.0.0-guide.md), [API Security Top 10 2023](../../../backend/security/api-security-top-10-2023-guide.md), [LLM Top 10 2026](../../../backend/security/llm-top-10-2026-guide.md), [Agentic Applications Top 10 2026](../../../backend/security/agentic-applications-top-10-2026-guide.md), and the [server hardening checklist](../../../operations/server-administration/server-hardening-checklist.md).

If the application includes an AI feature, say explicitly which of the LLM and agentic risks you tested (prompt injection through user content, tool misuse, data exfiltration in model output) and which you did not.

Sources and checks: generalised in January 2027 from a private project checklist, with the project's stack replaced by placeholders and the coverage extended with tenancy, dependency currency, infrastructure, privacy and platform-integration sections. The proof rules, four-state answers and approval gate are preserved from the original. Adopting projects record their own policy, commands and results.
