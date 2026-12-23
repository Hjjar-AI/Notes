---
title: Flask - Linux Binary and Debian Package
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Flask - Linux Binary and Debian Package

## Contents

- [🧰 Prerequisites](#note-section-1)
- [1. Create the Launcher Script (Linux Version)](#note-section-2)
- [2. Build a Single Binary with PyInstaller on Linux](#note-section-3)
- [3. Set Up Autostart After Boot (with 1‑Minute Delay) on Linux](#note-section-4)
- [4. Package as a `.deb` (Debian/Ubuntu Installer)](#note-section-5)
- [5. Letting the User Choose the Working Directory](#note-section-6)
- [6. Final Testing Checklist](#note-section-7)
- [🧠 Summary Table: Linux Packaging Options](#note-section-8)
- [📦 Example: Complete `.deb` with Autostart and Working Directory Prompt](#note-section-9)


This guide covers how to take your existing Flask web application and package it for **Linux (Debian/Ubuntu)** in two main ways:

1. **As a standalone binary** (using PyInstaller) that runs on any Linux machine without Python installed.
2. **As a proper Debian/Ubuntu package (`.deb`)** that installs the app, sets up autostart, and lets the user choose a working directory.

We’ll also configure **automatic start after boot with a 1‑minute delay** and **automatic browser opening**, just like in the Windows guide.

---

<a id="note-section-1"></a>

## 🧰 Prerequisites

- A working Flask app.
- Python 3.6+ on the **development** machine (the same OS/architecture as the target).
- Basic command‑line familiarity.
- For `.deb` building: `dpkg-deb` (installed by default) or a packaging tool like `fpm` (optional).

---

<a id="note-section-2"></a>

## 1. Create the Launcher Script (Linux Version)

The launcher will start the Flask app with Waitress and open the browser. On Linux we can use the same script as for Windows, with minor adjustments (path handling, browser command).

Save as `launcher.py`:

```python
#!/usr/bin/env python3
import argparse
import os
import sys
import threading
import webbrowser
from waitress import serve
from app import app   # <-- adjust to your import

def open_browser(port):
    # Wait a moment, then open the default browser
    threading.Timer(1.5, lambda: webbrowser.open(f"http://127.0.0.1:{port}")).start()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "workdir",
        nargs="?",
        default=os.path.expanduser("~"),  # default to home
        help="Working directory for the app"
    )
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    # Change to working directory
    if not os.path.isdir(args.workdir):
        print(f"Error: {args.workdir} is not a directory.")
        sys.exit(1)
    os.chdir(args.workdir)

    # Open browser
    open_browser(args.port)

    # Start server
    print(f"Starting Flask app on http://127.0.0.1:{args.port}")
    print(f"Working directory: {os.getcwd()}")
    serve(app, host="127.0.0.1", port=args.port)

if __name__ == "__main__":
    main()
```

> **Note:** The default working directory is set to the user’s home. You can change it or require it to be passed.

**Install Waitress:**

```bash
pip install waitress
```

---

<a id="note-section-3"></a>

## 2. Build a Single Binary with PyInstaller on Linux

PyInstaller works on Linux and can produce a single executable file that bundles Python and all dependencies.

### 2.1 Install PyInstaller

```bash
pip install pyinstaller
```

### 2.2 Run PyInstaller

From your project directory:

```bash
pyinstaller --onefile --add-data "templates:templates" --add-data "static:static" launcher.py
```

- `--onefile` : single executable.
- `--add-data "source:destination"` : **on Linux, use a colon** `:` to separate source and destination (not semicolon).
- Repeat for every folder/file your app needs.

**Output:** `dist/launcher` (a single Linux ELF binary).

You can test it:

```bash
./dist/launcher /path/to/working/directory
```

It should open the browser and run your app.

### 2.3 Reduce Size (Optional)

- Build in a virtualenv with only needed packages.
- Use `--exclude-module` to omit unused large modules (e.g., `tkinter`).
- Use `--strip` to remove debug symbols.

---

<a id="note-section-4"></a>

## 3. Set Up Autostart After Boot (with 1‑Minute Delay) on Linux

On Linux, we can achieve autostart in several ways. The most robust modern approach is a **systemd user service** with a **timer unit**. This works on all major desktop environments (GNOME, KDE, XFCE) and starts after the user logs in.

### 3.1 Create a systemd User Service

Create the service file:

```bash
mkdir -p ~/.config/systemd/user
nano ~/.config/systemd/user/myflaskapp.service
```

Add the following content (adjust paths and arguments):

```ini
[Unit]
Description=My Flask App
After=graphical-session.target

[Service]
Type=simple
ExecStart=/home/youruser/path/to/launcher /home/youruser/MyAppData
Restart=on-failure
# Optional: set working directory
# WorkingDirectory=/home/youruser/MyAppData

[Install]
WantedBy=default.target
```

- Replace `/home/youruser/path/to/launcher` with the actual path to your PyInstaller binary (or the `launcher.py` if you prefer to run from source).
- Replace `/home/youruser/MyAppData` with the desired working directory (or omit the argument to use the default).

### 3.2 Create a Timer to Delay Startup by 1 Minute

Create a timer unit:

```bash
nano ~/.config/systemd/user/myflaskapp.timer
```

Content:

```ini
[Unit]
Description=Delay start of My Flask App by 1 minute

[Timer]
OnBootSec=1min
OnUnitActiveSec=1min
Unit=myflaskapp.service

[Install]
WantedBy=timers.target
```

- `OnBootSec=1min` means start 1 minute after boot (or after the timer is activated).
- If you want to start **after login**, not after boot, you can use `OnStartupSec=1min` or rely on the service's `After=graphical-session.target`. The above works for boot but may require `systemctl --user enable` to start at boot; however, with `WantedBy=timers.target` and enabling the timer, it will start at boot (before login) if the user service manager is started. For a user session, it’s better to use `OnActiveSec=1min` or use a `.desktop` autostart file (see alternative below).

**Simpler alternative: `.desktop` file with `sleep`**

Create a `.desktop` file in `~/.config/autostart/`:

```bash
nano ~/.config/autostart/myflaskapp.desktop
```

Content:

```ini
[Desktop Entry]
Type=Application
Name=My Flask App
Exec=bash -c "sleep 60 && /path/to/launcher /home/user/MyAppData"
X-GNOME-Autostart-enabled=true
```

This will run after login, wait 60 seconds, then launch your app. It’s less “systemd” but simpler and works on most desktops.

### 3.3 Enable and Test

For systemd user service:

```bash
systemctl --user daemon-reload
systemctl --user enable myflaskapp.timer
systemctl --user start myflaskapp.timer   # to test without waiting, you can start the service directly
```

Check status:

```bash
systemctl --user status myflaskapp.service
```

---

<a id="note-section-5"></a>

## 4. Package as a `.deb` (Debian/Ubuntu Installer)

A `.deb` package allows users to install your app with `dpkg -i` or through a software center, and it can include the binary, desktop autostart file, and even ask for a working directory (using a post‑install script or a configuration file).

### 4.1 Option A: Simple Manual `.deb` Using `dpkg-deb`

We’ll create a minimal Debian package structure and build it.

**Directory structure:**

```
myapp_1.0/
├── DEBIAN/
│   ├── control
│   ├── postinst      (optional, for post-install actions)
│   └── prerm         (optional)
└── usr/
    ├── bin/
    │   └── myflaskapp       (your PyInstaller binary)
    └── share/
        ├── applications/
        │   └── myflaskapp.desktop   (for menu entry and autostart)
        └── myflaskapp/
            └── (any additional data files, if needed)
```

**Step 1: Create the `control` file**

```bash
mkdir -p myapp_1.0/DEBIAN
nano myapp_1.0/DEBIAN/control
```

Content:

```
Package: myflaskapp
Version: 1.0
Section: web
Priority: optional
Architecture: amd64
Depends: libc6 (>= 2.31)
Maintainer: Your Name <you@example.com>
Description: My Flask Web App
 A desktop-like web application built with Flask.
```

- Adjust `Architecture` to your target (amd64, arm64, etc.). If your PyInstaller binary is architecture-specific, this must match.

**Step 2: Copy your binary**

```bash
mkdir -p myapp_1.0/usr/bin
cp dist/launcher myapp_1.0/usr/bin/myflaskapp
chmod +x myapp_1.0/usr/bin/myflaskapp
```

**Step 3: Create a `.desktop` file for menu and autostart**

```bash
mkdir -p myapp_1.0/usr/share/applications
nano myapp_1.0/usr/share/applications/myflaskapp.desktop
```

Content:

```ini
[Desktop Entry]
Type=Application
Name=My Flask App
Comment=Run My Flask App
Exec=/usr/bin/myflaskapp /home/%u/MyAppData
Icon=web-browser
Terminal=false
Categories=Network;WebBrowser;
```

**Step 4: (Optional) Autostart after login with delay**

Place a copy of the `.desktop` file (or a separate one) into `/etc/xdg/autostart/` or `~/.config/autostart/`. To have a 1‑minute delay, create a wrapper script or modify the `Exec` line:

```ini
Exec=bash -c "sleep 60 && /usr/bin/myflaskapp /home/%u/MyAppData"
```

But note: the working directory argument is hard‑coded to the user’s home. To let the user choose during installation, you need a post‑install script that asks for a directory and creates a configuration file or writes the autostart file accordingly.

**Step 5: Build the `.deb`**

```bash
dpkg-deb --build myapp_1.0
```

This produces `myapp_1.0.deb`. Users can install it with:

```bash
sudo dpkg -i myapp_1.0.deb
```

### 4.2 Option B: Using `fpm` (Easier)

[FPM](https://fpm.readthedocs.io/) is a tool that builds packages from various sources.

```bash
fpm -s dir -t deb -n myflaskapp -v 1.0 \
    --prefix /usr \
    --deb-no-default-config-files \
    /path/to/dist/launcher=/usr/bin/myflaskapp \
    /path/to/myflaskapp.desktop=/usr/share/applications/myflaskapp.desktop
```

You can also include post‑install scripts with `--after-install`.

---

<a id="note-section-6"></a>

## 5. Letting the User Choose the Working Directory

On Linux, you can achieve this in several ways:

- **During installation:** Use a **debconf** script (advanced) or a simple **post‑install script** that prompts the user and writes a configuration file (e.g., `/etc/myflaskapp.conf`) that the launcher reads.
- **At first run:** Modify the launcher to check for a configuration file; if it doesn’t exist, prompt the user (via a simple GUI like `zenity` or `kdialog`) to select a directory and save it.
- **Via the .desktop file:** Hard‑code a default, but the user can edit the launcher command.

**Simplest approach:** The launcher already accepts a working directory argument. In the `.desktop` file or systemd service, you can use `$HOME/MyAppData` as default. The user can change it by editing the file.

If you want a more polished experience, add a first‑run setup using `zenity`:

```python
# In launcher.py, before starting the server:
import subprocess

def get_workdir():
    config_file = os.path.expanduser("~/.myflaskapp.conf")
    if os.path.exists(config_file):
        with open(config_file) as f:
            return f.read().strip()
    else:
        # Ask user via zenity (must be installed)
        result = subprocess.run(
            ["zenity", "--file-selection", "--directory", "--title=Select working directory"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            workdir = result.stdout.strip()
            with open(config_file, "w") as f:
                f.write(workdir)
            return workdir
        else:
            # Fallback to home
            return os.path.expanduser("~")
```

Then use this function instead of requiring an argument.

---

<a id="note-section-7"></a>

## 6. Final Testing Checklist

- [ ] Binary runs from terminal: `./launcher /some/dir` and opens browser.
- [ ] Autostart works: log out/in, wait 1 minute, app starts.
- [ ] All templates/static files load.
- [ ] Data files are created in the chosen working directory.
- [ ] `.deb` installs cleanly on a fresh system (test in VM).
- [ ] Uninstall removes the binary and autostart file (include `prerm` script if needed).

---

<a id="note-section-8"></a>

## 🧠 Summary Table: Linux Packaging Options

| Goal | Method | Pros | Cons |
|------|--------|------|------|
| Single binary | PyInstaller | No dependencies, easy to distribute | Large size (~20–50 MB), architecture-specific |
| Debian package | dpkg-deb or fpm | Native install, menu entry, autostart | Requires root to install, more setup |
| Autostart | systemd user timer or .desktop in autostart | Reliable, no root needed (user service) | Slightly complex for beginners |
| Working dir choice | Argument or first‑run prompt (zenity) | Flexible | Requires extra script |

---

<a id="note-section-9"></a>

## 📦 Example: Complete `.deb` with Autostart and Working Directory Prompt

If you want a fully working example, here’s a blueprint:

1. Build your binary with PyInstaller.
2. Create a wrapper script `/usr/bin/myflaskapp` that handles first‑run directory selection (using `zenity`) and then executes the binary.
3. Create a `.desktop` file in `/etc/xdg/autostart/` with `Exec=/usr/bin/myflaskapp` (no argument; the wrapper handles it).
4. Package everything with `dpkg-deb`.

This gives a user‑friendly, desktop‑like experience similar to a Windows installer.

If you need help implementing any specific part (e.g., the wrapper script or systemd timer), just ask!
