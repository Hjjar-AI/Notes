---
title: Python Web Server with PostgreSQL
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Python Web Server with PostgreSQL

This guide walks you through every step needed to build a Python web application backed by a PostgreSQL database. We'll cover installation, configuration, code examples for popular frameworks, best practices, and deployment considerations—no detail left behind.

---

## Table of Contents
1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Installing PostgreSQL](#installing-postgresql)
   - [Ubuntu/Debian](#ubuntudebian)
   - [macOS (Homebrew)](#macos-homebrew)
   - [Windows](#windows)
   - [Creating a Database and User](#creating-a-database-and-user)
4. [Setting Up the Python Environment](#setting-up-the-python-environment)
   - [Virtual Environment](#setting-up-the-python-environment)
5. [Choosing a Web Framework](#choosing-a-web-framework)
   - [Flask (Lightweight)](#flask)
   - [FastAPI (Modern, Async)](#fastapi)
   - [Django (Batteries Included)](#django)
6. [Database Drivers and Adapters](#database-drivers-and-adapters)
   - [psycopg2](#psycopg2)
   - [psycopg2-binary](#psycopg2-binary)
   - [asyncpg](#asyncpg)
   - [SQLAlchemy (ORM)](#sqlalchemy-orm)
7. [Building a Minimal Application](#building-a-minimal-application)
   - [Example 1: Flask + psycopg2](#example-1-flask--psycopg2)
   - [Example 2: FastAPI + asyncpg](#example-2-fastapi--asyncpg)
   - [Example 3: Django + PostgreSQL](#example-3-django--postgresql)
8. [Using an ORM (SQLAlchemy)](#using-an-orm-sqlalchemy)
   - [Integrating SQLAlchemy with Flask](#integrating-sqlalchemy-with-flask)
   - [Integrating SQLAlchemy with FastAPI](#integrating-sqlalchemy-with-fastapi)
9. [Configuration Management](#configuration-management)
   - [Environment Variables](#environment-variables)
   - [Config Files](#config-files)
10. [Database Migrations](#database-migrations)
    - [Alembic (for SQLAlchemy)](#alembic-for-sqlalchemy)
    - [Django Migrations](#django-migrations)
11. [Testing](#testing)
    - [Unit Tests with a Test Database](#testing)
12. [Deployment Considerations](#deployment-considerations)
    - [Production Servers](#production-servers)
    - [Reverse Proxy with Nginx](#reverse-proxy-with-nginx)
    - [Security Hardening](#security-hardening)
13. [Common Pitfalls and Troubleshooting](#common-pitfalls-and-troubleshooting)
14. [Additional Important Details](#additional-important-details)
    - [Connection Pooling](#connection-pooling)
    - [Preventing SQL Injection](#preventing-sql-injection)
    - [Performance Tips](#performance-tips)
    - [Logging and Monitoring](#logging-and-monitoring)
15. [Conclusion](#conclusion)

---

## Overview

You want to create a Python web server that stores and retrieves data from a PostgreSQL database. PostgreSQL is a powerful, open-source relational database system. Python provides many frameworks to build web applications, and PostgreSQL can be accessed via various database drivers or ORMs.

This guide will help you:
- Install and configure PostgreSQL.
- Set up a Python development environment.
- Choose a web framework and database access method.
- Build a working application.
- Deploy it securely.

We'll cover both synchronous and asynchronous approaches, as well as raw SQL and ORM usage.

---

## Prerequisites

Before starting, ensure you have:
- **Python 3.8+** installed. Check with:
  ```bash
  python --version
  ```
  or `python3 --version` on Linux/macOS.
- **pip** (Python package installer) – usually comes with Python.
- **Basic command-line knowledge**.
- **Administrator/sudo access** to install system packages (PostgreSQL).

---

## Installing PostgreSQL

PostgreSQL must be installed and running as a service. Follow the instructions for your operating system.

### Ubuntu/Debian
```bash
# Update package list
sudo apt update

# Install PostgreSQL and contrib extensions (useful for extra features)
sudo apt install postgresql postgresql-contrib

# Start the service (usually starts automatically)
sudo systemctl start postgresql

# Enable it to start on boot
sudo systemctl enable postgresql
```
Check status: `sudo systemctl status postgresql`.

### macOS (Homebrew)
```bash
# Install PostgreSQL
brew install postgresql

# Start the service (and set to auto-start)
brew services start postgresql
```

### Windows
1. Download the installer from [postgresql.org/download/windows](https://www.postgresql.org/download/windows/).
2. Run the installer, choose components (server, pgAdmin, command line tools).
3. Set a password for the `postgres` superuser during installation.
4. After installation, PostgreSQL runs as a Windows service.

### Creating a Database and User
It's best practice not to use the default `postgres` superuser for your application. Create a dedicated database and user.

Access the PostgreSQL shell (as the `postgres` OS user on Linux/macOS or via `psql` on Windows):
```bash
sudo -u postgres psql
```
Or on Windows: `psql -U postgres` (enter password).

Inside `psql`, run:
```sql
-- Create a new user with a password
CREATE USER myappuser WITH PASSWORD 'strongpassword';

-- Create a new database owned by that user
CREATE DATABASE myappdb OWNER myappuser;

-- Grant all privileges on the database (optional but explicit)
GRANT ALL PRIVILEGES ON DATABASE myappdb TO myappuser;

-- Exit
\q
```

**Note:** PostgreSQL authentication is configured in `pg_hba.conf`. By default, local connections may use `peer` or `md5` authentication. If you're connecting via TCP/IP with password, ensure `md5` or `scram-sha-256` is set. For development, you can modify `pg_hba.conf` (usually located in `/etc/postgresql/<version>/main/` on Linux) to allow password authentication from localhost, then reload:
```bash
sudo systemctl reload postgresql
```

---

## Setting Up the Python Environment

Always use a virtual environment to isolate project dependencies.

```bash
# Create project directory
mkdir mywebapp
cd mywebapp

# Create virtual environment
python -m venv venv

# Activate it
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

Your terminal prompt should now show `(venv)`.

---

## Choosing a Web Framework

Three popular options:

| Framework | Style               | Async Support | Learning Curve | Use Case                          |
|-----------|---------------------|---------------|----------------|-----------------------------------|
| **Flask** | Micro-framework     | No (can use Quart) | Low        | Small to medium apps, quick prototyping |
| **FastAPI** | Modern, API-first | Yes (ASGI)    | Medium         | High-performance APIs, async tasks |
| **Django** | Full-stack          | Limited       | Higher         | Large applications, built-in admin, ORM |

Choose based on your project needs. For this guide, we'll show examples for all three.

Install the framework (inside your activated virtual environment):

### Flask
```bash
pip install flask
```

### FastAPI
```bash
pip install fastapi uvicorn
```
`uvicorn` is an ASGI server for running FastAPI apps.

### Django
```bash
pip install django
```

---

## Database Drivers and Adapters

To connect Python to PostgreSQL, you need a driver. Common choices:

### psycopg2
The most popular PostgreSQL adapter for Python. It's a C extension, so it requires compilation or pre-built binaries.

```bash
pip install psycopg2
```
If you have build issues, use the binary version (below).

### psycopg2-binary
Pre-compiled wheels for most platforms; easiest for development.

```bash
pip install psycopg2-binary
```

**Note:** For production, it's recommended to use `psycopg2` (not binary) to avoid potential issues, but binary is fine for most cases.

### asyncpg
A fast, asynchronous PostgreSQL driver (used with async frameworks like FastAPI).

```bash
pip install asyncpg
```

### SQLAlchemy (ORM)
SQLAlchemy is an Object Relational Mapper that works with psycopg2 (sync) or asyncpg (async). It allows you to define database tables as Python classes and write queries in Python.

```bash
pip install sqlalchemy psycopg2-binary   # sync
# or
pip install sqlalchemy asyncpg            # async
```

---

## Building a Minimal Application

We'll create simple examples that connect to PostgreSQL and perform a query.

### Example 1: Flask + psycopg2

```python
# app.py
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

# Database configuration (hardcoded for simplicity; better use env vars)
DB_CONFIG = {
    "host": "localhost",
    "database": "myappdb",
    "user": "myappuser",
    "password": "strongpassword"
}

def get_db_connection():
    """Create and return a new database connection."""
    conn = psycopg2.connect(**DB_CONFIG)
    return conn

@app.route("/")
def hello():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT 'Hello, PostgreSQL!' AS message")
    result = cur.fetchone()
    cur.close()
    conn.close()
    return jsonify({"message": result[0]})

@app.route("/users")
def list_users():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    # Convert rows to list of dicts
    users = [{"id": r[0], "name": r[1]} for r in rows]
    return jsonify(users)

if __name__ == "__main__":
    app.run(debug=True)
```

**Run:** `python app.py` and visit `http://127.0.0.1:5000/`.

### Example 2: FastAPI + asyncpg

```python
# main.py
import asyncpg
from fastapi import FastAPI

app = FastAPI()

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "database": "myappdb",
    "user": "myappuser",
    "password": "strongpassword"
}

async def get_db_connection():
    return await asyncpg.connect(**DB_CONFIG)

@app.on_event("startup")
async def startup():
    # Create a connection pool (recommended for production)
    app.state.pool = await asyncpg.create_pool(**DB_CONFIG)

@app.on_event("shutdown")
async def shutdown():
    await app.state.pool.close()

@app.get("/")
async def hello():
    async with app.state.pool.acquire() as conn:
        result = await conn.fetchval("SELECT 'Hello, PostgreSQL!' AS message")
    return {"message": result}

@app.get("/users")
async def list_users():
    async with app.state.pool.acquire() as conn:
        rows = await conn.fetch("SELECT id, name FROM users")
    users = [dict(row) for row in rows]
    return users
```

**Run:** `uvicorn main:app --reload` and visit `http://127.0.0.1:8000/`.

### Example 3: Django + PostgreSQL

Django includes its own ORM and database configuration.

1. Create a Django project:
   ```bash
   django-admin startproject myproject
   cd myproject
   ```

2. Install PostgreSQL adapter:
   ```bash
   pip install psycopg2-binary
   ```

3. Edit `myproject/settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'myappdb',
           'USER': 'myappuser',
           'PASSWORD': 'strongpassword',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

4. Create an app and models:
   ```bash
   python manage.py startapp myapp
   ```

   In `myapp/models.py`:
   ```python
   from django.db import models

   class User(models.Model):
       name = models.CharField(max_length=100)
   ```

5. Run migrations to create tables:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Use Django's ORM in views or shell:
   ```python
   from myapp.models import User
   User.objects.create(name="Alice")
   users = User.objects.all()
   ```

Django handles database connections automatically.

---

## Using an ORM (SQLAlchemy)

SQLAlchemy provides a higher-level abstraction, making it easier to work with databases without writing raw SQL.

### Integrating SQLAlchemy with Flask

Install:
```bash
pip install flask sqlalchemy psycopg2-binary
```

```python
# app.py
from flask import Flask, jsonify
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

app = Flask(__name__)

# Database URL
DATABASE_URL = "postgresql+psycopg2://myappuser:strongpassword@localhost/myappdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# Define model
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)

# Create tables (if not exist)
Base.metadata.create_all(engine)

@app.route("/users")
def list_users():
    session = SessionLocal()
    users = session.query(User).all()
    session.close()
    return jsonify([{"id": u.id, "name": u.name} for u in users])
```

### Integrating SQLAlchemy with FastAPI

Use the async version with `asyncpg`:

```bash
pip install fastapi uvicorn sqlalchemy asyncpg
```

```python
# main.py
from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String, select

DATABASE_URL = "postgresql+asyncpg://myappuser:strongpassword@localhost/myappdb"

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("shutdown")
async def shutdown():
    await engine.dispose()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

@app.get("/users")
async def list_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return [{"id": u.id, "name": u.name} for u in users]
```

---

## Configuration Management

Hardcoding credentials is bad. Use environment variables or config files.

### Environment Variables

Create a `.env` file (install `python-dotenv`):
```bash
pip install python-dotenv
```

`.env`:
```
DB_HOST=localhost
DB_NAME=myappdb
DB_USER=myappuser
DB_PASSWORD=strongpassword
DB_PORT=5432
```

In your app:
```python
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT", 5432)
}
```

Never commit `.env` to version control; add it to `.gitignore`.

### Config Files

You can also use YAML, JSON, or Python config files. Example with `config.py`:
```python
# config.py
class Config:
    DB_HOST = "localhost"
    DB_NAME = "myappdb"
    DB_USER = "myappuser"
    DB_PASSWORD = "strongpassword"
    DB_PORT = 5432
```

Then import `Config` in your app. Use environment variables to override in production.

---

## Database Migrations

As your schema evolves, you need migrations to track changes.

### Alembic (for SQLAlchemy)

Install:
```bash
pip install alembic
```

Initialize:
```bash
alembic init alembic
```

Edit `alembic.ini` to set your database URL. Edit `alembic/env.py` to use your SQLAlchemy metadata.

Create a migration:
```bash
alembic revision --autogenerate -m "create users table"
```

Apply:
```bash
alembic upgrade head
```

### Django Migrations

Django has built-in migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Testing

Write unit tests using a separate test database to avoid polluting development data.

Example with `pytest` and Flask:
```bash
pip install pytest
```

```python
# test_app.py
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_hello(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Hello' in response.data
```

Use a test database by setting environment variables or using a separate config. For Django, set `DATABASES` in test settings.

---

## Deployment Considerations

### Production Servers

- **Flask**: Use Gunicorn (with multiple workers) or uWSGI.
  ```bash
  pip install gunicorn
  gunicorn -w 4 -b 0.0.0.0:8000 app:app
  ```
- **FastAPI**: Use Uvicorn with multiple workers (or Gunicorn + Uvicorn workers).
  ```bash
  uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
  ```
- **Django**: Use Gunicorn.
  ```bash
  pip install gunicorn
  gunicorn myproject.wsgi
  ```

### Reverse Proxy with Nginx

Place Nginx in front to handle static files, SSL, and load balancing. Example Nginx config:
```nginx
server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Security Hardening

- **Use environment variables** for secrets.
- **Set strong passwords** and restrict database access (firewall, listen only on localhost if possible).
- **Enable HTTPS** with Let's Encrypt.
- **Update dependencies** regularly.
- **Use parameterized queries** (never string concatenation) to prevent SQL injection.
- **Limit database user privileges** (only grant necessary permissions).
- **Use connection pooling** to avoid exhausting connections.

---

## Common Pitfalls and Troubleshooting

1. **Authentication failed**: Check `pg_hba.conf` and ensure password authentication is allowed for your connection method.
2. **Port not open**: Default PostgreSQL port is 5432; ensure firewall allows it (or use localhost).
3. **psycopg2 installation errors**: Use `psycopg2-binary` if you can't compile.
4. **Asyncpg connection issues**: Ensure you're using `await` properly and the event loop is running.
5. **Table not found**: Run migrations or `CREATE TABLE` statements.
6. **Connection leaks**: Always close connections or use context managers/pools.
7. **Django settings**: Double-check database configuration; default is SQLite.

---

## Additional Important Details

### Connection Pooling

For production, always use a connection pool to manage database connections efficiently.

- **psycopg2**: Use `psycopg2.pool.SimpleConnectionPool` or `ThreadedConnectionPool`.
- **asyncpg**: `asyncpg.create_pool()` (as shown).
- **SQLAlchemy**: `create_engine` includes pooling by default (QueuePool).
- **Django**: Built-in connection pooling via `CONN_MAX_AGE` setting.

### Preventing SQL Injection

Never build SQL strings with user input. Use parameterized queries:

```python
# Correct
cur.execute("SELECT * FROM users WHERE name = %s", (name,))

# Wrong
cur.execute(f"SELECT * FROM users WHERE name = '{name}'")
```

### Performance Tips

- Index frequently queried columns.
- Use `EXPLAIN` to analyze slow queries.
- Avoid N+1 query problems in ORMs (use `selectinload` or `joinedload` in SQLAlchemy).
- Paginate large result sets.
- Use async drivers for high concurrency.

### Logging and Monitoring

- Log database errors and slow queries.
- Use tools like `pg_stat_statements` to monitor query performance.
- Integrate with logging frameworks (Python's `logging`, Sentry, etc.).

---

## Conclusion

You now have a complete roadmap for building a Python web application with PostgreSQL. From installation to deployment, you've learned:

- How to install and configure PostgreSQL.
- How to set up a Python virtual environment.
- How to choose and install a web framework (Flask, FastAPI, Django).
- How to connect to PostgreSQL using raw drivers (psycopg2, asyncpg) or ORMs (SQLAlchemy).
- How to structure your code, manage configuration, and handle migrations.
- How to test and deploy your app securely.

The next step is to apply these principles to your specific project. Happy coding!
