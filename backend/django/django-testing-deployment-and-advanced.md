---
title: Django - testing, deployment and advanced topics
---

# Django — testing, deployment and advanced topics

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

Proving it works, shipping it, and the material that only matters once real users and real data arrive.

This guide holds sections 16–20 of the original [Django web server and complex logic](django-web-server-and-complex-logic.md), unchanged, plus a **current practice** section at the end written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are the original ones.

## In this guide

- 16. Testing Strategy
- 17. Logging and Monitoring
- 18. Deployment Checklist
- 19. Advanced Topics
- 20. Conclusion and Next Steps

---

## 16. Testing Strategy

### Django's Test Framework

Django extends Python's `unittest` with database helpers and client simulation.

**Basic Test:**
```python
# apps/products/tests.py
from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from .models import Product

User = get_user_model()

class ProductModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.product = Product.objects.create(
            name='Test Product',
            price=19.99,
            created_by=self.user
        )
    
    def test_product_creation(self):
        self.assertEqual(self.product.name, 'Test Product')
        self.assertEqual(self.product.price, 19.99)
        self.assertEqual(self.product.created_by, self.user)
    
    def test_product_str(self):
        self.assertEqual(str(self.product), 'Test Product')
```

### View Tests

```python
class ProductViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client.login(username='testuser', password='testpass123')
    
    def test_product_list_view(self):
        response = self.client.get('/products/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'products/list.html')
```

### Using Factories

Use `factory_boy` for test data:

```bash
pip install factory-boy
```

```python
# apps/products/factories.py
import factory
from django.contrib.auth import get_user_model
from .models import Product, Category

User = get_user_model()

class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
    
    username = factory.Sequence(lambda n: f'user{n}')
    email = factory.LazyAttribute(lambda obj: f'{obj.username}@example.com')
    password = factory.PostGenerationMethodCall('set_password', 'testpass123')

class CategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Category
    
    name = factory.Sequence(lambda n: f'Category {n}')
    slug = factory.Sequence(lambda n: f'category-{n}')

class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Product
    
    name = factory.Sequence(lambda n: f'Product {n}')
    price = factory.Faker('pydecimal', left_digits=3, right_digits=2, positive=True)
    category = factory.SubFactory(CategoryFactory)
    created_by = factory.SubFactory(UserFactory)
```

### Testing Best Practices

- Use `setUpTestData` for class-level data (runs once, faster)
- Use `@override_settings()` for environment-specific tests
- Use `manage.py test` parameters to run specific tests
- Run tests with warnings enabled: `python -Wa manage.py test`
- Consider using `pytest` for more advanced testing

### Running Tests

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test apps.products

# Run a specific test class
python manage.py test apps.products.tests.ProductModelTest

