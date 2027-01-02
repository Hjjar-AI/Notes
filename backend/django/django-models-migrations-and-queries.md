---
title: Django - models, migrations and queries
---

# Django — models, migrations and queries

[Django web server and complex logic](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)

The database layer: models, fields, relationships, migrations, and the query habits that decide whether a page takes 20 ms or 2 s.

This guide holds section 6 of the original [Django web server and complex logic](django-web-server-and-complex-logic.md), unchanged, plus a **current practice** section at the end written in January 2027 against Django 5.2 LTS and 6.1. Section numbers are the original ones.

## In this guide

- 6. Models and Database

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


## Current practice: migrations, N+1 queries and fetch modes

*Added January 2027. The `fetch_mode()` material is from the Django 6.1 release notes; the rest is field experience that has not changed.*

### Migrations are a deployment artefact, not a development side effect

Three commands earn their place in CI:

```bash
python manage.py makemigrations --check --dry-run   # fails if models changed without a migration
python manage.py migrate --plan                     # what would run, in order
python manage.py sqlmigrate billing 0007            # the actual SQL, before it touches production
```

`makemigrations --check --dry-run` in CI is the single highest-value line in this file. It catches the case where someone edits a model, forgets the migration, and the tests pass because the test database is built from models rather than migrations — then production breaks on deploy.

**Squashing**: after twenty migrations on one app, `squashmigrations` keeps the history readable. Squash only migrations that have already run everywhere; the squashed file must be committed alongside the originals (`--no-optimize` when a `RunPython` must be preserved verbatim).

**Data migrations** are the part people get wrong. Inside a migration, never import the model class:

```python
from django.db import migrations

def forwards(apps, schema_editor):
    Invoice = apps.get_model("billing", "Invoice")
    for invoice in Invoice.objects.filter(total_cents__isnull=True).iterator(chunk_size=500):
        invoice.total_cents = int(invoice.total * 100)
        invoice.save(update_fields=["total_cents"])

class Migration(migrations.Migration):
    dependencies = [("billing", "0006_invoice_total")]
    operations = [migrations.RunPython(forwards, migrations.RunPython.noop)]
```

`apps.get_model` returns the model *as it was at that point in history*. Importing the real model gives you today's fields against yesterday's schema — the classic "column does not exist" during deploy. Always supply the reverse function (`noop` if genuinely irreversible) so a failed deploy can roll back.

**Long-running migrations**: adding an index to a large table locks writes on older PostgreSQL unless you use `AddIndexConcurrently` (with `atomic = False`). Adding a non-nullable column with a default is cheap on PostgreSQL 11+ and expensive on MySQL — for large tables, add nullable, backfill in batches, then `AlterField` to non-null in a second migration.

### The N+1 query, and the three ways to kill it

```python
# 400 queries for 400 rows
for book in Book.objects.all():
    print(book.author.name, book.publisher.name)

# 3 queries: one per relation
Book.objects.select_related("author", "publisher")

# 3 queries: many-to-many and reverse relations, one query per relation
Book.objects.prefetch_related("tags", "reviews")

# targeted prefetch: filter and annotate the children without re-querying
from django.db.models import Prefetch
Book.objects.prefetch_related(
    Prefetch("reviews", queryset=Review.objects.filter(published=True).order_by("-created_at")[:3], to_attr="latest_reviews")
)
```

Rules of thumb, refined over enough incidents to be boring:

- `select_related` is a **SQL JOIN** — forward `ForeignKey`/`OneToOne`, one query, wider rows.
- `prefetch_related` is a **second query plus a Python join** — `ManyToMany`, reverse `ForeignKey`, and anything you want to filter separately.
- Combining both on a deep chain is where `select_related("a__b__c")` starts producing duplicate rows and 40-column `SELECT`s. Two levels is usually enough.

Then measure, because "usually enough" is not a measurement:

```python
from django.test.utils import CaptureQueriesContext
from django.db import connection

with CaptureQueriesContext(connection) as ctx:
    list(Book.objects.select_related("author")[:50])
print(len(ctx.captured_queries))
```

