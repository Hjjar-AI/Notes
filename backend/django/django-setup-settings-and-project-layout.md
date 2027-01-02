---
title: Django - setup, settings and project layout
---

# Django — setup, settings and project layout

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

How to start a Django project that will still be maintainable a year later: choosing an approach and a framework, the environment, the project layout, and settings split by environment.

This guide holds sections 1–5 of the original [Django web server and complex logic](django-web-server-and-complex-logic.md), unchanged, plus a **current practice** section at the end written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are the original ones.

## In this guide

- 1. Choosing Your Development Approach: Instant vs. Expert Mode
- 2. Framework Selection: Django vs. Flask
- 3. Installation and Environment Setup
- 4. Project Structure and Organization
- 5. Settings Management (Development, Staging, Production)

---

## 1. Choosing Your Development Approach: Instant vs. Expert Mode

When building a web server with complex logic, **Expert Mode is unequivocally the right choice**.

| Aspect | Instant Mode | Expert Mode |
|--------|--------------|-------------|
| **Code depth** | Simple, illustrative examples | Production‑ready, edge‑case handling |
| **Error handling** | Minimal | Comprehensive (try/except, logging, retries) |
| **Architecture** | Single‑file scripts | Modular design (MVC, services, repositories) |
| **Performance** | Basic | Optimized (connection pooling, async, caching) |
| **Security** | Often omitted | Input validation, rate limiting, auth best practices |
| **Testing** | None | Unit/integration test suggestions |
| **Documentation** | Inline comments only | API docs, setup guides, deployment notes |

**Why Expert Mode for Complex Logic:**
- **State management** – Proper session handling, database transactions, or distributed state
- **Concurrency** – Guidance on `threading`, `asyncio` (FastAPI/Quart), or multiprocessing
- **Scalability** – Patterns like middleware, message queues (Redis/RabbitMQ), and background task workers
- **Maintainability** – Clean separation of business logic from web layer → easier to test and modify

---


## 2. Framework Selection: Django vs. Flask

### Django ("Batteries‑Included")

Django comes with everything built-in:

| Feature | What Django Provides |
|---------|---------------------|
| **ORM** | Work with databases using Python classes instead of raw SQL |
| **Admin interface** | Auto‑generated, production‑ready UI to manage your data models |
| **Authentication & Authorization** | User login/logout, password hashing, permission groups, session management |
| **Forms & Validation** | Generate HTML forms, handle CSRF tokens, validate user input |
| **URL routing** | Clean, path‑based routing with named URL patterns |
| **Template engine** | Render HTML with inheritance, filters, tags |
| **Caching** | Integrated support for memcached, Redis, database, or file‑based caching |
| **Internationalization (i18n)** | Translate your app into multiple languages |
| **Security middleware** | Protection against XSS, CSRF, SQL injection, clickjacking |
| **Testing framework** | Extends Python's `unittest` with database helpers and client simulation |
| **Management commands** | `migrate`, `createsuperuser`, `shell` – all extendable |

### Flask ("DIY")

Flask is a microframework requiring third-party extensions for most features:

| Feature | Flask Approach |
|---------|----------------|
| **ORM** | Flask-SQLAlchemy + Alembic |
| **Authentication** | Flask-Login + manual implementation |
| **Admin interface** | Flask-Admin or custom code |
| **Forms** | Flask-WTF |
| **Total packages** | 5–10+ extensions |

### When to Choose Which

**Choose Django when:**
- You need multiple cross‑cutting concerns (auth, admin, forms, DB)
- You want consistency and less glue code
- You need rapid development with complex logic (multi‑step workflows, role‑based access, reporting)
- You need a built‑in admin panel

**Choose Flask when:**
- You need fine‑grained control
- You have only one piece of complexity (e.g., real‑time WebSockets)
- You want to avoid Django's monolithic structure

**For complex logic, Django is the recommended choice.**

---


## 3. Installation and Environment Setup

### Prerequisites
- Python 3.8 or newer (check with `python --version` or `python3 --version`)
- `pip` (comes with Python)

### Step 1: Create a Virtual Environment (CRITICAL)

**Windows:**
```bash
python -m venv myenv
myenv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv myenv
source myenv/bin/activate
```

After activation, your terminal prompt will show `(myenv)`.

### Step 2: Install Django

```bash
pip install django
```

For a specific version (e.g., 4.2 LTS):
```bash
pip install django==4.2
```

### Step 3: Verify Installation

```bash
django-admin --version
```

### Step 4: Create Your Project

```bash
django-admin startproject myproject
cd myproject
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` – you should see the Django welcome page.

### Step 5: Create Your First App

```bash
python manage.py startapp myapp
```

### Troubleshooting

| Issue | Fix |
|-------|-----|
| `pip` not found | Use `python -m pip install django` |
| `django-admin` not recognized | Ensure virtual env is activated, or use `python -m django --version` |
| Permission errors | Never use `sudo` with pip (use virtual env instead) |

