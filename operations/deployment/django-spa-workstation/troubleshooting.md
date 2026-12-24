# Troubleshooting

[Django and SPA deployment on a workstation](README.md)

## 9. Troubleshooting reference

Each entry: symptom → cause → diagnosis → fix.

### 9.1 `no such table: django_session`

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

### 9.2 `CSRF Failed: Origin checking failed`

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

### 9.3 Static files not loading (`/admin/` unstyled)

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

### 9.4 Browser 502 Bad Gateway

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

### 9.5 Browser 400 Bad Request

**Symptom:** Browser shows `Bad Request (400)`.

**Cause:** The `Host` header does not match `ALLOWED_HOSTS`.

**Diagnosis:** The IP or hostname in the browser URL is not in the
list. With `DEBUG=False`, Django refuses unrecognized hosts as a
security measure.

**Fix:** Add the hostname or IP to `ALLOWED_HOSTS` in the environment
and restart.

### 9.6 `nginx: [emerg] bind() to 0.0.0.0:5443 failed (98: Address already in use)`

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

### 9.7 `[emerg] unknown directive "ssl_certificate"`

**Cause:** nginx was compiled without SSL support.

**Diagnosis:**

```bash
nginx -V 2>&1 | grep -o with-http_ssl_module
```

Empty output means no SSL module.

**Fix:** Install the full `nginx` package from your distro's main
repositories. `nginx-light` and some minimal builds omit SSL.

### 9.8 Certificate rejected outright (no "proceed anyway" option)

**Cause:** The certificate lacks a `subjectAltName` entry for the
hostname or IP being accessed.

**Diagnosis:**

```bash
openssl x509 -in <cert>.pem -noout -text | grep -A1 "Subject Alternative Name"
```

If the output is missing or doesn't include the IP being used,
regenerate with `-addext "subjectAltName=IP:<ip>"` (see §4.1).

### 9.9 Browser warning appears every session (Chrome/Edge/Brave)

**Cause:** Normal — Chromium-derived browsers do not persist
exceptions for IP-based self-signed certs.

**Fix:** Use Firefox, which persists the exception permanently per
(host, port). Or move to a real cert (Options B–D in §4).

### 9.10 `WSGI app sent body bytes on a no-body response`

**Symptom:** A log line in gunicorn's output for HEAD requests.

**Cause:** Django's response for a HEAD request includes a body that
gunicorn strips per RFC 9110.

**Fix:** None needed. The request is answered correctly; the log line
is informational.

### 9.11 `django.db.utils.OperationalError: database is locked`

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

### 9.12 venv console scripts fail with "bad interpreter"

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
