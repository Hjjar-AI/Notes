# Concepts, prerequisites and project preparation

[Django and SPA deployment on a workstation](README.md)

## 1. Concepts before commands

### 1.1 The four layers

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

### 1.2 Why not just `runserver`?

Django's development server is single-threaded, performs no request
buffering, has no static file story when `DEBUG=False`, and prints
verbose tracebacks that are inappropriate for a shared deployment. It
is not designed to be exposed on a network.

`gunicorn` is a production WSGI server: preforked workers, request
queuing, timeouts, graceful restart. `nginx` sits in front to handle
TLS termination, static file serving, connection buffering, and to
shield the WSGI server from slow clients.

### 1.3 Why not systemd?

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

### 1.4 The two jobs of TLS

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

## 2. Prerequisites

### 2.1 Software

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

### 2.2 Assumed project layout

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

### 2.3 Port choices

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

## 3. One-time project preparation

### 3.1 Virtualenv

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

### 3.2 `settings.py` changes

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

### 3.3 Environment separation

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

### 3.4 Build the frontend (if applicable)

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

### 3.5 Collect static files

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

#### Static file conflicts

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

#### When to use `--clear`

`collectstatic` will not overwrite an existing file at a destination
path if it considers the sources unchanged. When you have changed which
app provides a file (e.g. reordered `INSTALLED_APPS`), force a clean
collection:

```bash
<venv>/bin/python manage.py collectstatic --noinput --clear
```

Use `--clear` sparingly — it wipes `staticfiles/` and re-copies
everything. Normal deployments do not need it.

### 3.6 Database migrations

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