---


## 4. Project Structure and Organization

### Recommended Production-Ready Structure

```
myproject/                    # Project root
├── manage.py                 # Django's command-line utility
├── requirements.txt          # Production dependencies
├── requirements-dev.txt      # Development dependencies
├── .env                      # Environment variables (NEVER commit)
├── .gitignore                # Ignore .env, __pycache__, db.sqlite3, etc.
│
├── myproject/                # Project configuration
│   ├── __init__.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py           # Common settings (all environments)
│   │   ├── development.py    # Local dev settings (SQLite, DEBUG=True)
│   │   └── production.py     # Production settings (PostgreSQL, DEBUG=False)
│   ├── urls.py               # Main URL configuration
│   ├── asgi.py               # ASGI entry point for async
│   └── wsgi.py               # WSGI entry point for sync
│
├── apps/                     # All Django apps
│   ├── core/                 # Core app (common models, base classes)
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── base.py       # Abstract base models
│   │   │   └── mixins.py     # Reusable model mixins
│   │   ├── admin.py
│   │   ├── apps.py
│   │   └── management/       # Custom management commands
│   │       └── commands/
│   │
│   ├── users/                # User management app
│   │   ├── models.py         # Custom User model
│   │   ├── views.py
│   │   ├── serializers.py    # DRF serializers
│   │   ├── services.py       # Business logic
│   │   ├── permissions.py    # Custom permissions
│   │   └── tests/
│   │
│   └── [feature_app]/        # Each business domain gets its own app
│       ├── models.py
│       ├── views.py
│       ├── services.py
│       ├── repositories.py   # Data access layer
│       └── tests/
│
├── static/                   # Static files (CSS, JS, images)
├── media/                    # User-uploaded files
├── templates/                # Project-level templates
│   └── base.html             # Base template
│
├── logs/                     # Log files
├── fixtures/                 # Initial data fixtures
└── docker-compose.yml        # For containerized development
```

### Key Principles

- **Each functional area must have its own Django app**
- **Use descriptive app names that reflect business domains**
- **Separate API logic from core business logic**
- **Break up large models.py files** – one model per file, keeping model, manager, and queryset together to avoid circular imports
- **Use `apps/` directory** to keep all apps organized

### Naming Conventions

- Use descriptive variable and function names
- Adhere to PEP 8 naming conventions
- Structure your project in a modular way using Django apps to promote reusability and separation of concerns

---


## 5. Settings Management (Development, Staging, Production)

### The Settings Split Approach

Split settings into three files:

- **`base.py`** – things that apply everywhere
- **`development.py`** – local setup (SQLite, debug mode, localhost)
- **`production.py`** – live server settings (PostgreSQL, no debug)

### Example `settings/base.py`

```python
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Third-party apps
    'rest_framework',
    'corsheaders',
    # Your apps
    'apps.core',
    'apps.users',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'myproject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
```

### Example `settings/development.py`

```python
from .base import *

DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

INSTALLED_APPS += ['debug_toolbar']

MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')

INTERNAL_IPS = ['127.0.0.1']

# Email backend for development (prints to console)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Example `settings/production.py`

```python
from .base import *

DEBUG = False
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT', '5432'),
        'CONN_MAX_AGE': 600,
    }
}

# Security settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# Static files with WhiteNoise for production
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Email backend for production
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.environ.get('EMAIL_HOST')
EMAIL_PORT = os.environ.get('EMAIL_PORT')
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD')
```

### Environment Variables

Create a `.env` file (NEVER commit this):

```
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_ALLOWED_HOSTS=example.com,www.example.com
DB_NAME=mydb
DB_USER=myuser
DB_PASSWORD=mypassword
DB_HOST=localhost
```

Use `python-decouple` or `django-environ` to load these.

---


## Current practice: which Django, and where the settings live

*Added January 2027. Verified against the Django release pages and download page on 2 January 2027.*

### The version you should be starting on

Django's support window is what decides this, not the feature list. As of January 2027:

| Series | Latest patch | Mainstream support ended | Extended (security) support ends | Use it for |
| --- | --- | --- | --- | --- |
| **5.2 LTS** | 5.2.20 | 3 December 2025 | **April 2028** | Anything that must not be upgraded twice in a year |
| 6.0 | 6.0.11 | 4 August 2026 | April 2027 | Nothing new — it is already out of mainstream |
| **6.1** | 6.1.4 | April 2027 | December 2027 | New work that wants the 6.x features |
| 6.2 LTS | not released | December 2027 | **April 2030** | The upgrade target for April 2027 |

Two consequences that surprise people:

- **6.0 is a trap right now.** It shipped in December 2025 and left mainstream support in August 2026, so it gets security fixes only until April 2027. Start on 5.2 LTS or 6.1 instead.
- **The versioning scheme changes in 2028.** From Django 2028 onward, releases are named `YYYY`, ship every January, and *every* feature release gets the full three-year support period. 6.2 is the last release under the old policy, so "wait for the LTS" stops being a rule after that.

Python and database floors moved with the versions:

| Requirement | Django 5.2 | Django 6.1 |
| --- | --- | --- |
| Python | 3.10–3.14 | **3.12–3.15** (3.15 from 6.1.3) |
| PostgreSQL | 14+ | **15+** |
| MySQL | 8.0+ | **8.4+** |
| MariaDB | 10.6+ | **10.11+** |
| SQLite | 3.31+ | **3.37+** |

If a hosting provider still runs PostgreSQL 14 or Python 3.11, that alone decides your series. Check before writing code, not after:

```bash
python -m django --version
python -c "import sys; print(sys.version)"
psql --version          # or: sqlite3 --version
```

### Settings: one file per environment, never a secret in Git

The pattern that survives contact with production is a `config/settings/` package:

```
config/
├── settings/
│   ├── base.py        # everything environment-independent
│   ├── local.py       # DEBUG=True, console email, sqlite optional
│   ├── test.py        # fast hashers, in-memory cache, TASKS=DummyBackend
│   └── production.py  # strict security, real cache, real email
├── urls.py
├── asgi.py
└── wsgi.py
```

`base.py` reads every secret and every environment-specific value from the process environment and fails loudly when one is missing:

```python
import os

