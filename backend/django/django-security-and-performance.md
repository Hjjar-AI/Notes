---
title: Django - security and performance
---

# Django — security and performance

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

Hardening and speed: the settings that make an incident boring, and the query and caching habits that keep p95 latency flat as the table grows.

This guide holds sections 14–15 of the original [Django web server and complex logic](django-web-server-and-complex-logic.md), unchanged, plus a **current practice** section at the end written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are the original ones.

## In this guide

- 14. Security Best Practices
- 15. Performance Optimization and Caching

---

## 14. Security Best Practices

### Critical Production Settings

```python
# settings/production.py
DEBUG = False  # NEVER True in production
ALLOWED_HOSTS = ['example.com', 'www.example.com']  # Your domains

# Force HTTPS
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# HSTS
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Additional security headers
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

### Security Middleware

Ensure these are in MIDDLEWARE:
- `SecurityMiddleware`
- `XFrameOptionsMiddleware` (clickjacking protection)
- `CsrfViewMiddleware` (CSRF protection)

### Environment Variables

**NEVER** hardcode secrets:
- `SECRET_KEY` – in environment variables
- Database passwords – in environment variables
- API keys – in environment variables
- Session cookies – never logged or committed

### Input Validation

**Golden rule:** Never trust user-controlled data.

- Always sanitize user input
- Django templates auto-escape, protecting against most XSS attacks
- Use Django forms for validation

### Additional Security Measures

- Use Argon2 password hashing
- Limit admin access behind a VPN or Zero Trust proxy
- Configure rate limits for suspicious endpoints using `django-axes`
- Enable Django's `AdminEmailHandler` for 5xx alerts

### Run Security Check

```bash
python manage.py check --deploy
```

---


## 15. Performance Optimization and Caching

### Caching Strategies

Django comes with a robust cache system that lets you save dynamic pages so they don't have to be calculated for each request.

**Cache backends:**
- Memcached
- Redis
- Database caching
- File-based caching
- Local-memory caching

**Configuration:**
```python
# settings/base.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}
```

### Cache Usage

**Per-view caching:**
```python
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)  # 15 minutes
def product_list(request):
    # Expensive query
    return render(request, 'products/list.html', {'products': products})
```

**Template fragment caching:**
```html
{% load cache %}
{% cache 300 product_list %}
    <!-- Expensive rendering -->
{% endcache %}
```

**Low-level caching:**
```python
from django.core.cache import cache

def get_expensive_data():
    data = cache.get('expensive_data')
    if data is None:
        data = compute_expensive_data()
        cache.set('expensive_data', data, 3600)
    return data
```

### Database Performance

- Use `select_related()` and `prefetch_related()` to reduce queries
- Add database indexes on frequently queried fields
- Use `only()` and `defer()` to load only needed fields
- Monitor with Django Debug Toolbar

### Cache Best Practices

- Use cache versioning or custom keys to avoid collisions
- Set sensible timeouts
- Monitor cache hit rates
- Combine caching with `select_related`/`prefetch_related`

---


## Current practice: CSP is built in, and the cost of secure defaults

*Added January 2027. The CSP material is from the Django 6.0 release notes; the rest was re-checked against `check --deploy` output on 6.1.*

### Content Security Policy without a third-party package

For a decade the answer to "how do I add CSP to Django?" was `django-csp`. Since **Django 6.0** it is in core:

```python
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.csp.ContentSecurityPolicyMiddleware",
    # ...
]

from django.utils.csp import CSP

SECURE_CSP = {
    "default-src": [CSP.SELF],
    "script-src": [CSP.SELF, CSP.NONCE],
    "style-src": [CSP.SELF, CSP.NONCE],
    "img-src": [CSP.SELF, "data:"],
    "object-src": ["'none'"],
    "base-uri": ["'self'"],
    "frame-ancestors": ["'none'"],
}
```

`CSP.SELF` and `CSP.NONCE` are constants so you do not hand-write `'self'` and miscount the quotes. The nonce is exposed to templates by adding the context processor:

```python
TEMPLATES = [{
    # ...
    "OPTIONS": {"context_processors": [
        # ...
        "django.template.context_processors.csp",
    ]},
}]
```

```django
<script nonce="{{ csp_nonce }}">/* inline script, allowed by the nonce */</script>
```

Per-view control, for the one page that needs an embedded third-party widget:

```python
from django.utils.csp import CSP, csp_override, csp_exempt

@csp_override({"script-src": [CSP.SELF, "https://cdn.example.com"]})
def marketing(request): ...

