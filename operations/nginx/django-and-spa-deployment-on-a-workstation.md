---
title: Django and SPA Deployment on a Workstation
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Django and SPA Deployment on a Workstation
## A Project-Agnostic Reference for User-Owned nginx + gunicorn + TLS

---

## Document purpose

This is a runbook for deploying a Django application (with an optional
pre-built single-page frontend) on a machine you control, **without
root, without systemd, and without a public domain name**. It covers:

- Architecture and threat model decisions
- One-time project preparation
- TLS certificate options and trade-offs
- A user-owned nginx + gunicorn launcher
- Desktop integration (app menu launchers)
- Networking and port forwarding
- Day-to-day operation
- A structured troubleshooting reference
- The security model behind self-signed certs

It is written to be re-applied to any similar project. Where a step is
Django-specific, it is marked. Where a step assumes a particular project
layout, the assumption is stated so it can be adapted.

---

## Table of contents

1. Concepts before commands
2. Prerequisites
3. One-time project preparation
4. TLS certificates: four options
5. The launcher script
6. Desktop integration
7. Networking and port forwarding
8. Daily operation
9. Troubleshooting reference
10. Security model reference
11. Appendices

---

# 1. Concepts before commands

## 1.1 The four layers

A request to a modern web application passes through four layers:

```
[ Browser ]
     │  TLS
     ▼
[ nginx ]          ← terminates TLS, serves static, reverse-proxies
     │  HTTP over unix socket (or localhost TCP)
     ▼
[ gunicorn ]       ← WSGI/ASGI server, spawns N workers
     │  in-process
     ▼
[ Django app ]     ← request handling, ORM
     │  SQL
     ▼
[ Database ]
```

Every layer does one job. Replacing any layer is a one-command change
because the interfaces between them are standardized (WSGI, HTTP, SQL).

## 1.2 Why not just `runserver`?

Django's development server is single-threaded, performs no request
buffering, has no static file story when `DEBUG=False`, and prints
verbose tracebacks that are inappropriate for a shared deployment. It
is not designed to be exposed on a network.

`gunicorn` is a production WSGI server: preforked workers, request
queuing, timeouts, graceful restart. `nginx` sits in front to handle
TLS termination, static file serving, connection buffering, and to
shield the WSGI server from slow clients.

## 1.3 Why not systemd?

Systemd is the standard way to run long-lived services on Linux. It
has three practical constraints for a workstation deployment:

1. It runs as root, so the service cannot easily live under a normal
   user's home directory.
2. It reads environment files as root and cannot be pointed at
   per-user paths without additional configuration.
3. If the project lives on removable media, systemd's boot-time
   startup races with the mount. The service often fails to start.

None of these are hard limits — the launcher approach in this document
sidesteps them by running as a normal user, from a manual trigger. If
you later want boot-time startup, convert the launcher to a `systemd
--user` unit (see Appendix C).

## 1.4 The two jobs of TLS

TLS does two things that are often conflated:

| Property | What it means | Provided by |
|---|---|---|
| **Encryption** | Passive observers cannot read the bytes on the wire | Any TLS cert, including self-signed |
| **Authentication** | The client can verify the server's identity | Only a cert that chains to a trusted root |

A self-signed certificate gives you encryption without authentication.
The browser shows "not secure" because it cannot verify identity, even
though it *can* encrypt.

**Practical implication:** With a self-signed cert, a passive attacker
on the wire (someone running `tcpdump` on a switch port) sees
ciphertext. An active attacker (someone who can ARP-spoof or
DNS-hijack the client) can terminate the TLS connection with their own
self-signed cert and the user will click through the warning, giving
the attacker everything. Self-signed TLS raises the bar from "any
passive observer" to "an attacker already positioned to intercept,"
which is a meaningful gap but not complete protection.

See Section 10 for the full threat model.

---

# 2. Prerequisites

## 2.1 Software

```bash
# Debian/Ubuntu
sudo apt install nginx openssl curl sqlite3

# Fedora
sudo dnf install nginx openssl curl sqlite

# Verify nginx has SSL support (some minimal packages don't)
nginx -V 2>&1 | tr ' ' '\n' | grep -E 'with-http_ssl_module|with-http_v2_module'
# Both lines must print.
```

If the second grep returns nothing, install the full `nginx` package
from your distro's main repository (not `nginx-light` or a minimal
variant).

You also need the following, which are typically project-provided:

- Python 3.10+ (or whatever the project requires)
- Node.js + a package manager if the frontend has a build step
- A working Python virtual environment with the project's dependencies
- The project's dependencies installed, including `gunicorn`

## 2.2 Assumed project layout

This document assumes:

```
<project-root>/
├── backend/                 # Django project
│   ├── config/              # or <project>/ — the settings package
│   │   └── settings.py
│   ├── manage.py
│   ├── .env                 # development environment variables
│   ├── staticfiles/         # output of collectstatic
│   ├── media/               # user uploads
│   ├── data/                # SQLite database (if used)
│   └── cert/                # TLS certificates (this guide)
├── frontend/                # optional SPA
│   ├── dist/                # build output
│   └── package.json
└── venv/ or ~/Environments/<name>/   # Python virtualenv
```

If your layout differs, adjust the paths in Section 5. The launcher
script derives the project root from its own location; you can place
it anywhere within the project tree.

## 2.3 Port choices

Pick ports that will not conflict with anything else on the machine:

| Purpose | Default in this guide | Notes |
|---|---|---|
| Django dev server | 5004 | Only used during development |
| gunicorn | (unix socket) | No TCP port |
| nginx TLS | 5443 | Change if you have something on this port |
| nginx plain HTTP | *not used* | Avoid an HTTP listener; see §7 |

Check for conflicts:

```bash
ss -tlnp | grep -E ':(5004|5443)\b'
```

---

# 3. One-time project preparation

## 3.1 Virtualenv

Create a venv outside the project tree if the project lives on
removable media — shebangs in venv scripts are absolute paths, and if
the mount point changes, every installed console script breaks.

```bash
# Option A: inside the project (simplest; breaks if the mount point changes)
cd <project-root>/backend
python3 -m venv ../venv
../venv/bin/pip install --upgrade pip
../venv/bin/pip install -r requirements.txt

# Option B: outside the project (portable across mount-point changes)
python3 -m venv ~/Environments/<name>
~/Environments/<name>/bin/pip install --upgrade pip
~/Environments/<name>/bin/pip install -r <project-root>/backend/requirements.txt
```

Confirm `gunicorn` is installed either way:

```bash
<venv>/bin/gunicorn --version
```

If it isn't, install it explicitly (`pip install gunicorn`) — some
projects do not list it in `requirements.txt` because it is only
needed at deploy time.

## 3.2 `settings.py` changes

Add the following, ideally near your `CSRF_TRUSTED_ORIGINS` setting:

```python
# Tell Django to trust X-Forwarded-Proto from the reverse proxy.
# Without this, request.is_secure() returns False behind nginx even
# when the original request was HTTPS, because nginx forwards over a
# plaintext unix socket.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
```

Other settings that are usually correct but worth verifying:

- `ALLOWED_HOSTS` — must contain the hostname(s) and IP(s) clients use.
  With `DEBUG=True` and `ALLOWED_HOSTS=['*']`, anything is accepted.
  With `DEBUG=False`, `'*'` is refused by Django's own system check.
- `CSRF_TRUSTED_ORIGINS` — must contain every scheme://host[:port]
  that a client will POST from. This is the setting behind the most
  common deployment failure (`CSRF Failed: Origin checking failed`).
  See §9.
- `SESSION_COOKIE_SECURE` and `CSRF_COOKIE_SECURE` — typically
  `USE_HTTPS`-driven. With a self-signed cert behind nginx, they can
  stay `False` and still function; the browser will send the cookies
  over HTTPS regardless. Setting them to `True` is stricter and
  recommended once you have a real cert.
