---
title: Web Security - Django Hosts, CSRF, and SPA Cookies
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:20:04Z
---

# Web Security - Django Hosts, CSRF, and SPA Cookies

<details>
<summary>Guide sections</summary>

- [Threats and scope](#guide-section-1)
- [Django host configuration](#guide-section-2)
- [CSRF controls and cookie behavior](#guide-section-3)
- [Delivering a token to an SPA](#guide-section-4)
- [Historical Quiz project inconsistency](#guide-section-5)
- [Implementation review checklist](#guide-section-6)
- [Literal source settings and request examples](#guide-section-7)
- [Complete source examples](#guide-section-8)

</details>

One reference combining the saved Django/Quiz configuration notes with the general CSRF guide. The project findings below are historical source observations; they were not checked against application code in this workspace.

<a id="guide-section-1"></a>

## Threats and scope

| Threat | Mechanism and source examples |
|---|---|
| Host-header manipulation | The Host header selects the destination site and may influence routing, absolute URLs/emails, and cache keys. Source examples: poisoned reset link `https://evil.com/reset?token=...`; cache poisoning; path/host-based web cache deception exposing private content; SSRF/internal-service or virtual-host routing. |
| CSRF | An authenticated visitor opens an attacker page; the browser attaches session cookies to a forged request. A cookie-only endpoint without an anti-CSRF nonce may confuse it with an intended user action. |
| Banking example | Hidden POST form to `https://bank.com/transfer`, `amount=10000`, `toAccount=Hacker123`, automatic JavaScript submission with `sessionid`: source outcome is a $10,000 unauthorized transfer. |
| Mutation coverage | POST, PUT, PATCH, DELETE, and improperly state-changing GET/query-string endpoints; hidden forms, JavaScript, or image requests can trigger vulnerable actions. |
| Impact | Account email/password/security-question changes; purchases/transfers/payment-method changes; admin-account creation/config changes; edits/deletion of user data, orders, or medical records. The source rates this high priority and references OWASP Top 10/PCI-DSS as compliance context. |

<a id="guide-section-2"></a>

## Django host configuration

`ALLOWED_HOSTS` lists accepted domain names; the source describes invalid hosts as rejected with `400 Bad Request`/`DisallowedHost`. Its default note is an empty list permitting localhost/127.0.0.1 during DEBUG development.

| Environment/setting | Source configuration |
|---|---|
| Local development | `localhost`, `127.0.0.1`; list or comma-separated environment variable. |
| Production | Explicit domains and every accessed subdomain: `example.com`, `www.example.com`, `api.example.com`; update when adding a domain. Avoid `['*']`; omit URL scheme. |
| Environment parsing | `os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')`; configure each environment correctly. |
| Reverse proxy | Nginx/Apache must forward the original Host. Only trust `USE_X_FORWARDED_HOST=True` when a trusted proxy sets X-Forwarded-Host correctly. |
| Port detail from original | The source suggests `example.com:8080` for a nonstandard port and no port for 80/443; this statement is preserved as an unverified source detail. |

<a id="guide-section-3"></a>

## CSRF controls and cookie behavior

Django's source description uses a `csrftoken` cookie, hidden form field or `X-CSRFToken` header for mutations, validation on the backend, and token rotation on login. A session token alone does not establish that an action was intended.

| SameSite mode | Saved behavior/UX description |
|---|---|
| Strict | Same-site cookies only; external links may make visitors appear logged out; source calls it maximum protection and suggests it for sensitive admin panels. |
| Lax | Same-site requests plus top-level link navigation; source says cross-site POST/image/AJAX requests omit the cookie. Better external-link UX. |
| None | Cross-site cookies allowed; pair with Secure/HTTPS for third-party integration. No standalone CSRF protection. |

The source records Chrome/Edge/Firefox switching unspecified cookies to Lax around 2020. Set attributes explicitly rather than depend on browser defaults, especially with older Safari/iOS/Chromium forks.

SameSite alone does not cover every source-listed concern: timing/context quirks in meta-refresh/window.location redirects, popup/window.open/window.opener interactions, prerender/caching, compromised same-site subdomains (eTLD+1, `.example.com`, `malicious.example.com`), same-origin XSS, and malicious extensions replaying cookies. Source bypass examples are retained as examples, not reproduced or verified.

| Layer | Consolidated requirement from the sources |
|---|---|
| Synchronizer token | Cryptographically unpredictable per-session/per-request value in a hidden field or custom header; server compares with session value and rejects mismatches. Same-Origin Policy prevents a normal cross-site attacker reading it. Source generator example: `crypto.randomBytes`. |
| Double-submit alternative | `csrf_token=abc123` cookie plus `X-CSRF-Token: abc123`; compare values. Source notes suitability for stateless/JWT architectures and susceptibility to subdomain cookie writes. |
| Origin/Referer | Trusted allow-list such as `https://yourapp.com`; source recipe rejects missing/untrusted Origin and uses Referer as additional evidence, since privacy browsers may strip it. |
| SPA headers/CORS | Require `X-Requested-With: XMLHttpRequest` or CSRF header; custom cross-origin headers trigger OPTIONS preflight. Restrict Access-Control-Allow-Origin to intended origins; do not use `*` with credentials. |
| Safe HTTP methods | GET/HEAD should be read-only; remove state changes triggered by GET query strings. |
| Cookie flags | Explicit SameSite=Lax/Strict, Secure for HTTPS, HttpOnly for session cookies. |
| XSS defense | CSP, input sanitization, output escaping; XSS can steal accessible tokens or issue same-origin requests, so CSRF controls do not replace XSS controls. |

<a id="guide-section-4"></a>

## Delivering a token to an SPA

| Approach | Handling | Source trade-offs |
|---|---|---|
| A: HttpOnly CSRF cookie + response-body token | Login or `/csrf/` returns token JSON; frontend keeps it in memory/state (source also mentions localStorage) and sends X-CSRFToken for mutations. Refresh after rotation/expiry/login. | Hides the cookie from JavaScript; requires explicit token management. The original recommends this approach, while its XSS discussion still applies to accessible response-body tokens. |
| B: JavaScript-readable CSRF cookie | `CSRF_COOKIE_HTTPONLY=False`; frontend reads `document.cookie` and attaches the header. | Simpler integration, but readable cookie/token exposed by XSS. |

Choose one delivery contract consistently across all cookie-setting endpoints. For A, use `CSRF_COOKIE_HTTPONLY=True`, keep `csrf_token` in LoginView/GetCSRFTokenView response bodies, and have other endpoints return it or fetch `/csrf/`. Include the token on every state-changing fetch/AJAX request.

HTTPS production uses `CSRF_COOKIE_SECURE=True`; the source derives session/CSRF Secure flags with `os.environ.get('USE_HTTPS', 'True') == 'True'`. Its development `.env` instead uses lowercase `USE_HTTPS=false`, plus DEBUG=True, `CORS_ORIGINS=http://localhost:5173`, localhost/127.0.0.1 hosts, and a DJANGO_SECRET_KEY placeholder. These literal choices remain in the examples.

For a different SPA origin, configure `CSRF_TRUSTED_ORIGINS`; the source assigns `CORS_ALLOWED_ORIGINS`, populated from `CORS_ORIGINS`. Source summary flags also include SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax', and CSRF_COOKIE_SAMESITE='Lax'.

<a id="guide-section-5"></a>

## Historical Quiz project inconsistency

| Source observation | Consequence described |
|---|---|
| `apps/core/utils.py` → `set_csrf_cookie` uses HttpOnly=True | After login, frontend cannot read that cookie and must use the response-body token. |
| Global `settings.py` has CSRF_COOKIE_HTTPONLY=False | Other cookie-setting paths may produce readable cookies. |
| LoginView returns token JSON | Supports approach A. |
| GetCSRFTokenView uses `ensure_csrf_cookie` without explicit HttpOnly | Follows the global flag, producing a mixed frontend contract. |

The source remedy is a uniform global flag and token delivery strategy; this record does not assert those findings are current.

<a id="guide-section-6"></a>

## Implementation review checklist

- Inventory POST/PUT/PATCH/DELETE and any mutating GET endpoints; apply token checks to every mutation.
- Keep host/domain and origin allow-lists specific and current; verify proxy forwarding and credentialed CORS.
- Apply consistent cookie flags/token delivery; refresh on login/rotation.
- Preserve safe GET/HEAD behavior; address XSS with CSP/sanitization/escaping.
- The source calls for checking login and a subsequent POST; no application checks were run here.


<a id="guide-section-7"></a>

## Literal source settings and request examples

Original request indicators: `Host: evil.com`, `<form action="https://bank.com/transfer" method="POST">`, `IMG`, `<form>`, and `<link rel="prerender">`. Cookie attributes include `Domain`, `SameSite=Strict`, and `SameSite=Lax; Secure; HttpOnly`.

Saved settings spellings: `ALLOWED_HOSTS = ['*']` (source production anti-pattern), default `[]`, `DEBUG=False` requiring configured hosts, `USE_X_FORWARDED_HOST = True` for the trusted-proxy case, and `CSRF_COOKIE_HTTPONLY = False` for approach B. The source prose uses `USE_HTTPS=true` for HTTPS while its preserved Python parser compares against `'True'`; that casing difference remains visible.

<a id="guide-section-8"></a>

## Complete source examples

Examples and their code comments are preserved verbatim.

<details>
<summary>1.1 What is the `Host` Header?</summary>

```http
GET /login/ HTTP/1.1
Host: example.com
```

</details>

<details>
<summary>1.4 Configuring `ALLOWED_HOSTS` Correctly</summary>

```python
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
```

</details>

<details>
<summary>1.4 Configuring `ALLOWED_HOSTS` Correctly</summary>

```ini
ALLOWED_HOSTS=localhost,127.0.0.1
```

</details>

<details>
<summary>1.4 Configuring `ALLOWED_HOSTS` Correctly</summary>

   ```ini
   ALLOWED_HOSTS=example.com,www.example.com,api.example.com
   ```

</details>

<details>
<summary>1.4 Configuring `ALLOWED_HOSTS` Correctly</summary>

```python
import os

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')
```

</details>

<details>
<summary>2.5 Choosing an Approach and Implementing Consistently</summary>

```python
CSRF_COOKIE_HTTPONLY = True
```

</details>

<details>
<summary>2.5 Choosing an Approach and Implementing Consistently</summary>

```javascript
fetch('/api/v1/some-endpoint/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken,
    },
    body: JSON.stringify(data),
});
```

</details>

<details>
<summary>2.5 Choosing an Approach and Implementing Consistently</summary>

```python
CSRF_COOKIE_SECURE = True   # cookie only sent over HTTPS
```

</details>

<details>
<summary>2.5 Choosing an Approach and Implementing Consistently</summary>

```python
SESSION_COOKIE_SECURE = os.environ.get('USE_HTTPS', 'True') == 'True'
CSRF_COOKIE_SECURE = os.environ.get('USE_HTTPS', 'True') == 'True'
```

</details>

<details>
<summary>2.5 Choosing an Approach and Implementing Consistently</summary>

```python
CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS
```

</details>

<details>
<summary>2.6 Example Configuration Summary</summary>

```ini
DEBUG=True
USE_HTTPS=false
CORS_ORIGINS=http://localhost:5173
ALLOWED_HOSTS=localhost,127.0.0.1
DJANGO_SECRET_KEY=your-secure-secret-key-here
```

</details>

<details>
<summary>2.6 Example Configuration Summary</summary>

```python
CSRF_COOKIE_HTTPONLY = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_SECURE = os.environ.get('USE_HTTPS', 'True') == 'True'
CSRF_COOKIE_SECURE = os.environ.get('USE_HTTPS', 'True') == 'True'
```

</details>
