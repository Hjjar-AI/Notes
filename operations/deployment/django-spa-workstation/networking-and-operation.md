# Networking and daily operation

[Django and SPA deployment on a workstation](README.md)

## 7. Networking and port forwarding

### 7.1 Local firewall

If the deployment uses a firewall, open the TLS port:

```bash
# Debian/Ubuntu (ufw)
sudo ufw allow 5443/tcp

# Fedora
sudo firewall-cmd --add-port=5443/tcp --permanent
sudo firewall-cmd --reload
```

### 7.2 Router port forwarding

For public-internet access, forward on the router:

| External | Internal | Result |
|---|---|---|
| 443 | 5443 | Public URL: `https://<public-ip>/` — clean, no port suffix |
| 5443 | 5443 | Public URL: `https://<public-ip>:5443/` — port visible |

The first is preferable because it uses the standard HTTPS port.

Do **not** forward port 80 unless you run an HTTP → HTTPS redirect. A
bare-HTTP client hitting a closed port 80 gets a timeout, which is a
worse experience than a redirect.

### 7.3 Testing the network path

From the server machine, in order:

```bash
# 1. Direct via unix socket (bypasses nginx)
curl -sf --unix-socket /path/to/socket http://x/api/health/ ; echo

# 2. Via nginx on loopback (bypasses network)
curl -kI https://127.0.0.1:5443/api/health/

# 3. From another machine on the LAN — replace with the server's LAN IP
curl -kI https://192.168.1.42:5443/api/health/

# 4. From the public internet — replace with the public IP
curl -kI https://203.0.113.42:5443/api/health/
```

| Step fails at | Diagnosis |
|---|---|
| 1 | gunicorn or the application itself |
| 2 | nginx config or cert |
| 3 | Local firewall |
| 4 | Router port-forwarding |

## 8. Daily operation

### 8.1 Production-style start

```bash
~/bin/<app>-start.sh
# or click the app-menu icon
```

Stop with Ctrl-C or by closing the terminal window. Expected output on
shutdown:

```
Shutting down…
Stopped.
```

### 8.2 Development-style start

For backend iteration with auto-reload:

```bash
cd <project-root>/backend
<venv>/bin/python manage.py runserver 0.0.0.0:5004
```

This reads `backend/.env` with `DEBUG=True`. Static files are served by
`runserver`, so `collectstatic` is not required for this path.

Both can run simultaneously — the ports do not conflict. Useful for
testing the production path (via the launcher) while iterating on
backend code (via `runserver`).

### 8.3 What requires a restart vs a rebuild

| Change | Action |
|---|---|
| Backend Python code | Restart the launcher (gunicorn workers do not auto-reload) |
| Frontend source | `<package-manager> build`, then restart the launcher |
| Django settings | Restart the launcher |
| `.env` file | Restart the launcher |
| Static assets from a new dependency | `collectstatic`, then restart |
| Database schema (new migration) | `migrate`, then restart |
| nginx config in the launcher script | Restart (config is regenerated on start) |

### 8.4 Viewing logs

The launcher prints gunicorn's access and error logs to the terminal.
nginx logs to files:

```bash
tail -f ~/.config/<app>/run/nginx-error.log
tail -f ~/.config/<app>/run/nginx-access.log
```

For a `systemd --user` deployment:

```bash
journalctl --user -u <app> -f
```

### 8.5 Backing up

For SQLite databases, copying the file is sufficient for a stopped
process. For a running process, use the application's built-in backup
mechanism or `sqlite3 <db> ".backup <dest>"`.

For a full backup:

```bash
cp <project-root>/backend/data/<db>.db "<backup-dir>/<db>-$(date +%F).db"
```

Store backups outside the project tree — ideally on a different
physical device — since a project-local backup is lost with the
project.

## Appendix D — Quick reference: file locations

| Item | Default location |
|---|---|
| nginx config (generated) | `~/.config/<app>/nginx.conf` |
| nginx logs | `~/.config/<app>/run/nginx-{error,access}.log` |
| gunicorn socket | `~/.config/<app>/run/app.sock` |
| TLS cert | `<project>/backend/cert/<app>/<app>.pem` |
| TLS key | `<project>/backend/cert/<app>/<app>.key` |
| Project environment | `<project>/backend/.env` |
| Production environment | Determined by deployment (systemd env file, launcher exports) |
| Static files | `<project>/backend/staticfiles/` |
| Media files | `<project>/backend/media/` |
| SPA build | `<project>/frontend/dist/` |
| Database | `<project>/backend/data/<db>` |

## Appendix E — Quick reference: commands

```bash
# Start production-style
~/bin/<app>-start.sh

# Start development-style
cd <project>/backend && <venv>/bin/python manage.py runserver 0.0.0.0:5004

# Rebuild frontend
cd <project>/frontend && <pkg> build

# Re-collect static
cd <project>/backend && <venv>/bin/python manage.py collectstatic --noinput

# Force clean static
<venv>/bin/python manage.py collectstatic --noinput --clear

# Run migrations
<venv>/bin/python manage.py migrate

# Health check via nginx
curl -kI https://127.0.0.1:5443/api/health/

# Health check via unix socket
curl -sf --unix-socket ~/.config/<app>/run/app.sock http://x/api/health/

# Regenerate self-signed cert
openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \
    -keyout <cert>.key -out <cert>.pem \
    -subj "/CN=<ip>" -addext "subjectAltName=IP:<ip>"

# Tail nginx logs
tail -f ~/.config/<app>/run/nginx-error.log

# Stop everything
Ctrl-C in the launcher terminal
```

## Appendix F — Deployment checklist

Use this before first launch:

- [ ] Python venv created and dependencies installed (`gunicorn` included)
- [ ] `SECURE_PROXY_SSL_HEADER` added to `settings.py`
- [ ] `CSRF_TRUSTED_ORIGINS` includes every scheme://host[:port] clients will use
- [ ] `ALLOWED_HOSTS` contains all hostnames and IPs
- [ ] `.env` (dev) and production environment separated
- [ ] Frontend built (`frontend/dist/index.html` exists)
- [ ] `collectstatic` run without unresolved conflicts
- [ ] Database migrated
- [ ] TLS cert generated, with `subjectAltName` for the access IP
- [ ] `cert/` added to `.gitignore`
- [ ] Launcher script copied and paths verified
- [ ] Local firewall allows the TLS port
- [ ] Router forwards the external port (if public access required)
- [ ] Health check passes through nginx
- [ ] Browser can reach the app and log in
- [ ] Desktop launcher installed and tested

Save this as `docs/deployment.md` in the project, or as a standalone note. The two appendices (A and B) are what you copy-paste and edit; the rest is context that saves you from re-deriving the same conclusions next time.



#
