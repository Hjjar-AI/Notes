---
title: Django - Part 1: build the project
---

# Django — Part 1: build the project

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

Choosing an approach and a framework, the environment, project layout, settings per environment, models, views and routing, templates, the admin, forms, and authentication. This is part of [Django web server and complex logic](django-web-server-and-complex-logic.md), split on 2 January 2027 without cutting anything; section numbers are the original ones.

The other part:

- [Part 2: APIs, security, testing and deployment](django-api-security-testing-and-deployment.md)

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


---

[Back to the index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
