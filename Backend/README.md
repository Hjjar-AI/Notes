---
title: Backend Development - Index
---

# Backend Development

API contracts, caching, databases, Django and Flask reference material. See [operations](../Operations/README.md) for deployment and release verification.

[Library index](../README.md)

| What you want to do | Guide |
| --- | --- |
| Choose an API style, then design endpoints, errors and pagination | [REST, GraphQL, and gRPC](APIs/REST%2C%20GraphQL%2C%20and%20gRPC.md), [HTTP API design checklist](APIs/http-api-design-checklist.md) |
| Pick a database, tune queries and change schemas safely | [Database choice](Databases/Database%20Choice%20for%20Django.md), [SQL indexing and migrations](Databases/sql-indexing-and-migrations-cheat-sheet.md) |
| Test a Django or Flask application | [Testing Django and Flask with pytest](testing-django-and-flask-with-pytest.md) |
| Handle traffic, queues and caching | [Django traffic spikes](Django%20-%20ORM%2C%20Traffic%20Spikes%2C%20and%20Request%20Queuing.md), [Django caching](Caching/Django%20Caching.md) |
| Secure sessions, permissions, hosts and certificates | [Security](Security/README.md) |
| Host an app, run it in containers and watch it | [Operations](../Operations/README.md), [Docker and Compose](../Operations/docker-and-compose-essentials.md), [Logging and monitoring](../Operations/logging-and-monitoring-basics.md) |
| Protect secrets and data | [Secrets management](../Operations/secrets-management.md), [Backup strategy and restore](../Operations/backup-strategy-and-restore.md) |

Frameworks, databases, deployment, security, and saved Nginx references. Migration references listed here have been retained without inspection or edits.

- [Nginx](../Operations/Nginx/README.md)

- [Testing Django and Flask with pytest](testing-django-and-flask-with-pytest.md)
- [Django - ORM, Traffic Spikes, and Request Queuing](Django%20-%20ORM%2C%20Traffic%20Spikes%2C%20and%20Request%20Queuing.md)
- [Django - Web Server and Complex Logic](Django%20-%20Web%20Server%20and%20Complex%20Logic.md)

## APIs

- [HTTP API design checklist](APIs/http-api-design-checklist.md)
- [REST, GraphQL, and gRPC](APIs/REST%2C%20GraphQL%2C%20and%20gRPC.md)

## Caching

- [Django Caching](Caching/Django%20Caching.md)
- [Memcached - Installation and Operation](Caching/Memcached%20-%20Installation%20and%20Operation.md)

## Databases

- [Database Choice for Django](Databases/Database%20Choice%20for%20Django.md)
- [Locally Hosted Database Platforms](Databases/Locally%20Hosted%20Database%20Platforms.md)
- [PostgreSQL 18 on Ubuntu - Setup and Operations](Databases/PostgreSQL%2018%20on%20Ubuntu%20-%20Setup%20and%20Operations.md)
- [PostgreSQL on Windows 7](Databases/PostgreSQL%20on%20Windows%207.md)
- [Python Web Server with PostgreSQL](Databases/Python%20Web%20Server%20with%20PostgreSQL.md)
- [SQL indexing and migrations cheat sheet](Databases/sql-indexing-and-migrations-cheat-sheet.md)
- [SQLite - Concurrency, WAL, JSON, and EMR](Databases/SQLite%20-%20Concurrency%2C%20WAL%2C%20JSON%2C%20and%20EMR.md)

## Deployment

- [Docker and Compose essentials](../Operations/docker-and-compose-essentials.md)
- [Logging and monitoring basics](../Operations/logging-and-monitoring-basics.md)
- [Flask - Linux Binary and Debian Package](../Operations/Deployment%20Notes/Flask%20-%20Linux%20Binary%20and%20Debian%20Package.md)
- [Flask - Windows Executable and Auto-Start](../Operations/Deployment%20Notes/Flask%20-%20Windows%20Executable%20and%20Auto-Start.md)

## Flask

- [Five Flask Projects for Chief Residents](Flask/Five%20Flask%20Projects%20for%20Chief%20Residents.md)
- [Offline Android Quiz from Flask on Windows](Flask/Offline%20Android%20Quiz%20from%20Flask%20on%20Windows.md)
- [Self-Hosting a Flask Web App](Flask/Self-Hosting%20a%20Flask%20Web%20App.md)

## Hosting / PythonAnywhere

- [PythonAnywhere - Rules and Compliance](../Operations/Hosting%20References/PythonAnywhere/Rules%20and%20Compliance.md)
- [PythonAnywhere - Terms and Account Deletion](../Operations/Hosting%20References/PythonAnywhere/Terms%20and%20Account%20Deletion.md)

## Security

- [Self-Signed Certificates](Security/Self-Signed%20Certificates.md)
- [Web Security - Django Hosts, CSRF, and SPA Cookies](Security/Web%20Security%20-%20Django%20Hosts%2C%20CSRF%2C%20and%20SPA%20Cookies.md)

## Extracted production patterns

- [Operations guides](../Operations/README.md)
- [APIs - Versioned Writes and Uncertain Outcomes](../Verification%20and%20Recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes)
- [Django and Vue - Portable Runtime and Hosting](../Operations/Deployment%20Notes/Django%20and%20Vue%20-%20Portable%20Runtime%20and%20Hosting.md)
- [Sessions, Permissions, and Private Storage](Security/Sessions%20Permissions%20and%20Private%20Storage.md)

## Related topics

- [APIs](APIs/README.md)
- [Caching](Caching/README.md)
- [Databases](Databases/README.md)
- [Flask](Flask/README.md)
- [Security](Security/README.md)