Wrap that in a test with a hard ceiling and the N+1 cannot come back quietly:

```python
def test_book_list_query_count(client, django_assert_max_num_queries):
    with django_assert_max_num_queries(4):
        client.get("/books/")
```

### New in 6.1: fetch modes turn N+1 into an exception

Django 6.0/6.1 added deferred-field loading semantics that let you *forbid* the implicit query:

```python
from django.db.models import FETCH_RAISE, FETCH_PEERS

# default: accessing an unfetched field quietly issues another query
Book.objects.all()

# raise FieldFetchBlocked instead of querying
Book.objects.fetch_mode(FETCH_RAISE).only("title")

# fetch sibling rows of the same model in one go, collapsing most N+1 cases to two queries
Book.objects.fetch_mode(FETCH_PEERS)
```

`FETCH_RAISE` is the interesting one for production: pair it with `only()`/`defer()` in a hot path and any accidental lazy load becomes a test failure or a 500 in staging, rather than a hidden query on every request. It is a per-queryset opt-in, so adopt it where you already know the shape of the data.

Also changed in 6.1, and quietly breaking: `first()` and `last()` **no longer fall back to ordering by primary key** when `order_by()` was called with no arguments. Code that relied on that implicit ordering now gets whatever the database returns. Audit any `.order_by().first()` in the codebase.

### Transactions, locking and the one setting people misapply

```python
from django.db import transaction

with transaction.atomic():
    seat = Seat.objects.select_for_update().get(pk=seat_id)
    if seat.taken:
        raise SeatTaken
    seat.taken = True
    seat.save(update_fields=["taken"])
```

- `ATOMIC_REQUESTS = True` wraps every request in a transaction. Convenient, and a foot-gun: exceptions swallowed by middleware still commit, long requests hold locks, and streaming responses cannot be wrapped. Prefer explicit `atomic()` around the write path.
- `select_for_update()` needs the lock *inside* the transaction to mean anything.
- `on_commit()` is where side effects belong — sending email, pushing to a queue. Do it before commit and the recipient gets a message about a row that was rolled back.

### Indexes and constraints worth writing by hand

```python
class Order(models.Model):
    customer = models.ForeignKey("accounts.Customer", on_delete=models.PROTECT, related_name="orders")
    status = models.CharField(max_length=20, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    total_cents = models.BigIntegerField()

    class Meta:
        indexes = [
            models.Index(fields=["customer", "-created_at"], name="order_cust_recent_idx"),
            models.Index(fields=["status"], condition=Q(status="pending"), name="order_pending_idx"),
        ]
        constraints = [
            models.CheckConstraint(condition=Q(total_cents__gte=0), name="order_total_non_negative"),
            models.UniqueConstraint(fields=["customer", "external_id"], name="order_customer_external_uniq"),
        ]
```

- Composite index order matters: `(customer, created_at)` serves "this customer's recent orders"; `(created_at, customer)` does not.
- Partial indexes (`condition=`) are the cheapest way to make a queue table fast — index only the rows the worker polls.
- `CheckConstraint` and `UniqueConstraint` are enforced by the database, which means they hold even when data arrives by migration or `psql`. Application-level validation does not.
- `models.GeneratedField` (database-computed columns, 5.0+) is worth knowing for denormalised totals; it cannot be written to, which is exactly the point.

### Reading `EXPLAIN` without a PhD

```sql
EXPLAIN (ANALYZE, BUFFERS) SELECT ... ;
```

Look for three things in order: **Seq Scan on a large table** (missing index, or the planner refusing one), a **row estimate wildly off from the actual** (stale statistics — `ANALYZE`), and **Buffers: read** far above `hit` (the working set does not fit in memory). Everything else is tuning; these three are bugs.

---

[Back to the Django guide index](django-web-server-and-complex-logic.md) · [Django](README.md) · [Backend](../../backend/README.md)
