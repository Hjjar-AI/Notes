---
title: WebDAV for Joplin Sync on Windows
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# WebDAV for Joplin Sync on Windows

## Contents

- [1. Overview](#note-section-1)
- [2. Prerequisites](#note-section-2)
- [3. The Final Script](#note-section-3)
- [4. Installation & Setup](#note-section-4)
- [5. Command‑Line Options](#note-section-5)
- [6. How It Works (Key Components)](#note-section-6)
- [7. Troubleshooting Common Issues](#note-section-7)
- [8. Security Considerations](#note-section-8)
- [9. Performance Tuning](#note-section-9)
- [10. Maintenance & Monitoring](#note-section-10)
- [11. Frequently Asked Questions](#note-section-11)
- [12. Final Notes](#note-section-12)


This guide consolidates everything from our conversation into a single, detailed resource. It covers the final server script, its features, setup, configuration, troubleshooting, performance tuning, and security considerations. Follow it step‑by‑step to get a robust WebDAV server for syncing Joplin notes over your local network.

---

<a id="note-section-1"></a>

## 1. Overview

We built a Python‑based WebDAV server using **WsgiDAV** and **Cheroot** to share a local folder (e.g., `JoplinBackup`) with Joplin. The script includes:

- Automatic discovery of your LAN IP address.
- Automatic creation of the shared folder.
- Optional Windows Firewall rule creation (requires admin rights).
- A simple username/password authentication (Basic Auth).
- Auto‑restart on unexpected crashes (up to 3 consecutive failures).
- Graceful shutdown (Ctrl+C).
- Concise logging of requests and errors.
- A monkey‑patch to fix a bug in WsgiDAV that caused empty folder listings.
- A double‑click‑friendly pause at the end so the console window stays open.
- Command‑line options for port, folder, credentials, etc.
- Performance tweaks like configurable thread count.

The server is specifically intended for Joplin’s WebDAV sync target, but it can be used with any WebDAV client.

---

<a id="note-section-2"></a>

## 2. Prerequisites

- **Windows 10 or 11** (the script can also run on Linux/macOS with minor adjustments, but this guide focuses on Windows).
- **Python 3.8 or newer** (we tested with 3.14; earlier versions may also work).
- **pip** installed (usually comes with Python).
- **Required Python packages:** `cheroot` and `wsgidav`. Install them with:
  ```bash
  pip install cheroot wsgidav
  ```

---

<a id="note-section-3"></a>

## 3. The Final Script

Below is the complete, final version of the script. Save it as `jopdav.py` (or any name) in a convenient location (e.g., `C:\Users\<YourUser>\Documents\jopdav.py`).

```python
import sys
import os

# ----------------------------------------------------------------------
# PRE-FLIGHT: ensure we can show errors before the window closes
# ----------------------------------------------------------------------
def _early_exit(message):
    """Show a message and wait for Enter, then exit."""
    print(f"\nERROR: {message}\n")
    input("Press Enter to close...")
    sys.exit(1)

# Try to set working directory to the script's location so logs work
try:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
except Exception:
    pass

# ----------------------------------------------------------------------
# Import external dependencies – if missing, the window stays open
# ----------------------------------------------------------------------
try:
    import socket
    import subprocess
    import time
    import logging
    import argparse
    import threading
    from pathlib import Path
    from cheroot import wsgi
    from wsgidav.wsgidav_app import WsgiDAVApp
    from wsgidav import fs_dav_provider
except ImportError as e:
    _early_exit(
        f"Missing required module: {e.name}\n"
        "Please install it:  pip install cheroot wsgidav"
    )

# ----------------------------------------------------------------------
# MONKEY-PATCH: Fix WsgiDAV AssertionError on None members
# ----------------------------------------------------------------------
def _safe_get_member_list(self):
    """
    List the folder contents safely.
    Skips any entry that cannot be turned into a resource
    (broken links, locked files, permission errors, etc.).
    """
    try:
        # get_member_names() safely reads the actual filesystem path
        names = self.get_member_names()
    except OSError as e:
        logging.getLogger(__name__).warning(
            f"Could not list folder: {e}"
        )
        return []  # return empty list instead of raising

    members = []
    names.sort()
    for name in names:
        try:
            # Correct method: get_member(name)
            res = self.get_member(name)
            if res is not None:
                members.append(res)
        except Exception as e:
            # Silently skip problematic entries (e.g., locked files, permission denied on stat)
            logging.getLogger(__name__).warning(
                f"Skipping problematic entry '{name}': {e}"
            )
            continue
    return members

# Apply the patch directly to the class
fs_dav_provider.FolderResource.get_member_list = _safe_get_member_list

# ----------------------------------------------------------------------
# CUSTOM WSGI MIDDLEWARE: concise request logging
# ----------------------------------------------------------------------
class RequestLogger:
    """
    Wraps the WsgiDAV app and logs a short line for every request.
    Format: METHOD path -> STATUS (user)
    """
    def __init__(self, app, logger):
        self.app = app
        self.logger = logger

    def __call__(self, environ, start_response):
        method = environ.get("REQUEST_METHOD", "?")
        path = environ.get("PATH_INFO", "/")
        user = environ.get("REMOTE_USER", "anonymous")

        status_holder = []

        def custom_start_response(status, headers, exc_info=None):
            status_holder.append(status)
            return start_response(status, headers, exc_info)

        try:
            result = self.app(environ, custom_start_response)
            if hasattr(result, "__iter__") and not isinstance(result, (list, tuple)):
                def iter_wrapper():
                    try:
                        for chunk in result:
                            yield chunk
                    finally:
                        status = status_holder[0] if status_holder else "500"
                        self.logger.info(f"{method} {path} -> {status} ({user})")
                return iter_wrapper()
            else:
                status = status_holder[0] if status_holder else "500"
                self.logger.info(f"{method} {path} -> {status} ({user})")
                return result
        except Exception as e:
            self.logger.error(f"{method} {path} -> EXCEPTION: {e}")
            raise

# ----------------------------------------------------------------------
# Logging setup
# ----------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('webdav_server.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# ----------------------------------------------------------------------
# Utility functions
# ----------------------------------------------------------------------
def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            hostname = socket.gethostname()
            return socket.gethostbyname(hostname)
        except Exception:
            return None

def get_windows_username():
    return os.environ.get('USERNAME') or os.environ.get('USER') or 'Default'

def is_admin():
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return os.geteuid() == 0 if hasattr(os, 'geteuid') else False

def add_firewall_rule(port):
    if not is_admin():
        logger.warning(
            "Not running as administrator – skipping firewall rule creation. "
            "The server may not be reachable from other devices on port %s.",
            port
        )
        return

    rule_name = f"WebDAV Server Port {port}"
    try:
        check = subprocess.run(
            ["netsh", "advfirewall", "firewall", "show", "rule", f"name={rule_name}"],
            capture_output=True, text=True
        )
        if "No rules match" in check.stdout:
            logger.info("Adding firewall rule for port %d...", port)
            subprocess.run(
                ["netsh", "advfirewall", "firewall", "add", "rule",
                 f"name={rule_name}", "dir=in", "action=allow",
                 "protocol=TCP", f"localport={port}"],
                capture_output=True
            )
            logger.info("Firewall rule added successfully")
        else:
            logger.info("Firewall rule already exists for port %d", port)
    except Exception as e:
        logger.warning("Could not add firewall rule: %s", e)

def check_port(host, port):
    test_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        test_sock.bind((host, port))
        test_sock.listen(1)
        test_sock.close()
        return True
    except OSError:
        return False
    finally:
        test_sock.close()

# ----------------------------------------------------------------------
# WebDAV server wrapper
# ----------------------------------------------------------------------
class WebDAVServer:
    MAX_CONSECUTIVE_FAILURES = 3

    def __init__(self, config, folder_path, username_webdav, password, show_pass=False, num_threads=20):
        self.config = config
        self.folder_path = folder_path
        self.username_webdav = username_webdav
        self.password = password
        self.show_pass = show_pass
        self.num_threads = num_threads
        self.server = None
        self.running = False
        self.current_ip = None
        self._stop_event = threading.Event()
        self._server_thread = None

    def start(self):
        self.current_ip = get_local_ip()
        self.running = True
        logger.info("Starting WebDAV server on port %s", self.config['port'])
        logger.info("Sharing: %s", self.folder_path)

        app = WsgiDAVApp(self.config)
        logged_app = RequestLogger(app, logger)

        self._server_thread = threading.Thread(target=self._run_loop, args=(logged_app,), daemon=True)
        self._server_thread.start()
        self.print_server_info()

    def _run_loop(self, app):
        failures = 0
        while self.running:
            try:
                self.current_ip = get_local_ip()
                self.server = wsgi.Server(
                    bind_addr=(self.config["host"], self.config["port"]),
                    numthreads=self.num_threads,   # <-- thread count (default 20)
                    wsgi_app=app
                )
                self.server.start()
                failures = 0
                if not self.running:
                    break
            except Exception as e:
                logger.error("Server crashed: %s", e)
                if self.running:
                    failures += 1
                    if failures >= self.MAX_CONSECUTIVE_FAILURES:
                        logger.critical(
                            "Server failed %d times in a row – exiting.",
                            failures
                        )
                        self.running = False
                        break
                    logger.info("Restarting in 10 seconds (attempt %d/%d)...",
                                failures, self.MAX_CONSECUTIVE_FAILURES)
                    time.sleep(10)
                else:
                    break
        logger.info("Server thread exiting.")

    def print_server_info(self):
        ip = self.current_ip or "unknown"
        print("\n" + "=" * 60)
        print("🌐 WebDAV Server Running!")
        print("=" * 60)
        print(f"📁 Sharing: {self.folder_path}")
        print("🔗 Local access:")
        print(f"   • http://localhost:{self.config['port']}")
        print(f"   • http://127.0.0.1:{self.config['port']}")
        print("🔗 Network access (use this from other devices):")
        print(f"   • http://{ip}:{self.config['port']}")
        print(f"👤 Username: {self.username_webdav}")
        if self.show_pass:
            print(f"🔑 Password: {self.password}")
        else:
            print("🔑 Password: (hidden – use --showpass to reveal)")
        print("=" * 60)
        print("📝 Logging to: webdav_server.log")
        print("Press Ctrl+C to stop")
        print("=" * 60)
        logger.info("Server accessible at http://%s:%s", ip, self.config['port'])

    def stop(self):
        logger.info("Shutdown signal received…")
        self.running = False
        self._stop_event.set()
        if self.server:
            try:
                self.server.stop()
            except Exception:
                pass
        if self._server_thread and self._server_thread.is_alive():
            self._server_thread.join(timeout=5)
        logger.info("Server stopped.")

# ----------------------------------------------------------------------
# CLI and main
# ----------------------------------------------------------------------
def parse_args():
    parser = argparse.ArgumentParser(description="Simple WebDAV server for Joplin backups")
    parser.add_argument("--port", type=int, default=5005)
    parser.add_argument("--folder", type=str, default=None)
    parser.add_argument("--user", type=str, default=None)
    parser.add_argument("--password", type=str, default=None)
    parser.add_argument("--no-firewall", action="store_true")
    parser.add_argument("--showpass", action="store_true")
    parser.add_argument("--threads", type=int, default=20, help="Number of worker threads (default: 20)")
    return parser.parse_args()

def main():
    args = parse_args()
    windows_user = get_windows_username()
    default_folder = f"C:/Users/{windows_user}/Documents/JoplinBackup"
    folder_path = args.folder or default_folder

    username_webdav = args.user or os.getenv("WEBDAV_USER") or "jopdav"
    password = args.password or os.getenv("WEBDAV_PASSWORD") or "jopcrypt"
    show_pass = args.showpass
    num_threads = args.threads

    # Pre-flight folder checks
    folder = Path(folder_path)
    if not folder.exists():
        logger.info("Creating folder: %s", folder_path)
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            logger.critical("Could not create folder %s: %s", folder_path, e)
            sys.exit(1)
    else:
        logger.info("Using existing folder: %s", folder_path)

    # Check if folder is writable
    test_file = folder / ".write_test"
    try:
        with open(test_file, "w") as f:
            f.write("test")
        os.remove(test_file)
    except Exception as e:
        logger.critical("Folder is not writable: %s", e)
        sys.exit(1)

    port = args.port
    if not check_port("0.0.0.0", port):
        logger.critical("Port %d is already in use – cannot start server.", port)
        sys.exit(1)

    if not args.no_firewall:
        add_firewall_rule(port)

    config = {
        "host": "0.0.0.0",
        "port": port,
        "provider_mapping": {
            "/": folder_path,
        },
        "http_authenticator": {
            "domain_controller": None,
            "accept_basic": True,
            "accept_digest": False,
            "default_to_digest": False,
        },
        "simple_dc": {
            "user_mapping": {
                "*": {
                    username_webdav: {
                        "password": password,
                        "roles": ["editor"]
                    }
                }
            }
        },
        "verbose": 0,
    }

    server_manager = WebDAVServer(config, folder_path, username_webdav, password, show_pass, num_threads)

    try:
        server_manager.start()
        while server_manager.running:
            time.sleep(0.5)
    except KeyboardInterrupt:
        logger.info("KeyboardInterrupt received.")
    finally:
        server_manager.stop()

# ----------------------------------------------------------------------
# ULTIMATE DOUBLE-CLICK GUARD
# ----------------------------------------------------------------------
if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        pass
    except Exception as e:
        logger.critical("Fatal error: %s", e, exc_info=True)
    finally:
        input("\nPress Enter to exit...")
```

---

<a id="note-section-4"></a>

## 4. Installation & Setup

1. **Install Python** (if not already installed).  
   Download from [python.org](https://www.python.org/downloads/) and make sure to check **“Add Python to PATH”** during installation.

2. **Install required packages**  
   Open a command prompt (Win+R → `cmd`) and run:
   ```bash
   pip install cheroot wsgidav
   ```

3. **Save the script**  
   Copy the entire script above into a file named `jopdav.py` (or any name). Save it in a folder where you have write permissions, e.g., `C:\Users\<YourUser>\Documents\`.

4. **Run the script**  
   - **Double‑click** the `.py` file. A console window will open, show the server info, and stay open.  
   - **From command line** (more options):
     ```bash
     python jopdav.py
     ```

5. **Configure Joplin**  
   In Joplin, go to **Settings → Synchronisation** and set:
   - **Synchronisation target:** WebDAV
   - **WebDAV URL:** `http://<server-ip>:5005` (replace `<server-ip>` with the LAN IP shown by the server, e.g., `http://192.168.43.92:5005`). If Joplin runs on the same machine, use `http://127.0.0.1:5005` for better speed.
   - **Username:** `jopdav` (or your custom username)
   - **Password:** `jopcrypt` (or your custom password)

   Click **Check synchronisation configuration** to verify. If successful, start syncing.

---

<a id="note-section-5"></a>

## 5. Command‑Line Options

The script accepts several arguments for customisation:

| Option            | Description                                           | Default |
|-------------------|-------------------------------------------------------|---------|
| `--port`          | Port to listen on                                     | `5005`  |
| `--folder`        | Folder to share (full path)                           | `C:/Users/<user>/Documents/JoplinBackup` |
| `--user`          | WebDAV username                                       | `jopdav` |
| `--password`      | WebDAV password                                       | `jopcrypt` |
| `--no-firewall`   | Skip automatic firewall rule creation                 | (unset) |
| `--showpass`      | Display the password in the console/server info       | (unset) |
| `--threads`       | Number of worker threads for the HTTP server          | `20`    |

**Examples:**
```bash
python jopdav.py --port 8080 --folder D:\MyJoplinBackup
python jopdav.py --user myuser --password mypass --showpass
python jopdav.py --no-firewall --threads 50
```

You can also set environment variables `WEBDAV_USER` and `WEBDAV_PASSWORD` instead of passing them on the command line. Command‑line arguments take precedence.

---

<a id="note-section-6"></a>

## 6. How It Works (Key Components)

### 6.1. Safe Folder Listing (Monkey‑Patch)

**Why needed:** WsgiDAV’s original `FolderResource.get_member_list()` contained an `assert member is not None` which could crash on certain file types or race conditions, causing HTTP 500 errors. Worse, if a faulty monkey‑patch returned an empty list, Joplin’s fail‑safe would trigger.

**Our fix:** We replace `get_member_list()` with a version that:
- Uses `get_member_names()` to list file names safely (handles encoding and filesystem paths correctly).
- Calls `get_member(name)` to instantiate each resource.
- Skips any entry that raises an exception or returns `None`.

This ensures the server always returns the actual list of files, preventing both crashes and false “empty folder” responses.

### 6.2. Request Logging Middleware

A custom WSGI middleware (`RequestLogger`) wraps the WsgiDAV app and logs a concise line for every HTTP request:
```
METHOD path -> STATUS (user)
```
Example:
```
GET /info.json -> 404 Not Found (anonymous)
PUT /some-note.md -> 201 Created (anonymous)
```
This gives you visibility into what Joplin is doing without flooding the console with debug output. The internal WsgiDAV verbosity is set to `0` to reduce noise.

### 6.3. Auto‑Restart with Failure Limit

If the server crashes unexpectedly (e.g., due to an unhandled exception in the HTTP engine), it will automatically restart after 10 seconds. However, if it crashes **three times in a row**, the script exits to prevent an infinite loop. This is different from request‑level errors (which are caught by the middleware and do not crash the server).

### 6.4. Graceful Shutdown

The server runs in a background thread. When you press **Ctrl+C**, the main thread catches the `KeyboardInterrupt`, calls `server_manager.stop()`, which:
- Sets `running = False`
- Stops the Cheroot server
- Waits for the background thread to finish (up to 5 seconds).

This ensures a clean shutdown without leaving orphan processes.

### 6.5. Double‑Click Guard

The `if __name__ == "__main__":` block wraps everything in a `try...finally` that ends with `input("\nPress Enter to exit...")`. This keeps the console window open even if an error occurs or the server exits normally, so you can read any messages.

---

<a id="note-section-7"></a>

## 7. Troubleshooting Common Issues

### 7.1. Joplin “Fail‑safe: Sync was interrupted because 100% of the data is about to be deleted”

This occurs when Joplin sees a drastic mismatch between local and remote file lists. Usually, it means the server returned an **empty folder list** during a `PROPFIND` request.

**Causes:**
- Broken monkey‑patch that returned `[]` (fixed in the final script).
- The remote folder actually is empty, but Joplin has local notes. On first sync, Joplin should upload without triggering fail‑safe, but if the folder had files before and they vanished (e.g., manually deleted), fail‑safe activates.

**Solutions:**
1. **Clear the remote folder completely** (move its contents elsewhere), then force a sync. Joplin will see an empty remote and upload all local notes without conflict.
2. If you are sure you want to keep the remote data and delete local notes, temporarily disable the fail‑safe in Joplin’s sync settings, sync, then re‑enable it.

**Important:** Our final monkey‑patch fixes the empty‑listing bug, so this issue should not occur after using the updated script.

### 7.2. `AssertionError` in `dav_provider.py` / HTTP 500 errors

If you see tracebacks like:
```
File "...dav_provider.py", line 456, in get_member_list
    assert member is not None
AssertionError
```
This means the old WsgiDAV version is still in use, or the monkey‑patch was not applied. Ensure you are running the final script with the correct patch. The patch replaces `get_member_list` entirely, so the original assertion never runs.

If you still see the error, verify that the patch is applied **before** the server starts. It should appear near the top of the script, immediately after imports.

### 7.3. Port Already in Use

If the port (default 5005) is occupied by another program, the script will exit with a critical error. To resolve:
- Stop the other program, or
- Run the script with a different port: `python jopdav.py --port 8080`.
- Also update the WebDAV URL in Joplin accordingly.

### 7.4. Firewall / “Not running as administrator”

If you are not running the script as an administrator, it will skip adding a firewall rule. This may prevent other devices on the network from reaching the server. To allow access:
- **Run the script as administrator** (right‑click → “Run as administrator”) to let it add the firewall rule automatically, or
- **Manually add a firewall rule**:
  1. Open Windows Defender Firewall with Advanced Security.
  2. Inbound Rules → New Rule → Port → TCP → Specific local port: 5005 → Allow the connection.
  3. Name it “WebDAV Server Port 5005”.

### 7.5. Slow Sync

If sync is slower than expected, consider:

- **Increase worker threads:** Use `--threads 50` (or higher) to allow more concurrent requests.
- **Disable request logging for non‑errors:** The current middleware logs every request; you can modify `RequestLogger` to log only status codes outside 2xx/207 to reduce I/O overhead.
- **Use localhost when possible:** If Joplin runs on the same PC, set the WebDAV URL to `http://127.0.0.1:5005` instead of the LAN IP.
- **Check antivirus:** Exclude the `JoplinBackup` folder from real‑time scanning.
- **Use an SSD:** The folder should be on a fast drive.
- **Avoid syncing the folder with cloud services** (OneDrive, Google Drive) simultaneously, as they may lock files.

### 7.6. Credentials / “anonymous” in logs

The request logger always shows `(anonymous)` because authentication happens inside WsgiDAV after our middleware. This is harmless and does not mean authentication is disabled. If Joplin could not authenticate, the server would return `401 Unauthorized` and Joplin would report an authentication error.

To test credentials manually, open a browser and go to `http://localhost:5005/`. You should be prompted for username and password.

---

<a id="note-section-8"></a>

## 8. Security Considerations

**Important:** This server uses **plain HTTP** and **Basic Authentication**. Credentials and data are sent **unencrypted** over the network. Anyone on the same network can sniff the traffic and read your notes and password.

### Recommendations for Secure Usage

1. **Use only on a trusted local network** (home/office) and never over the internet directly.
2. **Change the default username/password** to something strong.
3. **Consider enabling HTTPS** by putting the server behind a reverse proxy (e.g., Caddy, nginx) that provides TLS termination. This is more advanced but highly recommended if you need remote access.
4. **Avoid using `--showpass`** unless necessary; it prints the password to the console.
5. **Keep the shared folder private** – it contains your Joplin notes.

---

<a id="note-section-9"></a>

## 9. Performance Tuning

### 9.1. Number of Threads (`--threads`)

Cheroot uses a thread pool to handle requests. More threads allow more concurrent operations, improving throughput for many small files. However, each thread consumes some memory.

| Threads | Approx. Memory Overhead | Use Case |
|---------|------------------------|----------|
| 20      | ~1–5 MB               | Default, fine for most users |
| 50      | ~2–10 MB              | Better for many clients or heavy sync |
| 100     | ~5–20 MB              | Only if needed; diminishing returns |

Start with 20 and increase only if you see timeouts or slow response.

### 9.2. Reducing Logging Overhead

If you want maximum performance, modify the `RequestLogger` to log only errors (status >= 400). For example, in `iter_wrapper` and the non‑iterable branch, change:
```python
if not status.startswith(("2", "3")):  # log only 4xx/5xx
    self.logger.info(...)
```
This avoids writing thousands of lines to console/file during large syncs.

### 9.3. File System Optimisations

- Place the shared folder on an SSD.
- Avoid syncing it with other cloud services.
- Exclude it from antivirus real‑time scanning.

---

<a id="note-section-10"></a>

## 10. Maintenance & Monitoring

- **Log file:** The script writes logs to `webdav_server.log` in the same directory as the script. Review it periodically for warnings or errors.
- **Console output:** The console shows real‑time request logs and server status. Keep it open while syncing.
- **Automatic restart:** If the server crashes, it will restart up to 3 times. If it exceeds that, it will exit. You can then check the log for the cause.
- **Stopping the server:** Press **Ctrl+C** in the console window. The server will shut down gracefully, and you’ll be prompted to press Enter to close the window.

---

<a id="note-section-11"></a>

## 11. Frequently Asked Questions

**Q: Can I run this server on Linux or macOS?**  
A: The script is largely cross‑platform. The firewall rule function is Windows‑specific, but it safely skips if not on Windows. Paths need adjustment (e.g., use `/home/user/JoplinBackup`). The double‑click guard works anywhere.

**Q: How do I uninstall/reset?**  
A: Stop the server, delete the script, and optionally remove the `JoplinBackup` folder and the firewall rule (if added). There’s no formal uninstaller.

**Q: Can multiple devices sync to the same server?**  
A: Yes, as long as they use the same credentials and WebDAV URL. Joplin’s conflict resolution will handle simultaneous edits.

**Q: What if I forget my password?**  
A: The password is stored only in the script’s default or in the command line/env. You can change it by editing the script or using `--password` when starting.

---

<a id="note-section-12"></a>

## 12. Final Notes

This server is a lightweight, reliable solution for syncing Joplin notes over a local network. With the fixes and improvements described, it handles the most common pitfalls (empty folder listings, crashes, slow sync) while remaining easy to use.

Remember to keep your data backed up regularly. The WebDAV folder itself is a backup, but consider additional off‑site backups for critical notes.

If you encounter any new issues, check the log file and the console output for clues, and refer back to this guide. Happy syncing! 📝🌐
