# New Linux server checklist

An ordered build for a small server that hosts a Python web application. Each phase links to the guide with the detail. Keep a record of the commands you ran, so the build can be repeated. The matching list of hardening controls is in the [server hardening checklist](server-hardening-checklist.md).

| Phase | Outcome |
| --- | --- |
| [1. Base system](#1-base-system) | Updated system, correct time, named host |
| [2. Users and SSH](#2-users-and-ssh) | Key-only access with an administrator account |
| [3. Firewall](#3-firewall) | Only SSH, HTTP and HTTPS reachable |
| [4. Runtime and application](#4-runtime-and-application) | The app runs as a service under its own user |
| [5. Database](#5-database) | Local database with a limited account |
| [6. Reverse proxy and TLS](#6-reverse-proxy-and-tls) | HTTPS in front of the app |
| [7. Logging and monitoring](#7-logging-and-monitoring) | Logs rotated, health checked |
| [8. Backups](#8-backups) | Automated, restored once |
| [9. Handover](#9-handover) | Written runbook |

## 1. Base system

```bash
sudo apt update && sudo apt upgrade
sudo timedatectl set-timezone Etc/UTC       # or your zone: timedatectl list-timezones
sudo hostnamectl set-hostname app01
timedatectl status
sudo apt install unattended-upgrades
```

Choose a supported distribution release. Servers normally keep UTC time, which avoids daylight-saving confusion in logs.

## 2. Users and SSH

```bash
sudo adduser deploy
sudo usermod -aG sudo deploy
# from your own computer:
ssh-copy-id -i ~/.ssh/id_ed25519.pub deploy@SERVER
```

In a second terminal confirm `ssh deploy@SERVER` works with the key, then disable root and password login as listed in the [SSH section of the hardening checklist](server-hardening-checklist.md#ssh). Details: [SSH on Ubuntu](../../systems/linux/ssh-on-ubuntu.md).

## 3. Firewall

Allow SSH first, then enable: [Firewall basics with ufw](../../systems/linux/firewall-basics-with-ufw.md#safe-first-time-setup).

```bash
sudo ufw default deny incoming
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

## 4. Runtime and application

```bash
sudo apt install python3-venv git
sudo useradd --system --home /opt/myapp --shell /usr/sbin/nologin myapp
sudo mkdir -p /opt/myapp && sudo chown deploy:myapp /opt/myapp
cd /opt/myapp
git clone https://github.com/OWNER/REPO.git .      # your repository
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

- Put settings and secrets in `/etc/myapp/env`, readable by the service only: [Secrets management](secrets-management.md#servers).
- Create the service unit and start it: [systemd services and timers](../../systems/linux/systemd-services-and-timers.md#write-a-service).
- Plan how updates are deployed and verified: [Host and update a web app](../deployment/host-and-update-python-web-app.md) and [Release bundle verification](../deployment/verify-release-bundles.md).
- Run `python manage.py check --deploy` for Django before going live, and fix what it reports.

## 5. Database

Install and configure PostgreSQL, create an application role with only the privileges it needs, and keep it on localhost: [PostgreSQL 18 on Ubuntu](../../backend/databases/postgresql-18-on-ubuntu-setup-and-operations.md) and [PostgreSQL setup and restore](../data-and-reliability/postgresql-setup-and-restore.md). Choosing an engine: [Database choice for Django](../../backend/databases/database-choice-for-django.md). If you are starting from SQLite, see [SQLite to a server database](../data-and-reliability/sqlite-to-server-database.md).

## 6. Reverse proxy and TLS

Install Nginx, proxy to the application on `127.0.0.1`, serve static files directly and enable HTTPS: [Nginx reverse proxy](../nginx/nginx-reverse-proxy-practical-guide.md), [HTTPS servers](../nginx/nginx-essentials.md#https). Point DNS at the server first and test with `curl --resolve`; see [DNS basics](../../networking/dns-basics-and-troubleshooting.md#moving-a-site-safely).

```bash
sudo nginx -t && sudo systemctl reload nginx
curl -I https://app.example.com/
```

## 7. Logging and monitoring

Configure application logging, log rotation, a health endpoint and an external uptime check: [Logging and monitoring basics](logging-and-monitoring-basics.md). Add alerts for disk space, certificate expiry and failed backups.

## 8. Backups

Schedule database and file backups, copy them off the machine, and **perform a restore on a different machine or database**: [Backup strategy and restore rehearsal](backup-strategy-and-restore.md).

## 9. Handover

Write a short runbook that answers:

- How do I log in, and who has access?
- Where are the code, configuration, secrets and data?
- How do I deploy, roll back and restart?
- How do I check health, and where are the logs?
- How do I restore from backup, and when was it last tested?
- Who do I call, and what are the renewal dates for domains and certificates?

Keep exact commands and real values with the adopting project, not in shared guides. [Operations index](../README.md)
