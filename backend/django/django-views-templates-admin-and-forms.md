---
title: Django - views, templates, admin and forms
---

# Django — views, templates, admin and forms

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

The request path: URL routing, function and class-based views, templates, the admin as a tool rather than a CMS, and forms that validate rather than hope.

This guide holds sections 7–10 of the original [Django web server and complex logic](django-web-server-and-complex-logic.md), unchanged, plus a **current practice** section at the end written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are the original ones.

## In this guide

- 7. Views and URL Routing
- 8. Templates and Frontend
- 9. Django Admin Interface
- 10. Forms and Validation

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


## Current practice: template partials, streaming and admin discipline

*Added January 2027. Template partials and `forloop.length` are Django 6.0 features, verified against the 6.0 release notes.*

### Template partials replace the `_fragment.html` directory

Before 6.0, reusing a fragment meant a separate file per fragment and an `{% include %}` for each one. Django 6.0 added named partials **inside** a template:

```django
{# templates/books/detail.html #}
{% partialdef bookcard %}
  <article class="card">
    <h2>{{ book.title }}</h2>
    <p>{{ book.author.name }}</p>
  </article>
{% endpartialdef %}

<h1>{{ book.title }}</h1>
{% partial bookcard %}
```

And from anywhere else — another template, a view, or an HTMX endpoint — address the partial by name:

```django
{% include "books/detail.html#bookcard" %}
```

```python
def book_card(request, pk):
    book = get_object_or_404(Book.objects.select_related("author"), pk=pk)
    return render(request, "books/detail.html#bookcard", {"book": book})
```

Why this matters more than it looks: **the fragment and the full page can no longer drift apart**. The card rendered by the HTMX endpoint is byte-identical to the one on the page, because it is the same source. It also removes a whole class of "which file did I edit?" bugs when the same card appears in three lists.

The naming form `template_name#partial_name` works in `get_template`, `render`, `{% include %}`, and `TemplateResponse` — so it slots into existing views with no restructuring.

Also new in 6.0 and small but useful: `{{ forloop.length }}` inside a `{% for %}` gives the total number of iterations without `|length` gymnastics on the queryset (which would trigger a second query).

### Function or class: pick on the strength of the flow

The old argument is settled in practice: **use function-based views for anything with branching, and class-based views for CRUD rectangles**. A `ListView` with a queryset, pagination and a template is four lines and correct. A `DetailView` overridden in five places to add permission checks and computed context is a function-based view wearing a costume.

For anything that mutates data, the shape below is the one that survives:

```python
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages

@login_required
@require_POST
def book_delete(request, pk):
    book = get_object_or_404(Book.objects.for_user(request.user), pk=pk)
    book.soft_delete()          # or .delete()
    messages.success(request, "Book removed.")
    return redirect("books:list")
```

`get_object_or_404` on a **scoped queryset** is the whole authorisation model for object-level access: if the object is not in the user's queryset, it does not exist as far as this view is concerned. Returning 404 rather than 403 for someone else's object is deliberate — it does not confirm the object exists.

`@require_POST` on every destructive endpoint, plus the CSRF token, is what stops a link in an email from deleting a row.

### Streaming, downloads and upload limits

```python
from django.http import StreamingHttpResponse, FileResponse
import csv

def export_csv(request):
    def rows():
        yield "title,author\n"
        for book in Book.objects.select_related("author").iterator(chunk_size=2000):
            yield f"{book.title},{book.author.name}\n"
    return StreamingHttpResponse(rows(), content_type="text/csv")

def download(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return FileResponse(book.file.open("rb"), as_attachment=True, filename=book.original_name)
```

Three things streaming changes: the response can no longer be wrapped in a transaction (`ATOMIC_REQUESTS` breaks it), middleware that inspects `response.content` breaks it, and errors raised after the first byte cannot become a 500. Do the authorisation check before the generator starts.

Uploads are governed by two settings that are frequently left at defaults in projects that accept photos:

```python
DATA_UPLOAD_MAX_MEMORY_SIZE = 2_621_440     # 2.5 MB of non-file POST data
FILE_UPLOAD_MAX_MEMORY_SIZE = 2_621_440     # in-memory threshold, spills to disk above
DATA_UPLOAD_MAX_NUMBER_FILES = 50           # reject 10,000-file multipart bombs early
```

Validate content by **extension, declared content type and a magic-byte check**, in that order, and never by extension alone. Store uploads outside the web root (or on object storage) so that an uploaded `.html` cannot be served as HTML from your domain.

### Admin: a staff tool, not a CMS

The admin is the fastest interface to your data and the most dangerous one, because it is generated from the models. Four habits:

```python
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "status", "total_cents", "created_at")
    list_select_related = ("customer",)     # no N+1 in a 100-row changelist
    list_filter = ("status", "created_at")
    search_fields = ("customer__email", "external_id")
    readonly_fields = ("created_at", "updated_at", "external_id")
    date_hierarchy = "created_at"

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs if request.user.is_superuser else qs.filter(owner=request.user)

    def has_delete_permission(self, request, obj=None):
        return False        # soft delete for everyone, including superusers
```

- `list_select_related` on every changelist with a foreign key in `list_display`. Without it the admin issues one query per row and a 50-row page becomes 51 queries.
- `search_fields` on related lookups (`customer__email`) uses a JOIN; on `external_id` it is an index hit. Do not put unindexed `TextField`s in there.
- `readonly_fields` for anything a human should not be able to change by accident — timestamps, external IDs, computed totals.
- Move the admin URL (`path("internal/console/", admin.site.urls)`) to reduce log noise, but do not mistake it for security. Real protection is: staff accounts only, strong passwords, 2FA on the identity provider, and network restriction in front of `/admin` where possible.

The admin also has a genuinely good feature most projects never enable: **`admin.site.enable_nav_sidebar`** (default on since 3.1) plus `AdminSite.get_app_list` grouping, which makes the difference between a usable tool and forty unlabelled model links for anyone who is not the author.

### Forms: validation belongs in `clean_*`, not the view

```python
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ("room", "starts_at", "ends_at", "notes")

    def clean(self):
        data = super().clean()
        starts, ends = data.get("starts_at"), data.get("ends_at")
        if starts and ends and ends <= starts:
            raise forms.ValidationError("End must be after start.")
        if starts and starts < timezone.now():
            self.add_error("starts_at", "Start time is in the past.")
        return data
```

- `add_error(field, msg)` attaches the message to the field so it renders next to the input; `raise ValidationError` becomes a non-field error. Both are useful; pick deliberately.
- `ModelForm` with an explicit `fields` tuple. `fields = "__all__"` means every field you add to the model later is instantly editable by users — that is how `is_staff` ends up in a signup form.
- A form that is not valid must re-render with the bound instance (`return render(request, "form.html", {"form": form})`), never redirect — the redirect throws away the error messages and the user's typing.
- For file fields, validate in `clean_<field>` **before** the file is saved; `form.cleaned_data["file"].content_type` is attacker-controlled, so check magic bytes too.

### The bits that catch people at the end of the request path

- **`{% csrf_token %}` in every POST form**, including AJAX ones (send `X-CSRFToken` from the cookie). Behind a proxy, `CSRF_TRUSTED_ORIGINS` must list the public scheme and host, or every POST fails with "CSRF verification failed" *only in production*.
- **Custom 404/500 templates** belong in `templates/404.html` and `templates/500.html`, and with `DEBUG=False` are the only error pages users will ever see.
- **`APPEND_SLASH`** costs a redirect per mistyped URL; canonicalise links in the templates instead.
- **`{% url %}` with namespaced names** (`books:detail`) fails loudly at render time if the route moves, which is exactly when you want to hear about it.

---

[Back to the Django guide index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
