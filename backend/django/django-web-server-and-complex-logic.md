---
title: Django - Web Server and Complex Logic
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Django - Web Server and Complex Logic

This guide consolidates everything from our conversation and adds every critical detail you need to build a production-ready Django web server with complex business logic. No stone is left unturned.

---

## Table of Contents

1. [Choosing Your Development Approach: Instant vs. Expert Mode](#1-choosing-your-development-approach-instant-vs-expert-mode)
2. [Framework Selection: Django vs. Flask](#2-framework-selection-django-vs-flask)
3. [Installation and Environment Setup](#3-installation-and-environment-setup)
4. [Project Structure and Organization](#4-project-structure-and-organization)
5. [Settings Management (Development, Staging, Production)](#5-settings-management-development-staging-production)
6. [Models and Database](#6-models-and-database)
7. [Views and URL Routing](#7-views-and-url-routing)
8. [Templates and Frontend](#8-templates-and-frontend)
9. [Django Admin Interface](#9-django-admin-interface)
10. [Forms and Validation](#10-forms-and-validation)
11. [Authentication and Authorization](#11-authentication-and-authorization)
12. [Building REST APIs with Django REST Framework](#12-building-rest-apis-with-django-rest-framework)
13. [Asynchronous Views and Background Tasks](#13-asynchronous-views-and-background-tasks)
14. [Security Best Practices](#14-security-best-practices)
15. [Performance Optimization and Caching](#15-performance-optimization-and-caching)
16. [Testing Strategy](#16-testing-strategy)
17. [Logging and Monitoring](#17-logging-and-monitoring)
18. [Deployment Checklist](#18-deployment-checklist)
19. [Advanced Topics](#19-advanced-topics)
20. [Conclusion and Next Steps](#20-conclusion-and-next-steps)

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

## 6. Models and Database

### Custom User Model (DO THIS FIRST)

**Never use the default User model** – always create a custom one before your first migration:

```python
# apps/users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('editor', 'Editor'),
        ('viewer', 'Viewer'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='viewer')
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email or self.username

    @property
    def is_admin(self):
        return self.role == 'admin'

    @property
    def is_editor(self):
        return self.role in ['admin', 'editor']
```

**Then in `settings/base.py`:**

```python
AUTH_USER_MODEL = 'users.User'
```

### Model Best Practices

**Break up large models.py files:**
```
apps/orders/models/
├── __init__.py
├── order.py
├── order_item.py
├── payment.py
└── shipping.py
```

**Use abstract base models for common fields:**

```python
# apps/core/models/base.py
from django.db import models

class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class SoftDeleteModel(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True
```

### Database Migrations

```bash
# Create migration files
python manage.py makemigrations

# Review the SQL that will be executed
python manage.py sqlmigrate app_name migration_number

# Apply migrations
python manage.py migrate

# Fake a migration (if needed)
python manage.py migrate --fake app_name migration_number
```

### Database Optimization

- Use `select_related()` for ForeignKey relationships (SQL JOIN)
- Use `prefetch_related()` for ManyToMany relationships (separate query)
- Add database indexes: `db_index=True` on fields you filter on
- Use `Meta.indexes` for composite indexes

```python
class Product(models.Model):
    name = models.CharField(max_length=200, db_index=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['category', 'price']),
            models.Index(fields=['-created_at']),
        ]
```

---

## 7. Views and URL Routing

### Function-Based Views (FBVs) vs Class-Based Views (CBVs)

**FBVs** – Simple, explicit:
```python
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

@login_required
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'products/detail.html', {'product': product})
```

**CBVs** – More reusable, DRY:
```python
from django.views.generic import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin

class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'products/detail.html'
    context_object_name = 'product'
```

### URL Configuration

```python
# myproject/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('apps.api.urls')),
    path('', include('apps.products.urls')),
]

# apps/products/urls.py
from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.ProductListView.as_view(), name='list'),
    path('<int:pk>/', views.ProductDetailView.as_view(), name='detail'),
    path('create/', views.ProductCreateView.as_view(), name='create'),
]
```

### Fat Models, Thin Views

**Keep business logic in models or separate services, not in views:**

```python
# apps/products/services.py
class ProductService:
    @staticmethod
    def apply_discount(product, discount_percent):
        """Complex business logic stays here, not in the view."""
        if not 0 <= discount_percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        product.discounted_price = product.price * (1 - discount_percent / 100)
        product.save()
        return product

# apps/products/views.py
from .services import ProductService

def apply_discount_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    ProductService.apply_discount(product, request.POST.get('discount'))
    return redirect('products:detail', pk=product_id)
```

---

## 8. Templates and Frontend

### Template Structure

```
templates/
├── base.html                    # Base template with common layout
├── includes/
│   ├── header.html
│   ├── footer.html
│   └── navigation.html
├── accounts/
│   ├── login.html
│   ├── register.html
│   └── profile.html
└── products/
    ├── list.html
    ├── detail.html
    └── form.html
```

### Base Template Example

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Site{% endblock %}</title>
    {% load static %}
    <link rel="stylesheet" href="../../Backend/%7B%25%20static%20'css/style.css'%20%25%7D">
    {% block extra_css %}{% endblock %}
</head>
<body>
    {% include 'includes/header.html' %}
    
    <main>
        {% if messages %}
            {% for message in messages %}
                <div class="alert alert-{{ message.tags }}">{{ message }}</div>
            {% endfor %}
        {% endif %}
        
        {% block content %}{% endblock %}
    </main>
    
    {% include 'includes/footer.html' %}
    
    <script src="../../Backend/%7B%25%20static%20'js/main.js'%20%25%7D"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### Template Best Practices

- Use template inheritance (`{% extends %}` and `{% block %}`)
- Use `{% include %}` for reusable components
- Use `{% load %}` for custom template tags and filters
- Never put business logic in templates
- Use `|escape` or `|safe` appropriately (Django auto-escapes by default)

### Static Files

```bash
# Collect static files for production
python manage.py collectstatic
```

---

## 9. Django Admin Interface

One of Django's killer features – a fully functional admin interface auto-generated from your models.

### Basic Admin Registration

```python
# apps/products/admin.py
from django.contrib import admin
from .models import Product, Category

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'in_stock', 'created_at')
    list_filter = ('category', 'in_stock', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    list_editable = ('price', 'in_stock')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'category')
        }),
        ('Pricing', {
            'fields': ('price', 'discounted_price')
        }),
        ('Inventory', {
            'fields': ('in_stock', 'quantity')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'product_count')
    prepopulated_fields = {'slug': ('name',)}
    
    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Number of Products'
```

### Custom Admin Actions

```python
@admin.action(description='Mark selected products as out of stock')
def mark_out_of_stock(modeladmin, request, queryset):
    queryset.update(in_stock=False)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    actions = [mark_out_of_stock]
```

### Inline Admin

```python
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
```

---

## 10. Forms and Validation

### Django Forms

```python
# apps/products/forms.py
from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'category', 'in_stock']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
        }
    
    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError('Price must be greater than zero.')
        return price
    
    def clean(self):
        cleaned_data = super().clean()
        # Cross-field validation
        return cleaned_data
```

### Using Forms in Views

```python
from django.views.generic import CreateView, UpdateView
from django.urls import reverse_lazy
from .forms import ProductForm
from .models import Product

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/form.html'
    success_url = reverse_lazy('products:list')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
```

### CSRF Protection

Django includes CSRF protection by default. Ensure:
- `{% csrf_token %}` is included in all POST forms
- `CsrfViewMiddleware` is in MIDDLEWARE
- `CSRF_COOKIE_SECURE = True` in production

---

## 11. Authentication and Authorization

### Built-in Authentication Views

```python
# myproject/urls.py
urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    # This provides:
    # accounts/login/    [name='login']
    # accounts/logout/   [name='logout']
    # accounts/password_change/   [name='password_change']
    # accounts/password_change/done/   [name='password_change_done']
    # accounts/password_reset/   [name='password_reset']
    # accounts/password_reset/done/   [name='password_reset_done']
    # accounts/reset/<uidb64>/<token>/   [name='password_reset_confirm']
    # accounts/reset/done/   [name='password_reset_complete']
]
```

### Custom Login View

```python
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True
    success_url = reverse_lazy('home')
```

### Permission Checking

**Decorator-based:**
```python
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

def is_editor(user):
    return user.role in ['admin', 'editor']

@login_required
@user_passes_test(is_editor)
def edit_article(request, article_id):
    # Editing logic
    pass
```

**Class-based:**
```python
class EditorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.role in ['admin', 'editor']

class EditArticleView(LoginRequiredMixin, EditorRequiredMixin, UpdateView):
    model = Article
    fields = ['title', 'content']
```

### Custom Permissions

```python
# apps/products/models.py
class Product(models.Model):
    # ...
    class Meta:
        permissions = [
            ('can_approve_product', 'Can approve products'),
            ('can_publish_product', 'Can publish products'),
        ]
```

Check permissions:
```django
{% if perms.products.can_approve_product %}
    <button>Approve</button>
{% endif %}
```

```python
if request.user.has_perm('products.can_approve_product'):
    pass  # Do something
```

### Password Hashing

Django supports multiple password hashers. Use Argon2 for production:

```python
# settings/base.py
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.Argon2PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher',
    'django.contrib.auth.hashers.BCryptSHA256PasswordHasher',
]
```

Install: `pip install django[argon2]`

---

## 12. Building REST APIs with Django REST Framework

### Installation

```bash
pip install djangorestframework djangorestframework-simplejwt
```

### Settings

```python
# settings/base.py
INSTALLED_APPS += ['rest_framework', 'rest_framework_simplejwt']

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/day',
        'user': '1000/day',
    },
}
```

### Serializers

```python
# apps/products/serializers.py
from rest_framework import serializers
from .models import Product, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True
    )
    is_in_stock = serializers.BooleanField(source='in_stock', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'category', 'category_id', 
                  'in_stock', 'is_in_stock', 'created_at', 'updated_at']
    
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be positive")
        return value
```

### API Views

**Using ViewSets:**
```python
# apps/products/views_api.py
from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().select_related('category')
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'in_stock']
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at']
    
    @action(detail=True, methods=['post'])
    def apply_discount(self, request, pk=None):
        product = self.get_object()
        discount = request.data.get('discount')
        # Business logic
        return Response({'status': 'discount applied'})
```

### API Versioning

```python
# urls.py
from django.urls import path, include

urlpatterns = [
    path('api/v1/', include('apps.api.v1.urls')),
    path('api/v2/', include('apps.api.v2.urls')),
]
```

### API Best Practices

- Use `IsAuthenticated` by default
- Use pagination (`PageNumberPagination`)
- Use `JSONRenderer` only (disable BrowsableAPIRenderer in production)
- Implement throttling
- Use API versioning
- Implement caching

---

## 13. Asynchronous Views and Background Tasks

### Async Views

Django supports async views under ASGI:

```python
# views.py
import asyncio
from django.http import JsonResponse

async def async_view(request):
    await asyncio.sleep(1)
    return JsonResponse({'message': 'Async response'})
```

**Important:** Async views will still work under WSGI, but without the async benefits.

### Background Tasks (Celery)

For long-running tasks (up to 30 minutes or more), use Celery.

**Installation:**
```bash
pip install celery redis
```

**Configuration:**
```python
# myproject/celery.py
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

app = Celery('myproject')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
```

```python
# settings/base.py
CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = 'UTC'
```

**Define Tasks:**
```python
# apps/products/tasks.py
from celery import shared_task
import time

@shared_task
def process_order(order_id):
    """Long-running order processing task."""
    time.sleep(30)  # Simulate heavy work
    # Process order logic
    return {'status': 'completed', 'order_id': order_id}
```

**Call Tasks:**
```python
from .tasks import process_order

def create_order_view(request):
    order = Order.objects.create(...)
    process_order.delay(order.id)  # Non-blocking
    return JsonResponse({'status': 'processing', 'order_id': order.id})
```

**Start Celery:**
```bash
celery -A myproject worker -l info
```

### Django Channels for WebSockets

For real-time features (WebSockets, chat, notifications):

```bash
pip install channels channels-redis
```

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
