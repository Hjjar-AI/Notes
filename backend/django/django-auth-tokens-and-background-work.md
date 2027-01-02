---
title: Django - authentication, tokens and background work
---

# Django — authentication, tokens and background work

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

Users, sessions, permissions, a REST API for the Android client, and work that must not happen inside a request.

This guide holds sections 11–13 of the original [Django web server and complex logic](django-web-server-and-complex-logic.md), unchanged, plus a **current practice** section at the end written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are the original ones.

## In this guide

- 11. Authentication and Authorization
- 12. Building REST APIs with Django REST Framework
- 13. Asynchronous Views and Background Tasks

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


## Current practice: tokens, async and the tasks framework

*Added January 2027. The `django.tasks` material is from the Django 6.0 release notes; the token guidance follows DRF and `djangorestframework-simplejwt` documentation as of this date.*

### Before the first migration: `AUTH_USER_MODEL`

```python
AUTH_USER_MODEL = "accounts.User"
```

Swapping the user model **after** the first migration is one of the few genuinely painful changes in Django: every `ForeignKey(settings.AUTH_USER_MODEL)`, every admin, every `django_admin_log` row, every migration that referenced `auth.User` has to be rewritten. Do it at project creation, with a `User(AbstractUser)` that exists even if it adds nothing yet — the empty subclass is free insurance:

```python
class User(AbstractUser):
    pass
```

### Password hashing moved, and the defaults matter

Django 6.0 raised the PBKDF2 iteration count to **1,200,000**. Two consequences:

- A login that felt instant on 5.2 costs noticeably more CPU on 6.0/6.1. That is the point — it is also why password hashing belongs on a worker or a large instance, not a 256 MB container that will fall over during a login burst.
- **Argon2id is now the sensible default** if you can add a dependency: `pip install argon2-cffi`, then

```python
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]
```

Keep the PBKDF2 hasher in the list: existing hashes remain verifiable and are silently upgraded on next login (`password_needs_rehash`). Removing it locks out everyone whose password was hashed with it.

### Sessions or tokens: the actual decision

| Client | Credential | Why |
| --- | --- | --- |
| Server-rendered browser app | Session cookie (`HttpOnly`, `Secure`, `SameSite=Lax`) | Revocable server-side, no token in JavaScript reachable by XSS |
| Mobile app (the Android client) | Opaque token or JWT with a short life + refresh token | No cookies, offline start, per-device revocation |
| Service to service | Long-lived token in the platform secret store, rotated on schedule | No interactive login |
| Third-party integration | OAuth2 authorization code + PKCE | The user never hands you their password |

A JWT is **not** a session: it cannot be revoked without a blocklist or a short expiry plus refresh. Choose a life you are comfortable honouring (access 5–15 minutes, refresh 1–7 days with rotation), and enable refresh-token rotation and blacklisting:

```python
# settings.py (djangorestframework-simplejwt)
from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=10),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=3),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "UPDATE_LAST_LOGIN": True,
}
```

...plus `rest_framework_simplejwt.token_blacklist` in `INSTALLED_APPS` and `"rest_framework_simplejwt.authentication.JWTAuthentication"` in `DEFAULT_AUTHENTICATION_CLASSES`. Without the blacklist app, "log out on this device" is a client-side illusion.

DRF defaults worth setting once, in `REST_FRAMEWORK`:

```python
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework_simplejwt.authentication.JWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],   # deny by default
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.CursorPagination",
    "PAGE_SIZE": 50,
    "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.ScopedRateThrottle"],
    "DEFAULT_THROTTLE_RATES": {"auth": "10/min", "read": "300/min", "write": "60/min"},
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],          # no browsable API in prod
}
```

`IsAuthenticated` as the default, with `AllowAny` opted into per public endpoint, is the only ordering that fails safe. The reverse default — `AllowAny` globally, `IsAuthenticated` where someone remembered — is how internal dashboards end up public.

`CursorPagination` beats `PageSizePagination` on large or fast-changing tables: it cannot skip pages (no `OFFSET` scan) and does not duplicate rows when data is inserted between requests. The cost is no "jump to page 50", which almost nobody needs in an API.

### Async views: what is actually async

```python
async def dashboard(request):
    stats = await aget_stats()                      # must be awaitable
    user = await request.auser()                    # async user accessor
    return render(request, "dash.html", {"stats": stats, "user": user})
```

