# Launcher script and desktop integration

[Django and SPA deployment on a workstation](README.md)

## 5. The launcher script

### 5.1 Design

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

### 5.2 Why user-owned nginx

nginx normally runs as root because it binds port 80/443 and writes to
`/var/log`, `/var/run`. Neither is required:

- **High ports** (≥1024) can be bound by any user. Use 5443 instead of
  443 and forward externally.
- **Logs, PID, temp dirs** can all be configured to live under
  `$HOME/.config/<app>/run/`. The `nginx.conf` in this guide does
  exactly that.

The trade-off: the machine's system `nginx.service` must be stopped or
configured not to bind the same port.

### 5.3 Why a unix socket for gunicorn

Two reasons:

1. **No TCP port consumed.** Nothing to collide with, nothing to
   firewall between nginx and gunicorn.
2. **Permissions.** The socket can be created mode `0600` by the user
   running gunicorn; only processes as that user can connect.

**Important:** the socket path must not contain spaces. nginx's
`upstream { server unix:...; }` directive does not reliably quote
socket paths. Place the socket under `$HOME/.config/<app>/run/` or
`/tmp/`, both of which have no spaces.

### 5.4 The launcher script

See the accompanying `launcher.sh` in Appendix A. Copy it, adjust the
variables at the top to match your project, and place it under version
control inside the project tree (e.g. `<project-root>/backend/scripts/`).

### 5.5 The nginx configuration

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

## 6. Desktop integration

### 6.1 The path-with-spaces problem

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

### 6.2 The `.desktop` file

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

### 6.3 Alternative: user systemd unit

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