@csp_exempt
def legacy_embed(request): ...
```

Roll it out in report-only mode first:

```python
SECURE_CSP_REPORT_ONLY = SECURE_CSP | {"report-uri": ["/csp-report/"]}
```

Report-only sets the header but blocks nothing, so you collect violations for a week, fix them, then set `SECURE_CSP` and delete the report-only variant. Turning CSP on straight into enforce mode on an existing site is how you take down your own login page — inline event handlers (`onclick=`) and inline `<style>` are blocked by `default-src 'self'` and are exactly what older templates are full of.

If the project already uses `django-csp`: it still works, but running both middlewares sends two headers, and browsers apply the **intersection** (the strictest combination). Migrate in one step rather than layering.

### The `check --deploy` warnings, translated

| Warning | Setting | What it actually does |
| --- | --- | --- |
| `security.W004` | `SECURE_HSTS_SECONDS` | Tells browsers to use HTTPS for this domain for N seconds. Start at 3600, not 31536000 |
| `security.W005` | `SECURE_HSTS_INCLUDE_SUBDOMAINS` | Extends HSTS to subdomains — only after every subdomain is HTTPS |
| `security.W008` | `SECURE_SSL_REDIRECT` | Redirects HTTP to HTTPS. Must be **off** if TLS terminates at a proxy that already redirects |
| `security.W012/W016` | `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` | Cookies never sent over plain HTTP |
| `security.W009` | `SECRET_KEY` | Checks length and entropy — a 12-character key fails |
| `security.W018` | `DEBUG` | `DEBUG=True` in production leaks settings, SQL and tracebacks |
| `security.W020` | `ALLOWED_HOSTS` | Empty list means host-header attacks are possible |
| `security.W021` | `SECURE_HSTS_PRELOAD` | Submits the domain to the browser preload list. **Irreversible in practice** |

Behind a TLS-terminating proxy (nginx, Caddy, a cloud load balancer), the two settings that make everything else work are:

```python
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = True
CSRF_TRUSTED_ORIGINS = ["https://app.example.com"]
```

Without `SECURE_PROXY_SSL_HEADER`, Django thinks every request is HTTP: `request.is_secure()` is `False`, `SECURE_SSL_REDIRECT` loops forever, and secure cookies are refused. It is the single most common "works locally, redirect loop in production" cause.

### The application-level holes that no setting fixes

Settings get the infrastructure right; these are the ones that appear in real code review:

- **`mark_safe` / `|safe` on user data.** Any path where request data reaches `mark_safe` is XSS. The template engine escapes by default; every `|safe` is a decision to stop escaping.
- **`raw()` / `extra()` / `RawSQL` with f-strings.** `Model.objects.raw(f"SELECT * FROM t WHERE id = {pk}")` is SQL injection with a friendly name. Use parameters: `raw("SELECT * FROM t WHERE id = %s", [pk])`.
- **`fields = "__all__"` in a `ModelForm` or serializer** on a model that has a `role`, `is_staff`, `balance` or `owner` field. Mass assignment, one request away.
- **File uploads trusted by extension.** Check magic bytes (`python-magic`), re-encode images, serve from a separate domain or object storage.
- **SSRF in anything that fetches a URL** (link previews, webhooks, image importers): validate the scheme, resolve the host, and refuse private ranges (`127.0.0.0/8`, `10/8`, `172.16/12`, `192.168/16`, `169.254/16`, `::1`).
- **Secrets in logs.** `LOGGING` at `DEBUG` with a request logger will happily record an `Authorization` header. Filter it.
- **Object-level authorisation by URL parameter.** The pattern in [the views guide](django-views-templates-admin-and-forms.md) — `get_object_or_404(qs_for_user, pk=pk)` — is the fix; `get_object_or_404(Model, pk=pk)` is the bug.

### Performance: measure, then cache, then denormalise

Optimise in this order, because each step costs more complexity than the one before:

1. **Queries.** N+1 is still the number one cause of slow Django pages. `django-debug-toolbar` in development, `django-silk` or `pg_stat_statements` in staging. A page with 200 queries is not fixed by Redis.
2. **Indexes.** `EXPLAIN (ANALYZE, BUFFERS)` on the three slowest queries; add the index the planner asked for; re-measure.
3. **Caching.** Start with the cheap, correct layers:

```python
CACHES = {"default": {
    "BACKEND": "django.core.cache.backends.redis.RedisCache",
    "LOCATION": "redis://127.0.0.1:6379/1",
    "TIMEOUT": 300,
}}

CACHE_MIDDLEWARE_SECONDS = 60          # with UpdateCacheMiddleware / CacheMiddleware
```

4. **Denormalise.** Counters, `GeneratedField`, materialised views — last, because every one of them is a consistency bug waiting to be written.

What each layer buys, honestly:

| Change | Typical effect | Cost |
| --- | --- | --- |
| Kill an N+1 on a list page | 10–100× fewer queries | An afternoon |
| Add a composite index | One query goes from 400 ms to 2 ms | A migration, some write cost |
| `select_related` on the detail page | 3 queries instead of 30 | Zero |
| Per-view cache (60 s) | 90% fewer hits on hot endpoints | Stale data window |
| Redis sessions | Removes a DB write per request | One more service |
| Read replica | Offloads reporting | Replica lag, routing code |
| `CONN_MAX_AGE` | Removes connection setup per request | Must match the proxy's idle timeout |

Three settings that cost nothing and are frequently missing in production:

```python
CONN_MAX_AGE = 60                 # reuse database connections
CONN_HEALTH_CHECKS = True         # validate before reuse (5.1+)
DATA_UPLOAD_MAX_NUMBER_FIELDS = 1000
```

`CONN_HEALTH_CHECKS` matters specifically with a connection pooler or a managed database that silently drops idle connections: without it, the first request after an idle period fails. With it, Django opens a fresh connection instead.

### Static files and the cache header trap

```python
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
```

`ManifestStaticFilesStorage` rewrites every static URL with a content hash (`app.3f2a1c.css`) and thus allows `Cache-Control: max-age=31536000, immutable`. Files referenced by a hard-coded path in a template or a `style` attribute break at `collectstatic` time with `ValueError: Missing staticfiles manifest entry` — which is the feature working: it fails at deploy, not in a user's browser five minutes later.

Anything user-uploaded (`MEDIA_ROOT`) must not go through the app in production: serve it from object storage (S3 + `django-storages`) or from nginx/Caddy with `X-Accel-Redirect`. Serving media through Django ties up a worker per download and bypasses every caching layer you built.

---

[Back to the Django guide index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