The rule that decides whether async helps: **async only pays off when the view waits on I/O you do not control** — several outbound HTTP calls, or a database driver that is genuinely async (`psycopg` 3 in async mode, `asyncpg`). Wrapping sync Django ORM calls in `sync_to_async` gives you a thread per call and no throughput gain.

Concretely:

- Never call the sync ORM from an `async def` view: Django raises `SynchronousOnlyOperation`. Use `await Model.objects.aget(...)`, `acreate`, `acount`, `async for` over `aiterator()` — these exist, and they are the only ORM calls that are safe there.
- `sync_to_async(fn, thread_sensitive=True)` (the default) serialises calls onto one thread; `thread_sensitive=False` allows concurrency at the cost of correctness when the function touches shared state.
- Django 6.0 added **`AsyncPaginator` / `AsyncPage`**, so pagination works in async views without blocking (`Paginator` would raise).
- Streaming a large response is where async earns its keep: `async def` generator + `StreamingHttpResponse` frees the worker while bytes trickle out.
- ASGI deployment (uvicorn/hypercorn/daphne) is required; WSGI will happily run `async def` views, one at a time, which defeats the purpose.

### Django 6.0's tasks framework — and the trap in it

Django 6.0 shipped a **first-party task interface**, not a task queue:

```python
from django.tasks import task

@task
def send_welcome_email(user_id: int) -> None:
    ...

send_welcome_email.enqueue(user_id=42)     # call site stays synchronous
```

Configuration lives in one setting:

```python
TASKS = {
    "default": {
        "BACKEND": "django.tasks.backends.immediate.ImmediateBackend",
        "QUEUES": ["default"],
    },
}
```

**The trap**: the only bundled backends are `ImmediateBackend` (runs the function inline, synchronously, in the request) and `DummyBackend` (records calls, runs nothing — for tests). There is **no bundled worker process**. So `@task` + `.enqueue()` on a stock install is not background work at all; it is a function call with extra steps, and a slow task still blocks the response.

What it *is* good for, today:

- A stable, framework-owned call site. `send_welcome_email.enqueue(...)` means you can change the execution strategy later without touching call sites.
- In tests, `DummyBackend` gives you "was this task queued?" assertions with no broker.
- Community backends plug in behind the same interface (`django-tasks-local` provides a thread-pool backend with in-memory result storage — useful for a single-process deployment, but results vanish on restart and there is no retry).

| Requirement | Use |
| --- | --- |
| Fire-and-forget, single process, okay to lose on restart | `django-tasks-local` thread pool, or `threading.Thread` |
| Retries, schedules, visibility in a dashboard | **Celery + Redis/RabbitMQ** |
| Minimal, Redis already present | **RQ** or **dramatiq** |
| Cron-like periodic jobs, no queue | `manage.py <command>` in system cron / systemd timer, or `django-q2` |
| Test-time assertions about queued work | `TASKS` → `DummyBackend` |

If you do run Celery, the four settings that prevent most incidents:

```python
CELERY_TASK_ACKS_LATE = True             # redeliver if a worker dies mid-task
CELERY_TASK_REJECT_ON_WORKER_LOST = True
CELERY_TASK_TIME_LIMIT = 300             # hard kill, so one task cannot wedge a worker
CELERY_WORKER_PREFETCH_MULTIPLIER = 1    # fair dispatch for long tasks
```

And the design rule that outranks all of them: **tasks must be idempotent**. An at-least-once queue will deliver the same message twice, and the second run must not double-charge a card. Pass IDs, look up state inside the task, and guard writes with a unique constraint or a status check.

### Background work and the request cycle

Whatever runs the task, the boundary is the same: **nothing slow and nothing unreliable happens inside a request**. Email, PDF generation, image resizing, third-party API calls, webhooks out — all of it goes through a queue, and the request returns as soon as the database write commits:

```python
from django.db import transaction

with transaction.atomic():
    order = Order.objects.create(...)
    transaction.on_commit(lambda: send_receipt.enqueue(order_id=order.pk))
```

`on_commit` is not optional politeness. Without it, the task runs before the transaction commits, the worker cannot find the row, retries three times, and the receipt never arrives — for every order, only under load.

---

[Back to the Django guide index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