- `STATIC_ROOT` — the directory that `collectstatic` writes to. The
  launcher's nginx config points an `alias` at this path.

## 3.3 Environment separation

The right pattern for switching between dev and prod is to keep the
development `.env` file untouched and inject production variables from
outside the process. Django's `load_dotenv()` (with the default
`override=False`) prefers existing process environment variables over
`.env` entries.

**Development**: `backend/.env` has `DEBUG=True`, `ALLOWED_HOSTS=*`,
`USE_HTTPS=false`. Running `manage.py runserver` reads this file.

**Production**: a separate environment file — `/etc/<app>/env` under
systemd, or a shell `export` block in the launcher — supplies the
production values. `load_dotenv()` sees them already set and does not
override.

Example production environment:

<!-- snippet-check: skip -->
```bash
DEBUG=False
DJANGO_SECRET_KEY=<32-byte hex from: python -c "import secrets; print(secrets.token_hex(32))">
ALLOWED_HOSTS=203.0.113.42,localhost,127.0.0.1
CORS_ORIGINS=https://203.0.113.42,https://127.0.0.1:5443
USE_HTTPS=true
DATABASE=./data/questions.db
```

Store this file with mode `0600` and never commit it.

## 3.4 Build the frontend (if applicable)

```bash
cd <project-root>/frontend
<package-manager> install
<package-manager> build
```

Confirm the output exists:

```bash
ls <project-root>/frontend/dist/index.html
```

If the build fails, resolve it before proceeding. A missing
`dist/index.html` will cause the SPA route to return an error page.

## 3.5 Collect static files

For Django with `DEBUG=False`, `collectstatic` copies static assets
from every installed app into `STATIC_ROOT`:

```bash
cd <project-root>/backend
<venv>/bin/python manage.py collectstatic --noinput
```

Verify the output landed:

```bash
ls <project-root>/backend/staticfiles/admin/
```

### Static file conflicts

If the output says `N skipped due to conflict`, one or more destination
paths are shared between two apps in `INSTALLED_APPS`. Django keeps the
first file it finds and logs the rest.

To list the conflicting paths:

```bash
<venv>/bin/python manage.py collectstatic --noinput -v 2 2>&1 | grep -i "another file"
```

The fix depends on which app should win:

- **A third-party admin theme (Jazzmin, Grappelli, etc.) is being
  shadowed by `django.contrib.admin`** — move the theme's entry
  *above* `django.contrib.admin` in `INSTALLED_APPS`. This is the
  common case for `admin/js/popup_response.js` and `admin/js/cancel.js`.
- **Two of your own apps ship the same path** — rename one, or move
  the desired version into a project-level `STATICFILES_DIRS` directory
  that will be found first.

Verify which source won after the fix:

```bash
<venv>/bin/python manage.py findstatic admin/js/cancel.js --verbosity 2
```

The **first** path printed is the one collected.

### When to use `--clear`

`collectstatic` will not overwrite an existing file at a destination
path if it considers the sources unchanged. When you have changed which
app provides a file (e.g. reordered `INSTALLED_APPS`), force a clean
collection:

```bash
<venv>/bin/python manage.py collectstatic --noinput --clear
```

Use `--clear` sparingly — it wipes `staticfiles/` and re-copies
everything. Normal deployments do not need it.

## 3.6 Database migrations

If the database has not been initialized:

```bash
<venv>/bin/python manage.py migrate
```

If your project has an idempotent bootstrap command, use that instead:

```bash
<venv>/bin/python manage.py bootstrap
```

A common failure at this stage is `no such table: django_session` —
see §9.

---

# 4. TLS certificates: four options

Four options, in increasing order of security and setup cost.

## 4.1 Option A — Self-signed certificate

**Use when:** the app is reachable only from loopback or a trusted LAN,
and the browser warning is acceptable.

**Generate once:**

```bash
mkdir -p <project-root>/backend/cert/<name>
PUBLIC_IP="203.0.113.42"     # or your LAN IP if LAN-only

openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \
    -keyout <project-root>/backend/cert/<name>/<name>.key \
    -out    <project-root>/backend/cert/<name>/<name>.pem \
    -subj   "/CN=$PUBLIC_IP" \
    -addext "subjectAltName=IP:$PUBLIC_IP"

chmod 600 <project-root>/backend/cert/<name>/<name>.key
chmod 644 <project-root>/backend/cert/<name>/<name>.pem
```

**The `subjectAltName` extension is required.** Modern browsers ignore
the `CN` field for IP addresses; without a matching SAN entry, the
browser refuses the cert outright rather than offering "proceed anyway".

**Verify:**

```bash
openssl x509 -in <name>.pem -noout -text | grep -A1 "Subject Alternative"
# Expected: IP Address:203.0.113.42
```

**Browser behaviour:**

| Browser | Warning frequency | Can be made permanent? |
|---|---|---|
| Firefox | Once per (host, port) | Yes |
| Chrome / Edge / Brave | Every session | No, not for IPs |
| Safari | Every session | No |
| Mobile Chrome | Every session | No |

**Do not commit the private key.** Add `backend/cert/` to `.gitignore`.

## 4.2 Option B — Let's Encrypt with a dynamic hostname

**Use when:** you want zero browser warning and can accept external
dependencies.

