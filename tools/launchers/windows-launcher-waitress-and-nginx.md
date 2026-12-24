---
title: Windows Launcher - Waitress and Nginx
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Windows Launcher - Waitress and Nginx

## Contents

- [File layout](#note-section-1)
- [1. `nginx.conf` (Windows)](#note-section-2)
- [2. `run-quiz.bat`](#note-section-3)
- [3. `stop-quiz.bat`](#note-section-4)
- [4. Usage](#note-section-5)
- [5. Desktop shortcut](#note-section-6)
- [6. Differences from the Linux launcher worth knowing](#note-section-7)
- [7. Common problems on Windows](#note-section-8)


Same architecture as the Linux launcher, but three things change:

1. **Application server is Waitress** (TCP on `127.0.0.1:8000`, not a unix socket).
2. **Nginx runs from its own install directory**, not from `$HOME`. It reads a config you pass via `-c`, using a prefix you pass via `-p`.
3. **Process cleanup uses `taskkill`**, not signals. No trap, no `wait -n`.

The batch file opens two separate console windows (one per service) so logs are visible, then a small `stop-quiz.bat` handles shutdown. This is the standard way Windows developers run this combination.

---

<a id="note-section-1"></a>

## File layout

Place these three files in your project:

```
<project>/backend/scripts/
├── run-quiz.bat
├── stop-quiz.bat
└── nginx.conf
```

Nginx itself lives elsewhere (e.g. `C:\nginx`). The `.bat` references it by path.

---

<a id="note-section-2"></a>

## 1. `nginx.conf` (Windows)

Save as `<project>/backend/scripts/nginx.conf`:

```nginx
worker_processes 1;
daemon off;
pid logs/nginx.pid;
error_log logs/nginx-error.log warn;

events {
    worker_connections 512;
}

http {
    include mime.types;
    default_type application/octet-stream;
    access_log logs/nginx-access.log;

    sendfile on;
    keepalive_timeout 65;
    client_max_body_size 50M;

    # TLS
    ssl_certificate     C:/path/to/project/backend/cert/quiz/quiz.pem;
    ssl_certificate_key C:/path/to/project/backend/cert/quiz/quiz.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 1h;
    ssl_prefer_server_ciphers off;

    # gzip
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_types text/plain text/css application/json application/javascript
               text/xml application/xml image/svg+xml;
    gzip_min_length 1024;

    upstream quiz_backend {
        server 127.0.0.1:8000;
    }

    server {
        listen 5443 ssl;
        server_name _;

        location /assets/ {
            alias C:/path/to/project/frontend/dist/assets/;
            access_log off;
            add_header Cache-Control "public, max-age=2592000, immutable" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location /static/ {
            alias C:/path/to/project/backend/staticfiles/;
            access_log off;
            add_header Cache-Control "public, max-age=2592000, immutable" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location /media/ {
            alias C:/path/to/project/backend/media/;
            access_log off;
            add_header Cache-Control "public, max-age=604800" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location / {
            proxy_pass http://quiz_backend;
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

**Edit the three "C:/path/to/project/..." lines** to match your actual project location. Use **forward slashes** even on Windows — nginx requires them in config paths. The path with spaces (`IT Projects`) is fine; nginx handles spaces in `alias`/`ssl_certificate` values.

`include mime.types;` and `logs/...` are relative to nginx's prefix (set on the command line with `-p C:\nginx`).

---

<a id="note-section-3"></a>

## 2. `run-quiz.bat`

Save as `<project>/backend/scripts/run-quiz.bat`:

```bat
@echo off
setlocal EnableExtensions

REM ============================================================
REM  Quiz launcher for Windows
REM  Starts Waitress and Nginx in separate windows.
REM  Close those windows (or run stop-quiz.bat) to stop.
REM ============================================================

REM -- Resolve project root from this script's location --
REM    The script is at <project>\backend\scripts\run-quiz.bat
set "SCRIPT_DIR=%~dp0"
pushd "%SCRIPT_DIR%..\.."
set "PROJECT_DIR=%CD%"
popd

set "BACKEND_DIR=%PROJECT_DIR%\backend"
set "FRONTEND_DIR=%PROJECT_DIR%\frontend"
set "VENV=%PROJECT_DIR%\venv"

REM -- Adjust if nginx lives elsewhere --
set "NGINX_DIR=C:\nginx"

REM -- Ports / tuning --
set "HTTPS_PORT=5443"
set "WAITRESS_PORT=8000"
set "THREADS=4"

REM -- Config paths --
set "NGINX_CONF=%SCRIPT_DIR%nginx.conf"
set "CERT_PEM=%BACKEND_DIR%\cert\quiz\quiz.pem"

REM ============================================================
REM  Sanity checks
REM ============================================================

if not exist "%BACKEND_DIR%\manage.py" (
    echo [ERROR] %BACKEND_DIR%\manage.py not found.
    goto :fail
)
if not exist "%VENV%\Scripts\waitress-serve.exe" (
    echo [ERROR] waitress-serve.exe not found in "%VENV%\Scripts".
    echo         Install with: "%VENV%\Scripts\pip" install waitress
    goto :fail
)
if not exist "%NGINX_DIR%\nginx.exe" (
    echo [ERROR] nginx.exe not found at "%NGINX_DIR%".
    echo         Download from https://nginx.org/en/download.html
    echo         and extract there, or edit NGINX_DIR in this file.
    goto :fail
)
if not exist "%NGINX_CONF%" (
    echo [ERROR] nginx.conf not found at "%NGINX_CONF%".
    goto :fail
)
if not exist "%CERT_PEM%" (
    echo [ERROR] TLS cert not found at "%CERT_PEM%".
    echo         See the deployment reference for the openssl command.
    goto :fail
)
if not exist "%BACKEND_DIR%\staticfiles\admin" (
    echo [ERROR] staticfiles not collected.
    echo         Run: cd /d "%BACKEND_DIR%" ^&^& "%VENV%\Scripts\python" manage.py collectstatic --noinput
    goto :fail
)
if not exist "%FRONTEND_DIR%\dist\index.html" (
    echo [ERROR] frontend not built.
    echo         Run: cd /d "%FRONTEND_DIR%" ^&^& pnpm build
    goto :fail
)

REM ============================================================
REM  Clean up any previous instances
REM ============================================================
taskkill /F /IM nginx.exe >nul 2>&1
taskkill /F /FI "WINDOWTITLE eq Quiz - Waitress" >nul 2>&1

REM ============================================================
REM  Banner
REM ============================================================
echo.
echo ============================================================
echo   Quiz launcher
echo   Project:  %PROJECT_DIR%
echo   Waitress: 127.0.0.1:%WAITRESS_PORT%  (%THREADS% threads)
echo   Nginx:    https://0.0.0.0:%HTTPS_PORT%
echo ============================================================
echo.

REM ============================================================
REM  Start Waitress in its own window
REM ============================================================
echo [1/3] Starting Waitress...
start "Quiz - Waitress" cmd /k "cd /d "%BACKEND_DIR%" && "%VENV%\Scripts\waitress-serve.exe" --listen=127.0.0.1:%WAITRESS_PORT% --threads=%THREADS% config.wsgi:application"

REM ============================================================
REM  Wait for Waitress to become responsive
REM ============================================================
echo [2/3] Waiting for Waitress to become ready...
set /a WAITED=0
:WAIT_WAITRESS
timeout /t 1 /nobreak >nul
set /a WAITED+=1
powershell -NoProfile -Command "try { Invoke-WebRequest -Uri 'http://127.0.0.1:%WAITRESS_PORT%/api/v1/health/' -UseBasicParsing -TimeoutSec 2 ^| Out-Null; exit 0 } catch { exit 1 }" >nul 2>&1
if %ERRORLEVEL% EQU 0 goto :WAITRESS_UP
if %WAITED% GEQ 30 (
    echo [ERROR] Waitress did not respond within 30 seconds.
    echo         Check the "Quiz - Waitress" window for errors.
    goto :fail
)
goto :WAIT_WAITRESS

:WAITRESS_UP
echo       Waitress is up.

REM ============================================================
REM  Start Nginx in its own window
REM ============================================================
echo [3/3] Starting Nginx...
start "Quiz - Nginx" cmd /k "cd /d "%NGINX_DIR%" && nginx.exe -c "%NGINX_CONF%" -p "%NGINX_DIR%" -g "daemon off;""

REM Give nginx a moment to bind or fail
timeout /t 2 /nobreak >nul

REM Verify it bound the port
powershell -NoProfile -Command "try { Invoke-WebRequest -Uri 'https://127.0.0.1:%HTTPS_PORT%/api/v1/health/' -UseBasicParsing -SkipCertificateCheck -TimeoutSec 2 ^| Out-Null; exit 0 } catch { exit 1 }" >nul 2>&1
if not %ERRORLEVEL% EQU 0 (
    echo [WARNING] Nginx does not appear to be answering on port %HTTPS_PORT%.
    echo          Check the "Quiz - Nginx" window for errors.
)

REM ============================================================
REM  Done
REM ============================================================
echo.
echo ============================================================
echo   Running.
echo.
echo   Open:  https://127.0.0.1:%HTTPS_PORT%
echo.
echo   Two windows are now open:
echo     "Quiz - Waitress"  -- application logs
echo     "Quiz - Nginx"     -- web server logs
echo.
echo   To stop: close both windows, or run stop-quiz.bat
echo ============================================================
echo.
pause
exit /b 0

:fail
echo.
pause
exit /b 1
```

**Edit the `NGINX_DIR` line** if nginx is not at `C:\nginx`. Everything else resolves from the script's own location.

The script is idempotent — running it while services are already up will kill the old ones and start fresh.

---

<a id="note-section-4"></a>

## 3. `stop-quiz.bat`

Save as `<project>/backend/scripts/stop-quiz.bat`:

```bat
@echo off
setlocal

echo Stopping Quiz services...

REM Nginx: kill by image name (nginx.exe is unique on this machine)
taskkill /F /IM nginx.exe >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo   Nginx stopped.
) else (
    echo   Nginx was not running.
)

REM Waitress: kill the window we launched
taskkill /F /FI "WINDOWTITLE eq Quiz - Waitress" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo   Waitress stopped.
) else (
    echo   Waitress was not running (or window title changed).
)

echo Done.
timeout /t 2 /nobreak >nul
```

Note: `taskkill /FI "WINDOWTITLE eq ..."` requires the exact title. If you rename the window in `run-quiz.bat`, update the string here too.

---

<a id="note-section-5"></a>

## 4. Usage

**Start everything:**

```cmd
cd /d "C:\path\to\project\backend\scripts"
run-quiz.bat
```

Or double-click `run-quiz.bat` in File Explorer.

**What you get:**

- A launcher window that prints status and instructions, then pauses.
- A `Quiz - Waitress` window showing the app's log output.
- A `Quiz - Nginx` window showing web server log output.

**Stop everything** — either:

- Close the two `Quiz - *` windows manually, or
- Run `stop-quiz.bat`.

Pressing a key in the launcher window closes only the launcher; the services keep running.

---

<a id="note-section-6"></a>

## 5. Desktop shortcut

Create a shortcut on the desktop or in the Start Menu:

1. Right-click the desktop → **New → Shortcut**.
2. Path: `"C:\path\to\project\backend\scripts\run-quiz.bat"`.
3. Name: **Quiz**.
4. Right-click the shortcut → **Properties** → **Change Icon** if you want a custom one.
5. Optional: in **Properties**, set **Run: Minimized** so the launcher window doesn't steal focus. The two service windows still appear.

`run-quiz.bat` is fine to double-click; `%~dp0` handles finding the project root regardless of the current working directory.

---

<a id="note-section-7"></a>

## 6. Differences from the Linux launcher worth knowing

| Concern | Linux | Windows |
|---|---|---|
| Application server | gunicorn (pre-forked workers) | Waitress (threaded) |
| Concurrency unit | `--workers N` | `--threads N` |
| Socket type | unix socket file | TCP `127.0.0.1:8000` |
| Process cleanup | `kill $PID`, `trap` | `taskkill /F /IM` or `/FI "WINDOWTITLE eq ..."` |
| Stdout from services | Streams to launcher terminal | Two separate windows |
| Nginx config path | Under `$HOME/.config/...` | Alongside the `.bat`, referenced by `-c` |
| Nginx prefix | `-p "$RUNTIME_DIR"` | `-p "%NGINX_DIR%"` (so `mime.types` and `logs/` resolve) |
| `daemon off;` | Same | Same |

The `SECURE_PROXY_SSL_HEADER` and `CSRF_TRUSTED_ORIGINS` settings on the Django side apply identically — the browser sends the same `Origin` header, nginx forwards the same `X-Forwarded-Proto`, Django does the same comparison. No Django changes are needed between Linux and Windows.

---

<a id="note-section-8"></a>

## 7. Common problems on Windows

**`[ERROR] waitress-serve.exe not found`**
Install Waitress into the same venv: `"%VENV%\Scripts\pip" install waitress`.

**Nginx window opens and immediately closes**
Nginx config has a syntax error. From a command prompt:
```cmd
cd /d C:\nginx
nginx.exe -c "C:\path\to\project\backend\scripts\nginx.conf" -p C:\nginx -t
```
The `-t` flag validates the config and prints the file and line of any error. Fix, then re-run the launcher.

**502 Bad Gateway**
Waitress isn't running, or nginx points at the wrong port. Check the `Quiz - Waitress` window is still open. Verify the port matches in `nginx.conf` (`proxy_pass`) and `run-quiz.bat` (`WAITRESS_PORT`).

**Static files 404**
The `alias` paths in `nginx.conf` use forward slashes and match the real directory layout. Double-check:
```cmd
dir C:\path\to\project\backend\staticfiles\admin\css\base.css
```
If the file doesn't exist, `collectstatic` needs to run.

**CSRF failures**
Same as Linux — add the Windows host URL (`https://127.0.0.1:5443`, `https://192.168.x.x:5443`) to `CSRF_TRUSTED_ORIGINS`, restart Waitress. Since the launcher opens a fresh Waitress window, just close it and re-run `run-quiz.bat`.

**Nginx "bind() failed"**
Another process is on 5443. Find it:
```cmd
netstat -ano | findstr :5443
```
Then `taskkill /F /PID <pid>` the offender, or change `HTTPS_PORT` in both `nginx.conf` and `run-quiz.bat`.

**Firewall prompt on first run**
Windows will ask whether to allow `nginx.exe` and `python.exe` to accept inbound connections. Allow both for the network profile you're using (Private for a home/hospital LAN, Public if you're exposing to the internet).
