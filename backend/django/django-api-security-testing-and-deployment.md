---
title: Django - Part 2: APIs, security, testing and deployment
---

# Django — Part 2: APIs, security, testing and deployment

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

Django REST Framework, async views and background tasks, security hardening, performance and caching, testing, logging and monitoring, the deployment checklist, and advanced topics. This is part of [Django web server and complex logic](django-web-server-and-complex-logic.md), split on 2 January 2027 without cutting anything; section numbers are the original ones.

The other part:

- [Part 1: build the project](django-project-build-guide.md)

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


---

[Back to the index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