def env(name: str, default=None, *, required: bool = False) -> str:
    value = os.environ.get(name, default)
    if required and not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

SECRET_KEY = env("DJANGO_SECRET_KEY", required=True)
DEBUG = env("DJANGO_DEBUG", "false").lower() in {"1", "true", "yes"}
ALLOWED_HOSTS = [h.strip() for h in env("DJANGO_ALLOWED_HOSTS", "").split(",") if h]
CSRF_TRUSTED_ORIGINS = [o.strip() for o in env("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if o]
```

Note the inverted default: **`DEBUG` defaults to `False`**. A forgotten variable should make the site misbehave visibly in development, not leak tracebacks and settings to the internet in production.

For the database, take one URL rather than five variables — it is what every hosting platform already provides:

```python
import dj_database_url

DATABASES = {"default": dj_database_url.parse(env("DATABASE_URL", required=True), conn_max_age=60, conn_health_checks=True)}
```

`conn_max_age` keeps connections open between requests (a large win against a remote PostgreSQL) and `conn_health_checks` makes Django validate a reused connection first, which is what stops the "server closed the connection unexpectedly" errors that appear after an idle period behind a pooler.

### The first-hour checklist

```bash
python -m venv .venv && source .venv/bin/activate
pip install "Django>=6.1,<6.2" dj-database-url psycopg[binary] gunicorn whitenoise
django-admin startproject config .
python manage.py startapp core
python manage.py check            # must be silent
python manage.py check --deploy   # warns, loudly, on an unconfigured project
python manage.py migrate
```

Run `check --deploy` on day one, not the day before launch. It is the cheapest audit you will ever get, and every warning it prints maps to a section in [the security guide](django-security-and-performance.md). A new project normally produces a wall of warnings about `SECURE_HSTS_SECONDS`, `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` and `DEBUG` — that wall is the to-do list.

### Project layout that still makes sense at 30 apps

```
project/
├── config/                 # settings, urls, asgi/wsgi — no business logic
├── apps/
│   ├── accounts/           # one app per bounded area, not per model
│   ├── billing/
│   └── core/               # shared base models, mixins, template tags
├── templates/              # project-level templates
├── static/                 # source assets; collectstatic output is not committed
├── tests/                  # cross-app integration tests
├── pyproject.toml          # deps + ruff + pytest config in one file
├── .env.example            # every variable, no values
└── manage.py
```

Two rules do most of the work: **`config/` never imports from `apps/`** (so settings stay a leaf), and **apps never import each other's models at module level** — use `settings.AUTH_USER_MODEL`, string foreign keys, and signals or service functions at the boundary. That is what keeps `makemigrations` from exploding into circular imports once the project is big.

### Secrets, and the mistake that keeps happening

`.env` files are for local development only. In production the values come from the platform's secret store (environment variables injected at boot). Three habits worth adopting immediately:

1. `.gitignore` contains `.env`, `*.pem`, `*.sqlite3`, `media/`, `staticfiles/` on the first commit.
2. `SECRET_KEY` is generated, never typed: `python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"`.
3. Rotating `SECRET_KEY` logs everyone out (it signs sessions). Know that before you do it at 2 a.m.; with `SESSION_ENGINE` on a database or cache you can rotate with a grace period by keeping the old key in `SECRET_KEY_FALLBACKS` while sessions drain.

`SECRET_KEY_FALLBACKS` is the least-known setting in this area: it lets Django *verify* sessions and password-reset tokens signed with an old key while signing new ones with the current key. Rotation without a forced logout wave, in one deploy, then drop the old key a week later.

---

[Back to the Django guide index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
