---
title: PostgreSQL 18 on Ubuntu - Setup and Operations
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:27:38Z
---

# PostgreSQL 18 on Ubuntu - Setup and Operations

A compact record of the saved setup procedure. The commands below have not been executed in this workspace.

## Accounts and project database

Set separate passwords for the Linux `postgres` system user and PostgreSQL's internal admin role. The source describes the default admin as unrestricted; use a dedicated application role for daily work.

```bash
sudo passwd postgres
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'your_secure_admin_password';"
sudo -u postgres psql
```

Inside psql, replace the application placeholders:

```sql
CREATE USER my_app_user WITH PASSWORD 'my_strong_password';
CREATE DATABASE my_app_db OWNER my_app_user;
GRANT ALL PRIVILEGES ON DATABASE my_app_db TO my_app_user;
\q
```

## Local connection

```bash
psql -U my_app_user -d my_app_db -h 127.0.0.1 -W
```

Enter `my_strong_password`; the expected prompt is `my_app_db=>`. Use `\q` to exit.

## Optional remote access

Skip this when the backend or pgAdmin runs on the same machine. For another device/server, the source configures binding, authentication, firewall, and service restart:

1. Open `postgresql.conf`; uncomment `listen_addresses`. The saved example binds all interfaces; a specific local IP is its alternative.

```bash
sudo nano /etc/postgresql/18/main/postgresql.conf
```

```ini
listen_addresses = '*'
```

2. Edit `pg_hba.conf` and append an allowed network entry. The source mentions LAN `192.168.1.0/24`; its example below allows any IP for development and is explicitly not recommended for production.

```bash
sudo nano /etc/postgresql/18/main/pg_hba.conf
```

```text
# TYPE  DATABASE        USER            ADDRESS                 METHOD
host    my_app_db       my_app_user     0.0.0.0/0               scram-sha-256
```

Save Nano edits with **Ctrl+O → Enter → Ctrl+X**. If UFW is enabled, allow PostgreSQL's port; restart after changes.

```bash
sudo ufw allow 5432/tcp
sudo systemctl restart postgresql
```

## pgAdmin 4

Open pgAdmin from Ubuntu's application menu: **Servers → Register → Server**, set a name such as **My Local Dev DB** in General, enter Connection parameters, then Save.

| Field | Local | Remote |
|---|---|---|
| Host | `127.0.0.1` | Server's LAN IP, e.g. `192.168.1.50` |
| Port | `5432` | `5432` |
| Maintenance database | `my_app_db` | `my_app_db` |
| Username | `my_app_user` | `my_app_user` |
| Password | `my_strong_password` | `my_strong_password` |

## Service, backup, and restore

```bash
sudo systemctl status postgresql
sudo systemctl stop postgresql
sudo systemctl start postgresql
pg_dump -U my_app_user -h 127.0.0.1 my_app_db > my_app_backup.sql
psql -U my_app_user -h 127.0.0.1 my_app_db < my_app_backup.sql
```

Possible next reference: application connection examples for Node.js/Express, Python/Django/FastAPI, or PHP.
