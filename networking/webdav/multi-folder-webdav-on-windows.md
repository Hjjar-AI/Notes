---
title: Multi-Folder WebDAV on Windows
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Multi-Folder WebDAV on Windows

## Contents

- [**1. Introduction**](#note-section-1)
- [**2. Prerequisites**](#note-section-2)
- [**3. Installation of Required Packages**](#note-section-3)
- [**4. Creating the WebDAV Server Script**](#note-section-4)
- [**5. Running the Server**](#note-section-5)
- [**6. Configuring Windows Firewall (Detailed Explanation)**](#note-section-6)
- [**7. Accessing the Server from Other Devices**](#note-section-7)
- [**8. Setting Up Joplin (or Any WebDAV Client)**](#note-section-8)
- [**9. Multiple Folders / Applications**](#note-section-9)
- [**10. Handling IP Changes and Network Stability**](#note-section-10)
- [**11. Resource Consumption**](#note-section-11)
- [**12. Security Considerations**](#note-section-12)
- [**13. Troubleshooting**](#note-section-13)
- [**14. Limitations**](#note-section-14)
- [**15. Alternative Hosting Options**](#note-section-15)
- [**16. Conclusion**](#note-section-16)


This guide provides a detailed, step-by-step walkthrough for creating a lightweight, always-on WebDAV server using Python and WsgiDAV. It is tailored for Windows but the core concepts apply to other platforms with minor adjustments. The server can host multiple independent folders (e.g., one for Joplin notes, one for general documents) and is accessible via IP address and port, no domain required.

---

<a id="note-section-1"></a>

## **1. Introduction**

**WebDAV** (Web Distributed Authoring and Versioning) is a protocol that allows you to manage files on a remote server over HTTP. It is widely used by note-taking apps like Joplin, file managers, and backup tools to synchronise files.

**WsgiDAV** is a Python-based WebDAV server that is simple to set up, cross-platform, and highly configurable. It can serve multiple folders from one instance, handle authentication, and run reliably for personal use.

In this guide, you will:

- Install the necessary software.
- Create a single Python script that starts a WebDAV server with two separate shares (for notes and documents).
- Configure Windows Firewall to allow access from other devices.
- Connect from Joplin or any WebDAV client using the server’s IP address and port.
- Understand resource usage, limitations, and best practices.

---

<a id="note-section-2"></a>

## **2. Prerequisites**

Before starting, ensure you have:

- **Python 3.8 or newer** installed on your Windows machine.  
  Download from [python.org](https://python.org). During installation, check **“Add Python to PATH”**.
- Basic familiarity with the command line (Command Prompt or PowerShell).
- Administrator rights (for firewall rule creation).

---

<a id="note-section-3"></a>

## **3. Installation of Required Packages**

Open Command Prompt or PowerShell and run:

```bash
pip install wsgidav cheroot
```

- `wsgidav` – The WebDAV server library.
- `cheroot` – A high-performance HTTP server used by WsgiDAV to handle network connections.

**Optional:** If you want to enable directory browsing in a web browser (not required for Joplin), install:

```bash
pip install jinja2
```

For this guide, the core two packages are sufficient.

---

<a id="note-section-4"></a>

## **4. Creating the WebDAV Server Script**

Below is a complete, ready-to-run Python script. It:

- Automatically detects your Windows username.
- Creates two backup folders under `Documents` (one for notes, one for documents).
- Adds a Windows Firewall rule for the chosen port (5005).
- Starts a WebDAV server that listens on all network interfaces (`0.0.0.0`).
- Serves two distinct URL paths:
  - `/notes` → `C:\Users\<YourName>\Documents\JoplinBackup`
  - `/docs`  → `C:\Users\<YourName>\Documents\DocBackup`
- Uses simple authentication: username `jopdav`, password `jopcrypt`.
- Includes automatic restart if the server crashes.
- Logs all important events to `webdav_server.log`.

Save the script as `webdav_server.py` (or any name you like) in a convenient location.

```python
import socket
import subprocess
import sys
import os
import time
import logging
from pathlib import Path
from cheroot import wsgi
from wsgidav.wsgidav_app import WsgiDAVApp

# ---------- Logging Setup ----------
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('webdav_server.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# ---------- Helper Functions ----------
def get_local_ip():
    """Return the local network IP address of this machine."""
    try:
        # Create a UDP socket to a public IP (does not actually send data)
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        try:
            hostname = socket.gethostname()
            return socket.gethostbyname(hostname)
        except:
            return None

def get_windows_username():
    """Get the current Windows username from environment variables."""
    return os.environ.get('USERNAME') or os.environ.get('USER') or 'Default'

def add_firewall_rule(port):
    """Add an inbound Windows Firewall rule for the given TCP port."""
    rule_name = f"WebDAV Server Port {port}"
    try:
        # Check if rule already exists
        check = subprocess.run(
            f'netsh advfirewall firewall show rule name="{rule_name}"',
            shell=True, capture_output=True, text=True
        )
        if "No rules match" in check.stdout:
            logger.info(f"Adding firewall rule for port {port}...")
            subprocess.run(
                f'netsh advfirewall firewall add rule name="{rule_name}" '
                f'dir=in action=allow protocol=TCP localport={port}',
                shell=True, capture_output=True
            )
            logger.info("Firewall rule added successfully")
        else:
            logger.info(f"Firewall rule already exists for port {port}")
    except Exception as e:
        logger.warning(f"Could not add firewall rule: {e}")
        logger.warning("Please add it manually using: "
                       f"netsh advfirewall firewall add rule name=\"{rule_name}\" dir=in action=allow protocol=TCP localport={port}")

# ---------- WebDAV Server Class ----------
class WebDAVServer:
    """Simple WebDAV server with auto-restart on crash."""

    def __init__(self, config, folder_paths, username_webdav, password):
        self.config = config
        self.folder_paths = folder_paths  # dict: URL path -> local folder
        self.username_webdav = username_webdav
        self.password = password
        self.server = None
        self.running = False
        self.current_ip = None

    def start(self):
        """Start the WebDAV server."""
        self.current_ip = get_local_ip()
        self.running = True
        logger.info(f"Starting WebDAV server on port {self.config['port']}")
        for share, path in self.folder_paths.items():
            logger.info(f"  {share} -> {path}")
        self._run_server()

    def _run_server(self):
        """Run the server loop with auto-restart."""
        while self.running:
            try:
                self.current_ip = get_local_ip()
                app = WsgiDAVApp(self.config)
                self.server = wsgi.Server(
                    bind_addr=(self.config["host"], self.config["port"]),
                    wsgi_app=app
                )
                self.print_server_info()
                self.server.start()  # Blocks until server stops
            except KeyboardInterrupt:
                self.running = False
                break
            except Exception as e:
                logger.error(f"Server crashed: {e}")
                if self.running:
                    logger.info("Restarting in 10 seconds...")
                    time.sleep(10)
                else:
                    break

    def print_server_info(self):
        """Display connection information."""
        print("\n" + "=" * 60)
        print("🌐 WebDAV Server Running!")
        print("=" * 60)
        for share, path in self.folder_paths.items():
            print(f"📁 Share '{share}': {path}")
        print(f"🔗 Local access:")
        print(f"   • http://localhost:{self.config['port']}")
        print(f"   • http://127.0.0.1:{self.config['port']}")
        print(f"🔗 Network access (use this from other devices):")
        print(f"   • http://{self.current_ip}:{self.config['port']}")
        print(f"👤 Username: {self.username_webdav}")
        print(f"🔑 Password: {self.password}")
        print("=" * 60)
        print("📝 Logging to: webdav_server.log")
        print("Press Ctrl+C to stop")
        print("=" * 60)
        logger.info(f"Server accessible at http://{self.current_ip}:{self.config['port']}")

    def stop(self):
        """Stop the server gracefully."""
        logger.info("Shutting down...")
        self.running = False
        if self.server:
            try:
                self.server.stop()
            except:
                pass
        logger.info("Server stopped")

# ---------- Configuration ----------
# Choose the port (make sure it is not used by another program)
PORT = 5005

# Authentication credentials
USERNAME_WEBDAV = "jopdav"
PASSWORD = "jopcrypt"

# Auto-detect Windows username and build folder paths
WINDOWS_USER = get_windows_username()
NOTES_FOLDER = f"C:/Users/{WINDOWS_USER}/Documents/JoplinBackup"
DOCS_FOLDER  = f"C:/Users/{WINDOWS_USER}/Documents/DocBackup"

# Create folders if they don't exist
for folder in [NOTES_FOLDER, DOCS_FOLDER]:
    p = Path(folder)
    if not p.exists():
        logger.info(f"Creating folder: {folder}")
        p.mkdir(parents=True, exist_ok=True)
    else:
        logger.info(f"Using existing folder: {folder}")

# Map URL paths to local folders
provider_mapping = {
    "/notes": NOTES_FOLDER,
    "/docs":  DOCS_FOLDER,
}

# WsgiDAV configuration dictionary
config = {
    "host": "0.0.0.0",          # Listen on all network interfaces
    "port": PORT,
    "provider_mapping": provider_mapping,
    "simple_dc": {
        "user_mapping": {
            "*": {              # Apply to all shares
                USERNAME_WEBDAV: {
                    "password": PASSWORD,
                    "roles": ["editor"]
                }
            }
        }
    },
    "verbose": 1,               # Log level (1 = normal, 3 = debug)
}

# Add firewall rule (requires admin privileges)
add_firewall_rule(PORT)

# ---------- Start Server ----------
server_manager = WebDAVServer(config, provider_mapping, USERNAME_WEBDAV, PASSWORD)

try:
    server_manager.start()
except KeyboardInterrupt:
    logger.info("Received shutdown signal")
finally:
    server_manager.stop()
```

---

<a id="note-section-5"></a>

## **5. Running the Server**

1. Save the script in a folder, for example `C:\WebDAV\webdav_server.py`.
2. Open **Command Prompt** or **PowerShell** as **Administrator** (the firewall rule addition needs admin rights).
3. Navigate to the script directory:
   ```cmd
   cd C:\WebDAV
   ```
4. Run the script:
   ```cmd
   python webdav_server.py
   ```

You should see output similar to:

```
2025-01-01 12:00:00,000 - INFO - Adding firewall rule for port 5005...
2025-01-01 12:00:00,500 - INFO - Firewall rule added successfully
2025-01-01 12:00:00,510 - INFO - Starting WebDAV server on port 5005
2025-01-01 12:00:00,510 - INFO -   /notes -> C:\Users\YourName\Documents\JoplinBackup
2025-01-01 12:00:00,510 - INFO -   /docs -> C:\Users\YourName\Documents\DocBackup
============================================================
🌐 WebDAV Server Running!
============================================================
📁 Share '/notes': C:\Users\YourName\Documents\JoplinBackup
📁 Share '/docs': C:\Users\YourName\Documents\DocBackup
🔗 Local access:
   • http://localhost:5005
   • http://127.0.0.1:5005
🔗 Network access (use this from other devices):
   • http://192.168.1.100:5005
👤 Username: jopdav
🔑 Password: jopcrypt
============================================================
...
```

The server is now running and ready.

---

<a id="note-section-6"></a>

## **6. Configuring Windows Firewall (Detailed Explanation)**

The script attempts to add a firewall rule automatically. If that fails (e.g., due to missing admin rights), you can add it manually:

1. Open **Windows Defender Firewall with Advanced Security**.
2. Click **Inbound Rules** → **New Rule…**
3. Select **Port** → **TCP** → Specific local port `5005`.
4. Choose **Allow the connection**.
5. Apply to all profiles (Domain, Private, Public) as needed.
6. Name it something like `WebDAV Server Port 5005`.

Without this rule, other devices on your local network cannot connect.

---

<a id="note-section-7"></a>

## **7. Accessing the Server from Other Devices**

The server is now listening on all network interfaces. From another computer or phone on the **same Wi‑Fi network**, you can access it using:

- `http://<server-IP>:5005/notes` — for the notes share
- `http://<server-IP>:5005/docs` — for the documents share

Replace `<server-IP>` with the IP shown in the console (e.g., `192.168.1.100`).

**How to find the server IP from another device?**  
On the server machine, run `ipconfig` and look for `IPv4 Address` under your active network adapter. The script also prints it in the console.

---

<a id="note-section-8"></a>

## **8. Setting Up Joplin (or Any WebDAV Client)**

### **Joplin**

1. Open Joplin → **Tools** → **Options** → **Synchronisation**.
2. Set **Synchronisation target** to **WebDAV**.
3. **WebDAV URL**: `http://<server-IP>:5005/notes`  
   (Use the actual IP, not `localhost`, if Joplin runs on a different device.)
4. **WebDAV username**: `jopdav`
5. **WebDAV password**: `jopcrypt`
6. Click **Check synchronisation configuration** to verify.

### **Other WebDAV Clients**

Any client that supports WebDAV (Cyberduck, WinSCP, Windows “Map Network Drive”, etc.) can connect using:

- URL: `http://<server-IP>:5005/docs` (or `/notes`)
- Username: `jopdav`
- Password: `jopcrypt`

**Example with Windows File Explorer:**

- Open **This PC** → **Computer** tab → **Map network drive**.
- Choose a drive letter.
- Folder: `http://<server-IP>:5005/docs`
- Check **Connect using different credentials** and enter the credentials.
- Click **Finish**.

---

<a id="note-section-9"></a>

## **9. Multiple Folders / Applications**

The script uses **path‑based routing**. You can add as many shares as you like by extending `provider_mapping`. For example:

```python
provider_mapping = {
    "/notes":   "C:/Users/.../JoplinBackup",
    "/docs":    "C:/Users/.../DocBackup",
    "/photos":  "D:/Photos",
    "/backups": "E:/Backups",
}
```

Each path is independent. You can even map different physical drives. The same username/password applies to all shares unless you define per‑share users in `simple_dc.user_mapping` (see WsgiDAV documentation for advanced authentication).

---

<a id="note-section-10"></a>

## **10. Handling IP Changes and Network Stability**

Because the server listens on `0.0.0.0`, it automatically accepts connections on any IP address the machine obtains. **You do not need to restart the server when your local IP changes** (e.g., after a Wi‑Fi reconnect). Clients will simply use the new IP address.

However, if a client has stored the old IP, you must update its configuration. For Joplin, you can use the hostname instead of IP if your network supports name resolution (e.g., `http://mypc:5005/notes`). But for maximum simplicity, IP works fine on a stable home network.

**Automatic restart on crash:** The script includes a loop that restarts the server 10 seconds after a crash. This covers rare cases where the server process dies unexpectedly.

**Sleep/Wake:** When Windows sleeps, the server stops. Upon wake, it may not restart automatically because the script is not running in the background as a service. To make it survive sleep/wake cycles, you would need to run it as a Windows Service (see Section 13: Limitations). For occasional use, simply keep the console window open and avoid sleep, or use a tool like `nssm` to run it as a service.

---

<a id="note-section-11"></a>

## **11. Resource Consumption**

This server is extremely lightweight.

| Resource | Typical Usage |
|----------|----------------|
| **RAM**  | ~30–50 MB (Python + WsgiDAV) |
| **CPU**  | ~0% when idle; spikes slightly during file transfers |
| **Disk** | Only for log file (a few KB per day) and your actual data |
| **Network** | No traffic unless a client is syncing |

It can run comfortably on a Raspberry Pi, an old laptop, or any modest Windows PC without noticeable impact.

---

<a id="note-section-12"></a>

## **12. Security Considerations**

- **Authentication:** The server uses Basic Auth (username/password). However, traffic is **not encrypted** (HTTP, not HTTPS). Anyone on the same network can sniff the password and data if they have the right tools. For home use this is acceptable, but do **not** expose this server directly to the internet without adding HTTPS (e.g., via a reverse proxy like Caddy or Nginx with Let's Encrypt).
- **Firewall:** The rule opens port 5005 on your local network. If your computer is connected to a public Wi‑Fi, anyone on that network could try to connect. Use a strong password and consider restricting the firewall rule to “Private” profile only.
- **Ransomware risk:** Files stored in the shared folders are directly accessible to clients with credentials. If a client is compromised, it could encrypt or delete files. Keep regular backups of the shared folders.

---

<a id="note-section-13"></a>

## **13. Troubleshooting**

### **Problem: Other devices cannot connect**

- Ensure the firewall rule is active (check with `netsh advfirewall firewall show rule name="WebDAV Server Port 5005"`).
- Verify the server PC and client are on the same subnet (e.g., both 192.168.1.x).
- Confirm the server is listening: run `netstat -an | findstr 5005` on the server; you should see `0.0.0.0:5005` in the list.
- Temporarily disable Windows Firewall to test; if it works, re-enable and adjust the rule.

### **Problem: “Port 5005 already in use”**

Change `PORT` in the script to another number (e.g., 5006) and update firewall accordingly.

### **Problem: Joplin cannot sync**

- Double‑check the URL includes `/notes` (not just the IP).
- Ensure the server is running and reachable by opening `http://<IP>:5005/notes` in a browser on the Joplin device. You may see a directory listing or an authentication prompt.
- Check the server log `webdav_server.log` for error messages.

### **Problem: Permission denied when uploading**

Make sure the folder paths are correct and the Windows user running the script has write permission to those folders.

---

<a id="note-section-14"></a>

## **14. Limitations**

- **No HTTPS:** For local network use, this is fine. For internet exposure, you must add a reverse proxy.
- **Single process:** All shares run in one process; if it crashes, all shares go down (but auto-restart mitigates this).
- **No built‑in Web UI:** Basic directory browsing is possible if you install `jinja2`, but there is no admin interface.
- **Windows Service:** The script runs in the foreground. If you close the console, the server stops. To run 24/7 in the background, you can use **NSSM** (Non‑Sucking Service Manager) to register it as a Windows service.
- **Concurrent access:** WsgiDAV handles multiple connections, but heavy simultaneous writes might cause conflicts. For personal use, this is rarely an issue.

---

<a id="note-section-15"></a>

## **15. Alternative Hosting Options**

If you need the server accessible from anywhere (not just your home network), consider:

- **VPS (Virtual Private Server):** A cheap Linux VPS ($2–5/month) can run WsgiDAV or any WebDAV server. You’ll get a public IP and can set up HTTPS.
- **Cloud WebDAV providers:** Joplin Cloud, Nextcloud, Koofr, etc.
- **Tailscale / ZeroTier:** Create a private mesh network that lets you access your home server securely from outside without port forwarding.
- **Cloudflare Tunnel:** Expose your local server securely over the internet.

For most users who only need sync on the home network, the current setup is perfect.

---

<a id="note-section-16"></a>

## **16. Conclusion**

You now have a complete, reliable, and lightweight WebDAV server running on Windows with Python. It supports multiple independent folders, works with IP addresses (no domain needed), and can be accessed by Joplin and any WebDAV client. The script is simple, logs important events, and auto‑restarts on crashes. Resource usage is minimal, making it suitable for always‑on use on a home PC or mini server.

By following this guide, you have full control over your file synchronisation without relying on third‑party cloud services. Enjoy your self‑hosted sync solution!
