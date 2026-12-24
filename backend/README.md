---
title: Backend Development - Index
---

# Backend Development

API contracts, caching, databases, Django and Flask reference material. See [operations](../operations/README.md) for deployment and release verification.

[Library index](../README.md)

| What you want to do | Guide |
| --- | --- |
| Choose an API style, then design endpoints, errors and pagination | [REST, GraphQL, and gRPC](apis/rest-graphql-and-grpc.md), [HTTP API design checklist](apis/http-api-design-checklist.md) |
| Pick a database, tune queries and change schemas safely | [Database choice](databases/database-choice-for-django.md), [SQL indexing and migrations](databases/sql-indexing-and-migrations-cheat-sheet.md) |
| Test a Django or Flask application | [Testing Django and Flask with pytest](testing/testing-django-and-flask-with-pytest.md) |
| Handle traffic, queues and caching | [Django traffic spikes](django/django-orm-traffic-spikes-and-request-queuing.md), [Django caching](caching/django-caching.md) |
| Secure sessions, permissions, hosts and certificates | [Security](security/README.md) |
| Host an app, run it in containers and watch it | [Operations](../operations/README.md), [Docker and Compose](../operations/deployment/docker-and-compose-essentials.md), [Logging and monitoring](../operations/server-administration/logging-and-monitoring-basics.md) |
| Protect secrets and data | [Secrets management](../operations/server-administration/secrets-management.md), [Backup strategy and restore](../operations/server-administration/backup-strategy-and-restore.md) |

Frameworks, databases, deployment, security, and saved Nginx references. Migration references listed here have been retained without inspection or edits.

- [Nginx](../operations/nginx/README.md)

- [Testing Django and Flask with pytest](testing/testing-django-and-flask-with-pytest.md)
- [Django - ORM, Traffic Spikes, and Request Queuing](django/django-orm-traffic-spikes-and-request-queuing.md)
- [Django - Web Server and Complex Logic](django/django-web-server-and-complex-logic.md)

## APIs

- [HTTP API design checklist](apis/http-api-design-checklist.md)
- [REST, GraphQL, and gRPC](apis/rest-graphql-and-grpc.md)

## Caching

- [Django Caching](caching/django-caching.md)
- [Memcached - Installation and Operation](caching/memcached-installation-and-operation.md)

## Databases

- [Database Choice for Django](databases/database-choice-for-django.md)
- [Locally Hosted Database Platforms](databases/locally-hosted-database-platforms.md)
- [PostgreSQL 18 on Ubuntu - Setup and Operations](databases/postgresql-18-on-ubuntu-setup-and-operations.md)
- [PostgreSQL on Windows 7](databases/postgresql-on-windows-7.md)
- [Python Web Server with PostgreSQL](databases/python-web-server-with-postgresql.md)
- [SQL indexing and migrations cheat sheet](databases/sql-indexing-and-migrations-cheat-sheet.md)
- [SQLite - Concurrency, WAL, JSON, and EMR](databases/sqlite-concurrency-wal-json-and-emr.md)

## Deployment

- [Docker and Compose essentials](../operations/deployment/docker-and-compose-essentials.md)
- [Logging and monitoring basics](../operations/server-administration/logging-and-monitoring-basics.md)
- [Flask - Linux Binary and Debian Package](../operations/deployment/flask-linux-binary-and-debian-package.md)
- [Flask - Windows Executable and Auto-Start](../operations/deployment/flask-windows-executable-and-auto-start.md)

## Flask

- [Five Flask Projects for Chief Residents](flask/five-flask-projects-for-chief-residents.md)
- [Offline Android Quiz from Flask on Windows](flask/offline-android-quiz-from-flask-on-windows.md)
- [Self-Hosting a Flask Web App](flask/self-hosting-a-flask-web-app.md)

## Hosting / PythonAnywhere

- [PythonAnywhere - Rules and Compliance](../operations/hosting-providers/pythonanywhere/rules-and-compliance.md)
- [PythonAnywhere - Terms and Account Deletion](../operations/hosting-providers/pythonanywhere/terms-and-account-deletion.md)

## Security

- [Self-Signed Certificates](security/self-signed-certificates.md)
- [Web Security - Django Hosts, CSRF, and SPA Cookies](security/web-security-django-hosts-csrf-and-spa-cookies.md)

## Extracted production patterns

- [Operations guides](../operations/README.md)
- [APIs - Versioned Writes and Uncertain Outcomes](../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes)
- [Django and Vue - Portable Runtime and Hosting](../operations/deployment/django-and-vue-portable-runtime-and-hosting.md)
- [Sessions, Permissions, and Private Storage](security/sessions-permissions-and-private-storage.md)

## Related topics

- [APIs](apis/README.md)
- [Caching](caching/README.md)
- [Databases](databases/README.md)
- [Flask](flask/README.md)
- [Security](security/README.md)

## All files in this folder

- 📁 [APIs](apis/README.md) (3 files)
- 📁 [Caching](caching/README.md) (2 files)
- 📁 [Databases](databases/README.md) (7 files)
- 📁 [Django](django/README.md) (2 files)
- 📁 [Flask](flask/README.md) (3 files)
- 📁 [Security](security/README.md) (3 files)
- 📁 [Testing](testing/README.md) (1 file)