Services like [sslip.io](https://sslip.io) map a hostname like
`203-0-113-42.sslip.io` to the IP `203.0.113.42`. Let's Encrypt can
then issue a real cert for that hostname, which browsers trust.

**What travels where:**

| Traffic | Destination | Retention |
|---|---|---|
| DNS lookup of the hostname | sslip.io (external) | Short, unspecified |
| HTTP-01 challenge from LE | Your server on port 80 | ~90 days of logs at LE |
| Certificate issuance record | Public CT logs | Permanent |
| Your application traffic | Only client ↔ your server | N/A |

**Prerequisites:** port 80 reachable from the public internet during
issuance and each renewal (every 60–90 days). Requires a stable public
IP — if the IP changes, the hostname stops resolving and renewal fails.

**Setup sketch:**

```bash
sudo apt install certbot
sudo certbot certonly --standalone -d 203-0-113-42.sslip.io
# Certs land in /etc/letsencrypt/live/...
```

Point nginx at `/etc/letsencrypt/live/<host>/fullchain.pem` and
`privkey.pem`. This requires the launcher to run with read access to
`/etc/letsencrypt/live/`, which typically means root or a group with
those permissions. Adjust the launcher accordingly.

## 4.3 Option C — Real domain + Let's Encrypt

**Use when:** you want zero warning, an IP-independent hostname, and
can spend ~$10/year.

Identical mechanics to Option B, but the hostname doesn't encode the
IP, so IP changes don't break the cert. Requires owning the domain.

## 4.4 Option D — Internal CA

**Use when:** you control all client machines and want full
independence from external services.

Generate a root CA, install it in every client's trust store once, and
issue leaf certs from it. No sslip.io, no Let's Encrypt, no CT log.

**Cost:** you become the CA. If the root private key leaks, every client
that trusted it is compromised. Rotating means redistributing a new root
to every machine.

## 4.5 Comparison

| | Self-signed | sslip.io + LE | Real domain + LE | Internal CA |
|---|---|---|---|---|
| Browser warning | Yes | No | No | No |
| External dependency | None | High | Medium | None |
| Requires port 80 open | No | Yes (renewal) | Yes (renewal) | No |
| Client machine setup | Click-through | None | None | Install root cert |
| Survives IP change | Yes (regenerate) | No | Yes | Yes |
| Setup effort | 5 minutes | 30 minutes | 30 minutes + purchase | Hours |
| Public-internet safe | Partial (see §10) | Yes | Yes | Yes |

**Recommendation by use case:**

- Loopback / trusted LAN only → **Option A**
- Public internet, casual/small scale → **Option B**
- Public internet, permanent → **Option C**
- Enterprise / air-gapped → **Option D**

---

# 5. The launcher script

## 5.1 Design

One shell script that:

1. Validates prerequisites (paths exist, cert exists, static collected,
   frontend built).
2. Generates the nginx config in the runtime directory.
3. Starts gunicorn in the background, bound to a unix socket.
4. Waits for gunicorn to become responsive.
5. Starts nginx in the foreground.
6. Traps `EXIT`/`INT`/`TERM` and kills both children cleanly.

Running both servers in one script means a single Ctrl-C stops
everything, and closing the terminal window does the same via the trap.
There is no daemonization, no PID file to go stale, no orphaned
workers.

## 5.2 Why user-owned nginx

nginx normally runs as root because it binds port 80/443 and writes to
`/var/log`, `/var/run`. Neither is required:

- **High ports** (≥1024) can be bound by any user. Use 5443 instead of
  443 and forward externally.
- **Logs, PID, temp dirs** can all be configured to live under
  `$HOME/.config/<app>/run/`. The `nginx.conf` in this guide does
  exactly that.

The trade-off: the machine's system `nginx.service` must be stopped or
configured not to bind the same port.

## 5.3 Why a unix socket for gunicorn

Two reasons:

1. **No TCP port consumed.** Nothing to collide with, nothing to
   firewall between nginx and gunicorn.
2. **Permissions.** The socket can be created mode `0600` by the user
   running gunicorn; only processes as that user can connect.

**Important:** the socket path must not contain spaces. nginx's
`upstream { server unix:...; }` directive does not reliably quote
socket paths. Place the socket under `$HOME/.config/<app>/run/` or
`/tmp/`, both of which have no spaces.

## 5.4 The launcher script

See the accompanying `launcher.sh` in Appendix A. Copy it, adjust the
variables at the top to match your project, and place it under version
control inside the project tree (e.g. `<project-root>/backend/scripts/`).

## 5.5 The nginx configuration

The launcher generates the nginx config on every start, from the values
in the script. This avoids config drift — the config is always
consistent with the paths and ports the launcher is actually using.

See Appendix B for the full config template.

Key directives:

| Block | Purpose |
|---|---|
| `daemon off;` | Keep nginx in the foreground so the launcher's `wait` and trap work |
| `pid "$RUNTIME_DIR/nginx.pid";` | PID file under `$HOME` (nginx defaults to `/run`) |
| `*_temp_path` directives | Redirect every scratch directory under `$HOME` |
| `upstream <name> { server unix:<socket>; }` | Point nginx at gunicorn's socket |
| `location /static/ { alias ...; }` | Serve `STATIC_ROOT` directly, bypassing Django |
| `location /assets/ { alias ...; }` | Serve SPA build assets directly (Vite convention) |
| `location /media/ { alias ...; }` | Serve user uploads directly |
| `location / { proxy_pass ...; }` | Everything else goes to Django |
| `proxy_set_header X-Forwarded-Proto $scheme;` | Needed for `SECURE_PROXY_SSL_HEADER` |

---

# 6. Desktop integration

## 6.1 The path-with-spaces problem

The `.desktop` file spec says that the `Exec=` field is a
whitespace-separated argument list. There is no reliable way to quote
a path containing spaces across all desktop environments (GNOME, KDE,
XFCE handle it inconsistently, and launcher shims add further variance).

The solution: put a one-line shim in a directory without spaces and
point `Exec=` at that.

```bash
mkdir -p ~/bin
cat > ~/bin/<app>-start.sh <<'EOF'
#!/usr/bin/env bash
exec "/absolute/path/with spaces/to/launcher.sh" "$@"
EOF
chmod +x ~/bin/<app>-start.sh
```

`exec` replaces the shim process with the real script, so Ctrl-C and
signal handling in the real script work exactly as if it had been
invoked directly.

## 6.2 The `.desktop` file

```bash
mkdir -p ~/.local/share/applications
cat > ~/.local/share/applications/<app>.desktop <<'EOF'
[Desktop Entry]
Type=Application
Version=1.0
Name=<App Name>
GenericName=<short description>
Comment=<longer description>
Exec=/home/<user>/bin/<app>-start.sh
Icon=applications-development
Terminal=true
Categories=Development;Network;
StartupNotify=true
Path=/home/<user>
EOF

chmod +x ~/.local/share/applications/<app>.desktop
update-desktop-database ~/.local/share/applications/ 2>/dev/null || true
```

`Terminal=true` opens a terminal window running the launcher. This is
intentional — the terminal streams the application's logs live, and
closing the window stops the service via the script's trap.

Replace `Icon=applications-development` with a custom icon name if you
install one under `~/.local/share/icons/`.

## 6.3 Alternative: user systemd unit

If you want boot-time startup (and accept the removable-media
constraint), convert to a `systemd --user` unit:

```ini
# ~/.config/systemd/user/<app>.service
[Unit]
Description=<App>
After=network.target

[Service]
Type=simple
ExecStart=/absolute/path/to/launcher.sh
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now <app>
loginctl enable-linger $USER   # start on boot without login
```

The launcher script works unchanged. `systemctl --user` manages the
process tree, and the trap-based cleanup becomes less important.

---

# 7. Networking and port forwarding

## 7.1 Local firewall

If the deployment uses a firewall, open the TLS port:

```bash
# Debian/Ubuntu (ufw)
sudo ufw allow 5443/tcp

# Fedora
sudo firewall-cmd --add-port=5443/tcp --permanent
sudo firewall-cmd --reload
```

## 7.2 Router port forwarding

For public-internet access, forward on the router:

| External | Internal | Result |
|---|---|---|
| 443 | 5443 | Public URL: `https://<public-ip>/` — clean, no port suffix |
| 5443 | 5443 | Public URL: `https://<public-ip>:5443/` — port visible |

The first is preferable because it uses the standard HTTPS port.

Do **not** forward port 80 unless you run an HTTP → HTTPS redirect. A
bare-HTTP client hitting a closed port 80 gets a timeout, which is a
worse experience than a redirect.

## 7.3 Testing the network path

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

---

# 8. Daily operation

## 8.1 Production-style start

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

## 8.2 Development-style start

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

## 8.3 What requires a restart vs a rebuild

| Change | Action |
|---|---|
| Backend Python code | Restart the launcher (gunicorn workers do not auto-reload) |
| Frontend source | `<package-manager> build`, then restart the launcher |
| Django settings | Restart the launcher |
| `.env` file | Restart the launcher |
| Static assets from a new dependency | `collectstatic`, then restart |
| Database schema (new migration) | `migrate`, then restart |
| nginx config in the launcher script | Restart (config is regenerated on start) |

## 8.4 Viewing logs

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

## 8.5 Backing up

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

---

# 9. Troubleshooting reference

Each entry: symptom → cause → diagnosis → fix.

## 9.1 `no such table: django_session`

**Symptom:** HTTP 500 on any URL that touches sessions, including `/`.

**Cause:** The database file exists but was never migrated, or was
emptied and recreated by Django's SQLite backend on the first
connection.

**Diagnosis:**

```bash
cd <project-root>/backend
<venv>/bin/python - <<'PY'
import sqlite3
conn = sqlite3.connect("<db path>")
rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print(f"{len(rows)} tables")
PY
```

If it prints `0 tables`, this is the cause.

**Fix:**

```bash
<venv>/bin/python manage.py migrate
<venv>/bin/python manage.py seed_data     # or your project's seed command
```

If migrations report "no migrations to apply" but the table is still
missing, the running process is talking to a different database file
than the shell. Compare:

```bash
<venv>/bin/python manage.py shell -c \
  "from django.conf import settings; print(settings.DATABASES['default']['NAME'])"
```

## 9.2 `CSRF Failed: Origin checking failed`

**Symptom:** Login or any POST returns 403.

**Cause:** The browser's `Origin` header does not appear in
`CSRF_TRUSTED_ORIGINS`.

**Diagnosis:** The error message includes the exact origin Django
rejected, e.g. `Origin checking failed - https://127.0.0.1:5443 does
not match any trusted origins`. In that example, the browser sent
`Origin: https://127.0.0.1:5443`.

**Fix:** Add every scheme://host[:port] that clients POST from to
`CSRF_TRUSTED_ORIGINS` (or to whatever settings source produces it).
Restart the process — settings are read at startup, not per request.

```python
# settings.py
CSRF_TRUSTED_ORIGINS = [
    "https://127.0.0.1:5443",
    "https://192.168.1.42:5443",
    "https://203.0.113.42:5443",
    "https://203.0.113.42",
]
```

Note: the port and scheme both matter. `http://` and `https://` are
different origins, as are `:5443` and no-port.

## 9.3 Static files not loading (`/admin/` unstyled)

**Symptom:** Django admin renders but with no CSS or JavaScript.

**Causes (in order of likelihood):**

1. `collectstatic` was never run.
2. nginx's `/static/` alias points at the wrong directory.
3. The directory exists but is not readable by the nginx process.
4. A conflict left a stale file at a destination path.

**Diagnosis:**

```bash
# 1. Did collectstatic run?
ls <project-root>/backend/staticfiles/admin/css/base.css

# 2. Does nginx serve it?
curl -kI https://127.0.0.1:5443/static/admin/css/base.css
# Expect: HTTP 200, content-type: text/css

# 3. What does the nginx config actually say?
grep -A2 'location /static/' ~/.config/<app>/nginx.conf
```

**Fix:** re-run `collectstatic` if step 1 fails. Check the alias path in
the launcher if step 2 fails. See §3.5 for conflict resolution.

## 9.4 Browser 502 Bad Gateway

**Symptom:** nginx responds, browser shows 502.

**Cause:** gunicorn is not running or its socket is not reachable.

**Diagnosis:**

```bash
ls -la /path/to/socket          # must exist and be a socket (type 's')
pgrep -af gunicorn              # must show a master + N workers
```

Check the terminal where the launcher is running — gunicorn logs to
stderr there. If the master has exited, the launcher's trap killed
nginx too and the terminal is already closed.

**Common causes:**

- A Python import error in `config.wsgi:application` (run gunicorn
  manually to see the traceback).
- The socket file was deleted while nginx still had it open.
- The launcher was interrupted between gunicorn start and socket
  creation.

## 9.5 Browser 400 Bad Request

**Symptom:** Browser shows `Bad Request (400)`.

**Cause:** The `Host` header does not match `ALLOWED_HOSTS`.

**Diagnosis:** The IP or hostname in the browser URL is not in the
list. With `DEBUG=False`, Django refuses unrecognized hosts as a
security measure.

**Fix:** Add the hostname or IP to `ALLOWED_HOSTS` in the environment
and restart.

## 9.6 `nginx: [emerg] bind() to 0.0.0.0:5443 failed (98: Address already in use)`

**Cause:** A previous launcher is still running, or the system
`nginx.service` is bound to the same port.

**Diagnosis:**

```bash
ss -tlnp | grep 5443
pgrep -af nginx
sudo systemctl status nginx
```

**Fix:** Stop the conflicting process. If it's the system nginx:

```bash
sudo systemctl stop nginx
sudo systemctl disable nginx
```

## 9.7 `[emerg] unknown directive "ssl_certificate"`

**Cause:** nginx was compiled without SSL support.

**Diagnosis:**

```bash
nginx -V 2>&1 | grep -o with-http_ssl_module
```

Empty output means no SSL module.

**Fix:** Install the full `nginx` package from your distro's main
repositories. `nginx-light` and some minimal builds omit SSL.

## 9.8 Certificate rejected outright (no "proceed anyway" option)

**Cause:** The certificate lacks a `subjectAltName` entry for the
hostname or IP being accessed.

**Diagnosis:**

```bash
openssl x509 -in <cert>.pem -noout -text | grep -A1 "Subject Alternative Name"
```

If the output is missing or doesn't include the IP being used,
regenerate with `-addext "subjectAltName=IP:<ip>"` (see §4.1).

## 9.9 Browser warning appears every session (Chrome/Edge/Brave)

**Cause:** Normal — Chromium-derived browsers do not persist
exceptions for IP-based self-signed certs.

**Fix:** Use Firefox, which persists the exception permanently per
(host, port). Or move to a real cert (Options B–D in §4).

## 9.10 `WSGI app sent body bytes on a no-body response`

**Symptom:** A log line in gunicorn's output for HEAD requests.

**Cause:** Django's response for a HEAD request includes a body that
gunicorn strips per RFC 9110.

**Fix:** None needed. The request is answered correctly; the log line
is informational.

## 9.11 `django.db.utils.OperationalError: database is locked`

**Cause:** SQLite allows one writer at a time. Two concurrent write
requests or a long-running transaction blocking others.

**Mitigations, in order:**

1. Set `OPTIONS={'timeout': 30}` in `DATABASES` (already done in many
   projects).
2. Enable WAL mode (`PRAGMA journal_mode=WAL;`) on connection, which
   allows concurrent readers alongside one writer.
3. Reduce the number of gunicorn workers — SQLite does not benefit
   from more concurrency; 2–3 is a common ceiling.
4. Move to PostgreSQL if write contention is persistent.

## 9.12 venv console scripts fail with "bad interpreter"

**Symptom:** `env: 'python': No such file or directory` when running
`pip`, `gunicorn`, or another venv-installed command.

**Cause:** The venv was created at a path that has since changed (mount
point renamed, project moved), and pip wrote the old absolute path into
each console script's shebang.

**Fix:**

```bash
rm -rf <old-venv>
python3 -m venv <new-venv>
<new-venv>/bin/pip install -r requirements.txt
```

There is no in-place fix; the shebangs must be rewritten, and
recreating the venv is the reliable way to do that.

---

# 10. Security model reference

## 10.1 What each layer provides

| | Plain HTTP | Self-signed HTTPS | Real-cert HTTPS |
|---|---|---|---|
| Passive sniffing (tcpdump on a switch port) | Exposed | Protected | Protected |
| Active MITM (ARP spoof, DNS hijack, rogue AP) | Exposed | Exposed (user clicks through) | Protected |
| Server authentication | None | None | Yes |
| Wire encryption | None | Yes | Yes |

## 10.2 Why self-signed doesn't stop active MITM

TLS authenticates the server by verifying the certificate chains to a
trusted root. Self-signed certs have no chain. The browser cannot
distinguish "the legitimate server's self-signed cert" from "an
attacker's self-signed cert" — both produce the same warning. When the
user clicks through, they accept whatever cert was presented.

An attacker who can intercept traffic can present their own cert,
terminate TLS at their end, and forward traffic to the real server.
All traffic — including credentials and session cookies — is visible
to them in plaintext.

## 10.3 Threat-model matrix by network position

| Access path | Realistic passive attacker | Realistic active attacker | Verdict |
|---|---|---|---|
| Loopback (`127.0.0.1`) | The user's own account | Same | HTTPS adds nothing over HTTP |
| Trusted LAN (wired corporate) | Anyone with switch access | Rare: requires spoofing + skill | Self-signed is a meaningful improvement |
| Untrusted LAN (public Wi-Fi) | Common | Common | Self-signed is barely adequate |
| Public internet | ISP, backbone, transit AS | Same actors, more tooling | Self-signed is insufficient |

## 10.4 Choosing based on exposure

- **Loopback only:** self-signed and plain HTTP are equivalent. Pick
  whichever is simpler to operate.
- **Trusted LAN only:** self-signed is worth the setup cost. Real cert
  is nicer but not required.
- **Untrusted LAN or public internet:** get a real cert. The setup
  cost is finite; the exposure is not.

## 10.5 What lives behind the TLS boundary

Once a request reaches the application, the following data is present
in plaintext within the server process and in the WSGI hop between
nginx and gunicorn:

- Login credentials submitted in the request body
- Session cookies in request headers
- All application data (database queries, file reads)

The unix socket between nginx and gunicorn is local-only and mode
`0600`, so this is not a boundary an external attacker can cross. It
is not "encrypted end-to-end" in the sense that a WAF or load balancer
might insert itself, but for a single-machine deployment it is safe.

---

# 11. Appendices

## Appendix A — Full launcher script

```bash
#!/usr/bin/env bash
# Launcher: gunicorn behind user-owned nginx with TLS.
# Ctrl-C stops both. Closing the terminal stops both via the trap.
#
# Place under version control inside the project, e.g.
#   <project-root>/backend/scripts/launcher.sh
#
# The script derives the project root from its own location, so the
# whole tree can be moved without editing the script.

set -euo pipefail

# ── Paths ─────────────────────────────────────────────────────────
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
BACKEND_DIR="$PROJECT_DIR/backend"
FRONTEND_DIR="$PROJECT_DIR/frontend"

CONFIG_DIR="$HOME/.config/<app>"
RUNTIME_DIR="$CONFIG_DIR/run"
NGINX_CONF="$CONFIG_DIR/nginx.conf"
CERT_PEM="$BACKEND_DIR/cert/<app>/<app>.pem"
CERT_KEY="$BACKEND_DIR/cert/<app>/<app>.key"

HTTPS_PORT=5443
GUNICORN_WORKERS=3
GUNICORN_SOCK="$RUNTIME_DIR/app.sock"

# ── Helpers ───────────────────────────────────────────────────────
fail() { echo "ERROR: $*" >&2; exit 1; }

# ── Virtualenv discovery ──────────────────────────────────────────
# Priority: $APP_VENV > project-local ./venv > ~/Environments/<app>
if [ -n "${APP_VENV:-}" ] && [ -x "$APP_VENV/bin/python" ]; then
    VENV="$APP_VENV"
elif [ -x "$PROJECT_DIR/venv/bin/python" ]; then
    VENV="$PROJECT_DIR/venv"
elif [ -x "$HOME/Environments/<app>/bin/python" ]; then
    VENV="$HOME/Environments/<app>"
else
    fail "no venv found (checked \$APP_VENV, $PROJECT_DIR/venv, ~/Environments/<app>)"
fi

# ── Sanity checks ─────────────────────────────────────────────────
[ -d "$BACKEND_DIR" ]                    || fail "$BACKEND_DIR not found"
[ -d "$FRONTEND_DIR" ]                   || fail "$FRONTEND_DIR not found"
[ -x "$VENV/bin/gunicorn" ]              || fail "gunicorn missing in $VENV"
[ -f "$CERT_PEM" ]                       || fail "cert missing: $CERT_PEM"
[ -f "$CERT_KEY" ]                       || fail "key missing:  $CERT_KEY"
[ -f "$FRONTEND_DIR/dist/index.html" ]   || fail "frontend not built"
[ -d "$BACKEND_DIR/staticfiles/admin" ]  || fail "staticfiles not collected"

mkdir -p "$RUNTIME_DIR"
rm -f "$GUNICORN_SOCK"

# ── Generate nginx config ─────────────────────────────────────────
cat > "$NGINX_CONF" <<EOF
worker_processes 1;
daemon off;
pid "$RUNTIME_DIR/nginx.pid";
error_log "$RUNTIME_DIR/nginx-error.log" warn;

events { worker_connections 512; }

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;
    access_log "$RUNTIME_DIR/nginx-access.log";

    client_body_temp_path "$RUNTIME_DIR/client_body";
    proxy_temp_path       "$RUNTIME_DIR/proxy";
    fastcgi_temp_path     "$RUNTIME_DIR/fastcgi";
    uwsgi_temp_path       "$RUNTIME_DIR/uwsgi";
    scgi_temp_path        "$RUNTIME_DIR/scgi";

    sendfile on;
    tcp_nopush on;
    keepalive_timeout 65;
    client_max_body_size 50M;

    ssl_certificate     "$CERT_PEM";
    ssl_certificate_key "$CERT_KEY";
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 1h;
    ssl_prefer_server_ciphers off;

    gzip on;
    gzip_types text/plain text/css application/json application/javascript
               text/xml application/xml image/svg+xml;
    gzip_min_length 1024;

    upstream app_backend {
        server unix:$GUNICORN_SOCK;
    }

    server {
        listen $HTTPS_PORT ssl;
        server_name _;

        location /assets/ {
            alias "$FRONTEND_DIR/dist/assets/";
            access_log off;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }

        location /static/ {
            alias "$BACKEND_DIR/staticfiles/";
            access_log off;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }

        location /media/ {
            alias "$BACKEND_DIR/media/";
            access_log off;
            expires 7d;
        }

        location / {
            proxy_pass http://app_backend;
            proxy_http_version 1.1;
            proxy_set_header Host              \$host;
            proxy_set_header X-Real-IP         \$remote_addr;
            proxy_set_header X-Forwarded-For   \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
            proxy_redirect off;
            proxy_read_timeout 120s;
        }
    }
}
EOF

# Validate before starting anything.
if ! nginx -t -c "$NGINX_CONF" -p "$RUNTIME_DIR" >/dev/null 2>&1; then
    echo "nginx config is invalid:"
    nginx -t -c "$NGINX_CONF" -p "$RUNTIME_DIR" || true
    exit 1
fi

# ── Cleanup on exit ───────────────────────────────────────────────
NGINX_PID=""
GUNICORN_PID=""
cleanup() {
    echo
    echo "Shutting down…"
    [ -n "$NGINX_PID" ]    && kill "$NGINX_PID"    2>/dev/null || true
    [ -n "$GUNICORN_PID" ] && kill "$GUNICORN_PID" 2>/dev/null || true
    wait 2>/dev/null || true
    rm -f "$GUNICORN_SOCK"
    echo "Stopped."
}
trap cleanup EXIT INT TERM

# ── Start gunicorn ────────────────────────────────────────────────
cd "$BACKEND_DIR"
echo "→ gunicorn ($GUNICORN_WORKERS workers) on unix:$GUNICORN_SOCK"
"$VENV/bin/gunicorn" \
    --workers "$GUNICORN_WORKERS" \
    --bind "unix:$GUNICORN_SOCK" \
    --umask 0077 \
    --access-logfile - \
    --error-logfile - \
    --capture-output \
    config.wsgi:application &
GUNICORN_PID=$!

for _ in $(seq 1 40); do
    if [ -S "$GUNICORN_SOCK" ] && \
       curl -sf --unix-socket "$GUNICORN_SOCK" http://x/api/health/ >/dev/null 2>&1; then
        break
    fi
    sleep 0.25
done
kill -0 "$GUNICORN_PID" 2>/dev/null || fail "gunicorn exited during startup"
[ -S "$GUNICORN_SOCK" ]            || fail "gunicorn socket not created"

# ── Start nginx ───────────────────────────────────────────────────
echo "→ nginx TLS on 0.0.0.0:$HTTPS_PORT"
nginx -c "$NGINX_CONF" -p "$RUNTIME_DIR" &
NGINX_PID=$!

sleep 0.5
kill -0 "$NGINX_PID" 2>/dev/null || fail "nginx exited — see $RUNTIME_DIR/nginx-error.log"

# ── Banner ────────────────────────────────────────────────────────
echo
echo "═══════════════════════════════════════════════════════════════════"
echo "  Running. Local: https://127.0.0.1:$HTTPS_PORT"
echo "  Logs: $RUNTIME_DIR/nginx-error.log"
echo "        $RUNTIME_DIR/nginx-access.log"
echo "  Ctrl-C to stop."
echo "═══════════════════════════════════════════════════════════════════"
echo

wait -n "$GUNICORN_PID" "$NGINX_PID" || true
```

## Appendix B — Generated nginx config (reference)

The launcher writes this to `~/.config/<app>/nginx.conf`. Kept here for
reference when debugging:

```nginx
worker_processes 1;
daemon off;
pid "<runtime>/nginx.pid";
error_log "<runtime>/nginx-error.log" warn;

events { worker_connections 512; }

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;
    access_log "<runtime>/nginx-access.log";

    client_body_temp_path "<runtime>/client_body";
    proxy_temp_path       "<runtime>/proxy";
    fastcgi_temp_path     "<runtime>/fastcgi";
    uwsgi_temp_path       "<runtime>/uwsgi";
    scgi_temp_path        "<runtime>/scgi";

    sendfile on;
    tcp_nopush on;
    keepalive_timeout 65;
    client_max_body_size 50M;

    ssl_certificate     "<cert>.pem";
    ssl_certificate_key "<cert>.key";
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 1h;
    ssl_prefer_server_ciphers off;

    gzip on;
    gzip_types text/plain text/css application/json application/javascript
               text/xml application/xml image/svg+xml;
    gzip_min_length 1024;

    upstream app_backend {
        server unix:<runtime>/app.sock;
    }

    server {
        listen 5443 ssl;
        server_name _;

        location /assets/ {
            alias "<frontend>/dist/assets/";
            access_log off;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }

        location /static/ {
            alias "<backend>/staticfiles/";
            access_log off;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }

        location /media/ {
            alias "<backend>/media/";
            access_log off;
            expires 7d;
        }

        location / {
            proxy_pass http://app_backend;
            proxy_http_version 1.1;
            proxy_set_header Host              $host;
            proxy_set_header X-Real-IP         $remote_addr;
            proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_redirect off;
            proxy_read_timeout 120s;
        }
    }
}
```

## Appendix C — `systemd --user` unit

If boot-time startup is desired:

```ini
# ~/.config/systemd/user/<app>.service
[Unit]
Description=<App>
After=network.target

[Service]
Type=simple
ExecStart=/absolute/path/to/launcher.sh
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now <app>
systemctl --user status <app>
journalctl --user -u <app> -f
loginctl enable-linger $USER     # start on boot without user login
```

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
# nginx configuration reference for this deployment

The launcher's config is deliberately minimal — it does the four things required (TLS, static, proxy, cleanup) and nothing else. Everything below is optional. This document covers what you *can* configure, ranked by usefulness for your specific case (small team, LAN + port-forward, self-signed cert, SQLite).

The recommendation tags:

- **[Recommended]** — real benefit, low cost, no downside at your scale.
- **[Optional]** — benefit only if you hit a specific problem, or have a specific requirement.
- **[Skip]** — overkill for a LAN deployment of this size. Know it exists; don't apply it.

---

## 1. TLS hardening

### 1.1 What you already have

```nginx
ssl_certificate     "<cert>.pem";
ssl_certificate_key "<cert>.key";
ssl_protocols TLSv1.2 TLSv1.3;
ssl_session_cache shared:SSL:10m;
ssl_session_timeout 1h;
ssl_prefer_server_ciphers off;
```

This is a reasonable baseline. `TLSv1.2 TLSv1.3` disables the older, broken versions. Session caching avoids re-handshaking on every request. `ssl_prefer_server_ciphers off` is correct for modern nginx — the default cipher list is already good.

### 1.2 Cipher suite (optional)

If you want to be explicit:

```nginx
ssl_ciphers 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305';
```

**[Skip]** unless you have a compliance requirement. nginx's defaults exclude broken ciphers, and hand-maintaining a cipher list is a source of bugs.

### 1.3 OCSP stapling (skip for self-signed)

```nginx
ssl_stapling on;
ssl_stapling_verify on;
```

**[Skip]** — OCSP stapling requires the cert to have an OCSP responder URL, which self-signed certs don't. Only relevant for real CAs. Let's Encrypt certs can use it, but it's not required.

### 1.4 HSTS

```nginx
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
```

**[Skip]** until you have a real cert. HSTS tells browsers "never connect to this host over HTTP again." With a self-signed cert, this means users who click "proceed anyway" then cannot ever fall back to HTTP if the exception is cleared. It also bakes in a year-long commitment. Wait until you have a real cert, then add it.

### 1.5 Session ticket disabling

```nginx
ssl_session_tickets off;
```

**[Optional]** — session tickets are encrypted session state that clients store. Without rotation, they're a minor forward-secrecy risk. Disabling them forces full handshakes for clients that would otherwise resume; on a LAN, the handshake cost is negligible. Add it if you care about forward secrecy.

---

## 2. Security headers

### 2.1 What Django already sets

Django's `SecurityMiddleware` sets these on every response:

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY` (or your configured value)
- `Referrer-Policy` (from `SECURE_REFERRER_POLICY`)

nginx **does not need to duplicate them** for proxied responses — Django's headers pass through.

### 2.2 For static files served directly by nginx

nginx's `add_header` directive does *not* inherit from outer scopes if a `location` block has its own `add_header`. So static files served by nginx don't get Django's headers. To add them:

```nginx
location /static/ {
    alias "<path>/staticfiles/";
    add_header X-Content-Type-Options nosniff always;
    add_header Cache-Control "public, max-age=2592000, immutable" always;
    # ...
}
```

**[Recommended]** — add `X-Content-Type-Options: nosniff` to `/static/`, `/assets/`, and `/media/`. It prevents browsers from guessing content types, which matters for user-uploaded files. Cost: one line per location block.

### 2.3 Content-Security-Policy

```nginx
add_header Content-Security-Policy "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'" always;
```

**[Skip]** — Django apps often need `unsafe-inline` for CSS (from third-party widgets) and CSP is easy to get wrong. A wrong CSP breaks the app silently in ways that are hard to debug. If you want CSP, add it via a Django middleware where you can test it against your actual pages.

### 2.4 Cross-Origin-Opener-Policy

Already set by Django in your setup (`Cross-Origin-Opener-Policy: same-origin` shows in the earlier curl output).

---

## 3. HTTP/2 and HTTP/3

### 3.1 HTTP/2

Your config is already using HTTP/2 — the earlier `curl -kI` output showed `HTTP/2 200`. It's enabled automatically by `listen 5443 ssl;` on modern nginx versions. All browsers use it when the server supports it. No action needed.

### 3.2 HTTP/3 (QUIC)

```nginx
listen 5443 quic reuseport;
listen 5443 ssl;
http3 on;
```

**[Skip]** — HTTP/3 requires a UDP listener on the same port. Your router forwards only TCP. Enabling HTTP/3 without UDP forwarding causes clients to attempt QUIC, fail, and fall back to HTTP/2 — a small delay on every first connection. Skip unless you forward UDP as well.

---

## 4. Compression

### 4.1 What you already have

```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript text/xml application/xml image/svg+xml;
gzip_min_length 1024;
```

This covers the common text-based MIME types.

### 4.2 `gzip_vary`

```nginx
gzip_vary on;
```

**[Recommended]** — adds `Vary: Accept-Encoding` to compressed responses. This tells caches (browser, proxy, CDN) to store separate copies for compressed and uncompressed clients. Without it, a shared cache can serve the wrong version. Cost: one line. Also benefits the browser's own cache correctness across network conditions.

### 4.3 `gzip_proxied`

```nginx
gzip_proxied any;
```

**[Recommended]** — by default nginx does not compress responses that came from an upstream (like gunicorn) unless the client sent a `Via` header. Since all your dynamic responses come from gunicorn, this directive is what makes nginx compress HTML and JSON. Without it, only nginx-served static files are compressed. Cost: one line, real benefit on every dynamic response.

### 4.4 `gzip_comp_level`

```nginx
gzip_comp_level 5;
```

Default is 1 (fastest). Level 5 gives a meaningfully smaller output for about 2× the CPU. On a small deployment, either is fine. Level 9 is not worth it — the extra CPU costs more than the bytes saved.

### 4.5 Brotli (skip)

Brotli (`ngx_brotli`) compresses text ~15% smaller than gzip at the same CPU. It's a separate nginx module that must be compiled in or installed from a package. On a LAN with reasonable bandwidth, the win is negligible.

**[Skip]** unless bandwidth is your bottleneck.

---

## 5. Caching

### 5.1 Cache-Control per content type

Already in your config:

```nginx
location /assets/ {
    expires 30d;
    add_header Cache-Control "public, immutable";
}
```

This is aggressive because Vite's build output includes content hashes in filenames — a new build produces new filenames, so caching the old ones forever is safe. `immutable` tells browsers not to revalidate even on reload.

### 5.2 Static (collectstatic output)

`/static/` in your config uses the same aggressive caching. Django admin assets are also content-hashed in modern Django, so this is safe. If you later add non-hashed static assets (e.g. `favicon.ico`), consider a less aggressive policy for those.

### 5.3 HTML

The SPA's `index.html` must NOT be cached aggressively — it references the current build's hashed asset filenames. If a browser caches `index.html` and you deploy a new build, the browser loads the old HTML which references old asset filenames, and the app appears broken.

Your config routes `/` to Django, which does not set `Cache-Control` for `index.html`. Django's default is no caching headers, which browsers interpret as "don't cache." That's correct behavior.

To be explicit:

```nginx
location = / {
    proxy_pass http://app_backend;
    add_header Cache-Control "no-cache, must-revalidate" always;
}
```

**[Optional]** — the default behavior is already correct, but explicit is safer if you ever add caching middleware.

### 5.4 API responses

Do not cache. Django sets no cache headers on API responses, and nginx has no `expires`/`Cache-Control` directives for the `location /` block. Correct as-is.

### 5.5 Proxy cache (skip)

nginx has a full reverse-proxy caching subsystem (`proxy_cache_path`, `proxy_cache`, etc.). For a SQLite-backed app on a LAN where most responses are personalized and invalidated by writes, this adds complexity (cache invalidation is the second-hardest problem in computer science) with little benefit.

**[Skip]** unless you have a specific, measured bottleneck.

---

## 6. Proxy behavior tuning

### 6.1 Buffering

By default nginx buffers responses from upstream. This means gunicorn can finish a response and free its worker, while nginx dribbles the bytes out to a slow client. This is one of the main reasons to put nginx in front of gunicorn.

The defaults are correct. Don't touch them unless you have a specific reason.

### 6.2 Timeouts

Your config sets `proxy_read_timeout 120s;`. Relevant others:

```nginx
proxy_connect_timeout 5s;
proxy_send_timeout   120s;
send_timeout         120s;
```

- `proxy_connect_timeout` — time nginx waits to connect to gunicorn. Since it's a unix socket, 5s is generous; 1s would be fine.
- `proxy_send_timeout` — time nginx waits for gunicorn to accept a request body. Default 60s. Increase for large uploads.
- `send_timeout` — time nginx waits for the client to accept the response. Default 60s.

**[Optional]** — the defaults are fine for a small deployment. Increase `proxy_send_timeout` if uploads of large files time out.

### 6.3 Slow clients

If you expose this to the internet, slow clients (mobile on bad connections) can tie up connections. nginx's buffering mitigates this, but only up to the size of the buffer. For truly large responses to slow clients, you'd tune `proxy_buffers` and `proxy_buffer_size`.

**[Skip]** — you're unlikely to hit this. Gunicorn is protected by nginx's buffering already.

### 6.4 Keepalive to upstream

```nginx
upstream app_backend {
    server unix:<socket>;
    keepalive 8;
}
```

Plus, in the `location /`:

```nginx
proxy_http_version 1.1;
proxy_set_header Connection "";
```

**[Optional]** — keepalive connections between nginx and gunicorn avoid re-establishing a TCP connection per request. On a unix socket, the setup cost is already negligible, so the benefit is small. Add it if you measure high request rates and want the last few percent.

### 6.5 Client body size

Your config has:

```nginx
client_max_body_size 50M;
```

This should match your application's `MAX_UPLOAD_SIZE`. If a user tries to upload a file larger than 50MB, nginx rejects it before it reaches gunicorn. Match the two settings or nginx will reject uploads that Django would accept.

---

## 7. Rate limiting and abuse prevention

nginx can rate-limit at the IP level before requests reach Django. This is independent of — and layers on top of — Django's own throttling.

### 7.1 Basic rate limit

```nginx
# In the http {} block:
limit_req_zone $binary_remote_addr zone=perip:10m rate=10r/s;

# In the server {} block or a location:
limit_req zone=perip burst=20 nodelay;
limit_req_status 429;
```

This allows 10 requests per second per IP, with a burst of 20.

**[Optional]** — Django already has throttling. nginx-level limits are useful when:
- You want to reject floods before they consume Django workers.
- Your Django throttling is bypassable (e.g. it uses a cache backend that doesn't survive restarts).

At your scale, Django's throttling is sufficient. Add this only if you observe or anticipate abuse.

### 7.2 Connection limit

```nginx
limit_conn_zone $binary_remote_addr zone=perip:10m;

# In server {} or location {}:
limit_conn perip 20;
```

**[Skip]** — not needed at your scale.

### 7.3 Behind a reverse proxy

If you deploy behind another reverse proxy (cloudflare, a load balancer, etc.), `$binary_remote_addr` will be the proxy's IP, and rate limiting becomes useless. Use `$http_x_forwarded_for` instead — but only if you trust the proxy. In your current setup, there is no upstream proxy.

---

## 8. Logging

### 8.1 Access log format

nginx's default `combined` format is reasonable. For more informative logs:

```nginx
log_format main_ext '$remote_addr - $remote_user [$time_local] '
                    '"$request" $status $body_bytes_sent '
                    '"$http_referer" "$http_user_agent" '
                    'rt=$request_time uct="$upstream_connect_time" '
                    'uht="$upstream_header_time" urt="$upstream_response_time"';

access_log "<runtime>/nginx-access.log" main_ext;
```

**[Optional]** — the extended format adds upstream timing, which is useful when diagnosing "is this slow in Django or in nginx?" Add it if you find yourself asking that question.

### 8.2 Conditional logging

Skip logging for health checks:

```nginx
map $request_uri $loggable {
    default 1;
    ~^/api/v1/health/ 0;
}

access_log "<runtime>/nginx-access.log" combined if=$loggable;
```

**[Recommended]** if you monitor health checks frequently (e.g. from a load balancer). Otherwise, your log file grows with useless entries.

### 8.3 Log rotation

nginx writes to `~/.config/<app>/run/nginx-access.log` and `nginx-error.log`. Neither rotates. On a small deployment, these files grow slowly — a few MB per month of active use.

To rotate them, either:

1. Use `logrotate` with a user config (see below).
2. Add `access_log off;` for low-value endpoints to reduce volume.
3. Live with it — check the size every few months.

logrotate user config (place at `~/.config/logrotate.conf`):

```
~/.config/<app>/run/nginx-access.log {
    weekly
    rotate 8
    missingok
    notifempty
    compress
    copytruncate
}
```

And run manually or via a `systemd --user` timer:

```bash
logrotate -s ~/.config/<app>/run/logrotate.state ~/.config/logrotate.conf
```

**[Optional]** — worth doing only if you observe the log file growing past a few hundred MB.

---

## 9. Multiple sites / virtual hosts

If you eventually host a second app on the same machine, you have two options:

### 9.1 Separate ports

Add another `server {}` block on a different port. Both run under the same nginx. This is what you're effectively doing now if you compare against anything else.

### 9.2 SNI-based virtual hosts on the same port

Multiple certs, distinguished by hostname:

```nginx
server {
    listen 5443 ssl;
    server_name app1.example.com;
    ssl_certificate     /path/to/app1.pem;
    ssl_certificate_key /path/to/app1.key;
    # ...
}

server {
    listen 5443 ssl;
    server_name app2.example.com;
    ssl_certificate     /path/to/app2.pem;
    ssl_certificate_key /path/to/app2.key;
    # ...
}
```

**[Skip]** until you have a real hostname per app. With IP-only access, all requests have the same `Host` header (the IP) and nginx cannot route them differently.

---

## 10. HTTP → HTTPS redirect

Your current setup has no HTTP listener. If you want to redirect HTTP clients (e.g. someone typing the IP without `https://` in their browser), add:

```nginx
server {
    listen 80;
    server_name _;
    return 301 https://$host:5443$request_uri;
}
```

**[Skip]** unless you forward port 80 at the router. Without forwarding, no HTTP traffic reaches the server, so a listener on 80 does nothing.

If you do forward port 80 → some internal port, note that binding port 80 as a non-root user requires either:
- `CAP_NET_BIND_SERVICE` capability on the nginx binary (needs root to set once).
- A port ≥1024 and forwarding the external port 80 → internal high port.

The second option is simpler: forward external 80 → internal 8080, and add:

```nginx
server {
    listen 8080;
    server_name _;
    return 301 https://$host:5443$request_uri;
}
```

**[Optional]** — only if you actively want to catch plain-HTTP users.

---

## 11. Maintenance mode

Return a maintenance page without touching the app:

```nginx
server {
    listen 5443 ssl;
    # TLS config...

    location / {
        return 503;
    }

    error_page 503 /maintenance.html;
    location = /maintenance.html {
        root /path/to/static;
        internal;
    }
}
```

Or more surgically, disable specific paths:

```nginx
location /api/ {
    return 503 '{"error": "maintenance"}';
    add_header Content-Type application/json;
}
```

**[Optional]** — useful if you want a way to take the app down gracefully. Keep a copy of the maintenance config and swap files to enable/disable.

---

## 12. IP restrictions

Restrict access by source IP:

```nginx
location /admin/ {
    allow 192.168.1.0/24;
    allow 203.0.113.42;
    deny all;
    # ...
}
```

**[Optional]** — restricts `/admin/` to LAN or specific public IPs. Useful if you want admin access from home but not from arbitrary internet sources.

Careful: with `deny all`, users outside the allow-list get a 403 with no explanation. Test with a limited rule first.

---

## 13. Basic auth (staging / demo)

For a demo you want to protect from casual access without building a real login:

```bash
sudo htpasswd -c /etc/nginx/.htpasswd demo    # or use a user-owned path
```

```nginx
location / {
    auth_basic "Restricted";
    auth_basic_user_file /etc/nginx/.htpasswd;
    # ...
}
```

**[Optional]** — skip for production (the app has its own auth), but useful for staging or demos.

---

## 14. Real IP behind a proxy

If your deployment sits behind another reverse proxy (nginx → cloudflare → you), the `REMOTE_ADDR` nginx sees is the upstream proxy's IP, not the client's. Fix with:

```nginx
set_real_ip_from <trusted-proxy-cidr>;
real_ip_header X-Forwarded-For;
real_ip_recursive on;
```

**[Skip]** — your nginx is the frontmost layer. Only relevant if you add another proxy later.

**Warning:** do not set this unless you control the trusted proxy. Without validation, any client can spoof `X-Forwarded-For` and bypass IP-based access controls.

---

## 15. Websocket support

If you add websockets to the app later (channels, notifications, etc.):

```nginx
location /ws/ {
    proxy_pass http://app_backend;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_read_timeout 3600s;
}
```

**[Skip]** until you actually add websockets. Your current app doesn't use them.

---

## 16. Error pages

Custom error pages:

```nginx
error_page 404 /404.html;
error_page 500 502 503 504 /50x.html;

location = /404.html {
    root /path/to/static;
    internal;
}
```

**[Skip]** — your Django app serves its own error pages. nginx-level error pages only appear when nginx itself fails to reach gunicorn (502/503/504).

If you want a nicer 502 page than nginx's default, add one. It's mostly cosmetic.

---

## 17. Putting it all together — recommended additions

For your specific case, the additions with the best cost/benefit are:

```nginx
http {
    # ... existing directives ...

    # --- Recommended additions ---

    # Correct caching behavior for compressed responses
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 5;

    # Log format that helps diagnose slowness
    log_format main_ext '$remote_addr [$time_local] '
                        '"$request" $status $body_bytes_sent '
                        'rt=$request_time slow=$upstream_response_time';
    access_log "<runtime>/nginx-access.log" main_ext;

    # ... existing server block ...

    server {
        # ... existing location blocks ...

        # Explicit no-cache for index.html (SPA shell)
        location = / {
            proxy_pass http://app_backend;
            proxy_set_header Host              $host;
            proxy_set_header X-Real-IP         $remote_addr;
            proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            add_header Cache-Control "no-cache, must-revalidate" always;
        }

        # nosniff for static locations
        location /assets/ {
            alias "<frontend>/dist/assets/";
            access_log off;
            add_header Cache-Control "public, max-age=2592000, immutable" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location /static/ {
            alias "<backend>/staticfiles/";
            access_log off;
            add_header Cache-Control "public, max-age=2592000, immutable" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location /media/ {
            alias "<backend>/media/";
            access_log off;
            add_header Cache-Control "public, max-age=604800" always;
            add_header X-Content-Type-Options nosniff always;
        }

        # Optional: restrict /admin/ to known IPs
        # location /admin/ {
        #     allow 192.168.1.0/24;
        #     allow <public-ip>;
        #     deny all;
        #     proxy_pass http://app_backend;
        #     ... proxy headers ...
        # }
    }
}
```

You'd add these to the launcher's generated config. Since the launcher rewrites the config on every start, edit the heredoc block in the launcher script — not the generated file, which is overwritten.

---

## 18. Configuration testing

Before applying any config change, validate:

```bash
nginx -t -c ~/.config/<app>/nginx.conf -p ~/.config/<app>/run
```

Prints `syntax is ok` and `test is successful` on a valid config, or the file and line of the error.

For a running nginx, reload without dropping connections:

```bash
nginx -s reload -c ~/.config/<app>/nginx.conf -p ~/.config/<app>/run
```

Note: with `daemon off;` in the config, `nginx -s reload` may not work as expected — the launcher runs nginx in the foreground under its own process tree. In practice, the cleanest approach is to Ctrl-C the launcher and restart it. The config is regenerated on start, so changes to the launcher script take effect immediately.

---

## 19. When to add complexity

The template above is close to the maximum worth having on a LAN deployment. Beyond that, the questions to ask before adding more are:

1. **Does the addition solve a problem I'm actually observing?** Not "could solve a problem I might have someday."
2. **Can I measure the benefit?** If you can't observe the before/after, it's decoration.
3. **What does the addition break if I get it wrong?** Configurations that make the app unreachable (CSP, HSTS, rate limiting with too-tight thresholds) are worse than configurations that just leave performance on the table.

The specific reason to keep the config small for this project: **every directive is a thing you have to remember exists six months from now.** A minimal config that works is more maintainable than a maximal config that mostly works.

The recommended set in §17 is deliberately short — 6 additions across 4 categories. Everything else in this document is documented so that if you need it later, you know it exists and roughly what it does.