# Run with more verbose output
python manage.py test --verbosity=2
```

---


## 17. Logging and Monitoring

### Basic Logging Configuration

```python
# settings/base.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,  # Important: preserve Django's default logs
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {asctime} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
        'mail_admins': {
            'level': 'ERROR',
            'class': 'django.utils.log.AdminEmailHandler',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
        'django.request': {
            'handlers': ['mail_admins', 'file'],
            'level': 'ERROR',
            'propagate': False,
        },
        'apps': {
            'handlers': ['file', 'console'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
```

### Using Logging in Your Code

```python
import logging

logger = logging.getLogger(__name__)

def complex_business_logic(data):
    try:
        logger.info(f"Processing data: {data}")
        result = perform_calculation(data)
        logger.debug(f"Calculation result: {result}")
        return result
    except Exception as e:
        logger.error(f"Error in business logic: {e}", exc_info=True)
        raise
```

### Log Rotation

Use `RotatingFileHandler` or `TimedRotatingFileHandler` for automatic log file management.

### Log Levels

- **DEBUG** – Detailed information, typically of interest only when diagnosing problems
- **INFO** – Confirmation that things are working as expected
- **WARNING** – An indication that something unexpected happened
- **ERROR** – Due to a more serious problem, the software has not been able to perform some function
- **CRITICAL** – A serious error, indicating that the program itself may be unable to continue running

### Monitoring Tools

- **Django Debug Toolbar** – Development performance profiling
- **Sentry** – Error tracking and monitoring
- **New Relic / Datadog** – Production performance monitoring
- **Prometheus + Grafana** – Open-source monitoring stack

---


## 18. Deployment Checklist

### Pre-Deployment Checklist

```bash
# 1. Run security check
python manage.py check --deploy

# 2. Collect static files
python manage.py collectstatic

# 3. Run migrations
python manage.py migrate

# 4. Run tests
python manage.py test
```

### Critical Settings for Production

```python
# settings/production.py
DEBUG = False
ALLOWED_HOSTS = ['example.com', 'www.example.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

### Database

- Use PostgreSQL or MySQL in production (not SQLite)
- Keep database credentials in environment variables

### Web Server Configuration

**Option 1: Gunicorn + Nginx**
```bash
pip install gunicorn
gunicorn myproject.wsgi:application --workers 4 --bind 0.0.0.0:8000
```

**Option 2: uWSGI + Nginx**

**Option 3: ASGI with Daphne/Uvicorn** (for async)

### Environment Variables

```bash
# Production environment variables
export DJANGO_SETTINGS_MODULE=myproject.settings.production
export DJANGO_SECRET_KEY=your-secret-key
export DJANGO_ALLOWED_HOSTS=example.com
export DB_NAME=mydb
export DB_USER=myuser
export DB_PASSWORD=mypassword
export DB_HOST=localhost
export EMAIL_HOST=smtp.example.com
export EMAIL_HOST_USER=user@example.com
export EMAIL_HOST_PASSWORD=email-password
```

### Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DJANGO_SETTINGS_MODULE=myproject.settings.production
    env_file:
      - .env
    depends_on:
      - db
      - redis

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=mydb
      - POSTGRES_USER=myuser
      - POSTGRES_PASSWORD=mypassword
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine

volumes:
  postgres_data:
```

### Static Files in Production

- Use **WhiteNoise** for serving static files directly from Django
- Or use **Nginx** to serve static files

**WhiteNoise installation:**
```bash
pip install whitenoise
```

```python
# settings/production.py
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

### System Requirements

- **Minimum:** 2GB RAM, 20GB SSD
- **Recommended:** 4GB+ RAM
- **CPU:** At least 2 cores

---


## 19. Advanced Topics

### Custom Management Commands

```python
# apps/core/management/commands/cleanup_old_data.py
from django.core.management.base import BaseCommand
from datetime import timedelta
from django.utils import timezone
from apps.products.models import Product

class Command(BaseCommand):
    help = 'Delete products older than 30 days'

    def add_arguments(self, parser):
        parser.add_argument('--days', type=int, default=30)

    def handle(self, *args, **options):
        days = options['days']
        cutoff = timezone.now() - timedelta(days=days)
        count = Product.objects.filter(created_at__lt=cutoff).delete()
        self.stdout.write(f'Deleted {count[0]} products')
```

### Signals

```python
# apps/products/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Product

@receiver(post_save, sender=Product)
def notify_new_product(sender, instance, created, **kwargs):
    if created:
        send_mail(
            'New Product Added',
            f'A new product "{instance.name}" was added.',
            'admin@example.com',
            ['admin@example.com'],
            fail_silently=True,
        )
```

### Middleware

```python
# apps/core/middleware.py
import time
from django.utils.deprecation import MiddlewareMixin

class RequestTimingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.start_time = time.time()
    
    def process_response(self, request, response):
        if hasattr(request, 'start_time'):
            duration = time.time() - request.start_time
            response['X-Response-Time'] = f'{duration:.2f}s'
        return response
```

### Custom Template Tags

```python
# apps/core/templatetags/custom_filters.py
from django import template

register = template.Library()

@register.filter
def currency(value):
    return f'${value:.2f}'

@register.simple_tag
def current_time(format_string):
    from datetime import datetime
    return datetime.now().strftime(format_string)
```

---


## 20. Conclusion and Next Steps

### Summary

You now have a comprehensive foundation for building a Django web server with complex logic:

1. **Choose Expert Mode** for production-ready, maintainable code
2. **Select Django** for its batteries-included philosophy
3. **Set up properly** with virtual environments and split settings
4. **Structure your project** modularly with separate apps per domain
5. **Use the Admin** for rapid data management
6. **Implement REST APIs** with DRF for modern frontends
7. **Handle background tasks** with Celery for long-running operations
8. **Secure your app** with production-grade settings
9. **Optimize performance** with caching and database indexing
10. **Test thoroughly** with Django's testing framework
11. **Log everything** for debugging and monitoring
12. **Deploy carefully** following the production checklist

### Next Steps

1. **Build a prototype** – Start with a minimal viable product
2. **Set up CI/CD** – Automate testing and deployment
3. **Monitor in production** – Use Sentry, New Relic, or similar
4. **Scale horizontally** – Add load balancers and multiple workers
5. **Keep learning** – Follow Django's official documentation and community

### Recommended Reading

- Django Official Documentation: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- Two Scoops of Django (book)
- Django for APIs (book)

---

**Remember:** Building complex systems is an iterative process. Start simple, add complexity gradually, and always test thoroughly. Good luck with your Django project!


---


## Current practice: tests that fail in CI, deploys that roll back

*Added January 2027. Parallel-test and `MAILERS` notes are from the 6.0/6.1 release notes; the deployment material is the checklist that has kept working.*

### A test setup that runs in under a minute

```bash
pip install pytest pytest-django pytest-xdist pytest-cov factory_boy freezegun
```

```ini
# pyproject.toml
[tool.pytest.ini_options]
DJANGO_SETTINGS_MODULE = "config.settings.test"
python_files = ["test_*.py", "*_test.py"]
addopts = "-ra --strict-markers --create-db -p no:cacheprovider"
```

```bash
pytest -n auto -q --cov=apps --cov-report=term-missing
```

- `-n auto` (pytest-xdist) shards across cores. Django 6.0 added a `forkserver` start method for parallel test databases, which avoids the stop-the-world forks that `fork` triggers on large test suites — on a big project the difference is minutes, not seconds.
- `--create-db` forces a fresh test database; without it a schema change silently reuses a stale one and a passing build lies.
- `config/settings/test.py` should make the suite fast and deterministic: `PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]`, `EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"`, `CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}`, `TASKS = {"default": {"BACKEND": "django.tasks.backends.dummy.DummyBackend"}}`.
- `factory_boy` over fixtures: a factory that only sets the fields the test cares about keeps tests readable and survives model changes.
- `freezegun`/`time-machine` for anything that touches `timezone.now()`, expiry or scheduling. Never `time.sleep()` in a test.

### Test the three things that actually break

Coverage percentage is a poor target; these three categories are a good one:

```python
def test_owner_can_see_order(client, order, user):
    client.force_login(user)
    assert client.get(f"/orders/{order.pk}/").status_code == 200

def test_stranger_gets_404_not_403(client, order, other_user):
    client.force_login(other_user)
    assert client.get(f"/orders/{order.pk}/").status_code == 404

def test_list_query_count_does_not_regress(client, django_assert_max_num_queries, user):
    client.force_login(user)
    with django_assert_max_num_queries(5):
        client.get("/orders/")

def test_checkout_is_idempotent(order, settings):
    settings.TASKS = {"default": {"BACKEND": "django.tasks.backends.dummy.DummyBackend"}}
    pay(order.pk); pay(order.pk)
    order.refresh_from_db()
    assert order.charge_count == 1
```

**Authorisation negative tests** (the 404), **query-count ceilings** (the N+1), and **idempotency** (the double charge) catch the incidents that page people. A project with 40% coverage of exactly these is safer than 95% coverage of getters.

### Logging that survives an incident

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"json": {"format": '{"t":"%(asctime)s","lvl":"%(levelname)s","logger":"%(name)s","msg":"%(message)s"}'}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "json"}},
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django.request": {"handlers": ["console"], "level": "WARNING", "propagate": False},
        "django.security": {"handlers": ["console"], "level": "WARNING", "propagate": False},
        "apps": {"handlers": ["console"], "level": "INFO"},
    },
}
```

Rules: **structured (one JSON object per line)**, **stdout only** (the platform collects it), **never `DEBUG` in production** (it logs SQL and can log credentials in URLs), and put a request ID in a `contextvars.ContextVar` via middleware so a log line can be traced to a request. `django.request` at `WARNING` is what delivers 500s to Sentry — a common misconfiguration is leaving it at `ERROR` with `propagate: False` and losing the traceback.

Scrub on the way out: an `Authorization` header, a `?token=` query string and a password-reset URL are all things logs capture by default and auditors ask about later.

### Deployment: the checklist, in order

1. **`python manage.py check --deploy`** — zero warnings except the deliberate ones (see [security and performance](django-security-and-performance.md)).
2. **Migrations are a separate step from app start.** Run `migrate` once, against the production database, before the new code serves traffic — not in every container's `CMD`, where ten replicas race to apply the same migration.
3. **Migrations must be backwards-compatible for one deploy** (expand/contract): add the nullable column and dual-write, deploy, backfill, then remove the old path in a later release. A migration that drops a column the old code still reads takes the site down for the length of the rollout.
4. **Static files**: `collectstatic --noinput` during the build, `ManifestStaticFilesStorage` for hashed names, served by the proxy or a CDN.
5. **Workers**: gunicorn `--workers $((2*$(nproc)+1)) --threads 2` for sync views; uvicorn workers only if the app is genuinely async. Set `--timeout 30` (or higher than the slowest legitimate request) and `--graceful-timeout 30`.
6. **Proxy timeouts longer than app timeouts**, or nginx returns 504 while the app is still working and the client retries the write.
7. **Health endpoints**: `/healthz` (process alive, no DB) and `/readyz` (DB reachable, migrations applied). Load balancers need the first; deploys need the second.
8. **Backups before `migrate`**, and a restore that has been rehearsed. An untested backup is a hope.
9. **Rollback plan**: the previous image tag, pinned dependencies (`pip freeze`/lock file), and a migration that can be reversed (or a `RunPython.noop` that at least does not corrupt data).

A minimal `Dockerfile` that matches the above:

```dockerfile
FROM python:3.13-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev
COPY . .
RUN python manage.py collectstatic --noinput
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "60"]
```

### Email is changing in 7.0

Django 6.1 introduced a **`MAILERS`** setting that will replace `EMAIL_BACKEND` and the `EMAIL_*` family in **Django 7.0**. On 6.1 the old settings still work and emit deprecation warnings; new projects can adopt `MAILERS` now (per-purpose mailers — transactional vs bulk, each with its own backend and from-address) and write code that will not need touching at 7.0. If the project is on 5.2 LTS, ignore this until the upgrade; the warnings only appear once you move.

### Upgrade cadence

| Cadence | Action |
| --- | --- |
| Monthly | Patch release (`pip install -U "Django==<series>.latest"`), read the release notes for the `.1`/`.2` security notes |
| Quarterly | `pip list --outdated`, upgrade one dependency family at a time, run the suite |
| Annually | Feature release: read "backwards incompatible changes" in the release notes **first**, then upgrade and run `check --deploy` |
| Every two years | LTS upgrade: 5.2 LTS → **6.2 LTS (April 2027)** is the next one, supported to April 2030 |

The deprecation timeline is the reason to move on the LTS cadence rather than "when it breaks": Django removes deprecated APIs one release after the warning appears, so a project that skips two LTS releases faces a wall of removals in one upgrade. `python -W error::DeprecationWarning manage.py test` surfaces the warnings *before* they become removals — run it once per cycle and the next upgrade is dull, which is the goal.

### Advanced topics that come up in the second year

- **Multi-tenancy.** Schema-per-tenant (PostgreSQL `search_path` + `django-tenants`) or row-level (`tenant_id` on every model + a manager that filters by request). Row-level is simpler to operate, schema-per-tenant is simpler to reason about. Decide before the first customer, not after.
- **Full-text search.** PostgreSQL `SearchVector`/`SearchQuery`/`SearchRank` covers most needs without Elasticsearch; add `GinIndex` and a `SearchVectorField` maintained in a trigger or a signal.
- **Background imports and long uploads.** Chunked uploads (`Content-Range`), a resumable endpoint, a task per chunk, and a status row the client polls. Never a 200 MB multipart POST through the app server.
- **Payment webhooks.** Idempotency keys stored in a unique-indexed table, signature verification before parsing, and a `200` returned before the work happens (queue it).
- **Read replicas.** `DATABASES["replica"]` + a router that sends reads there, with `transaction.atomic(using="default")` forced around anything that must read its own write. Replica lag is a *user-visible* bug, not a tuning problem.
- **Data retention and deletion.** "Delete my account" means delete rows in 30 tables and the files in object storage; design the cascade (`on_delete=PROTECT` plus an explicit deletion task) while there is one user, not ten thousand.

---

[Back to the Django guide index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
