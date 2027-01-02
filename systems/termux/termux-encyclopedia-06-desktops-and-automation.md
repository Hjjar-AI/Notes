---
title: Termux Encyclopedia - desktops and automation
---

# Termux encyclopedia — desktops and automation

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

A graphical desktop through proot-distro and X11 or VNC, plus scheduled and background jobs that survive the screen going off.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 9: Desktop Environments with proot-distro and X11
- Part 10: Automation, Scheduling, and Background Services

---

## Part 9: Desktop Environments with proot-distro and X11

### 9.1 Understanding proot-distro

proot-distro is a wrapper around proot that makes it easy to install and manage different Linux distributions.

Installation:

```bash
pkg install proot-distro
```

List available distributions:

```bash
proot-distro list
```

Install a distribution (e.g., Debian):

```bash
proot-distro install debian
```

Login to the distribution:

```bash
proot-distro login debian
```

Run a specific command in the distribution:

```bash
proot-distro login debian -- bash -c "ls -la"
```

Remove a distribution:

```bash
proot-distro remove debian
```

### 9.2 Setting Up Termux:X11

Installation:

1. Install Termux:X11 app from F-Droid.
2. pkg install termux-x11

### 9.3 Installing XFCE Desktop (Detailed Steps)

1. Start the X11 server (in a separate Termux session):

```bash
termux-x11 :0 -ac
```

2. In the proot-distro session (e.g., Debian):

```bash
apt update && apt upgrade -y
apt install xfce4 xfce4-terminal firefox-esr thunderbird -y
export DISPLAY=:0
startxfce4
```

3. Optional: Set up PulseAudio for sound:

```bash
pulseaudio --start --exit-idle-time=-1
export PULSE_SERVER=127.0.0.1
```

### 9.4 Installing GNOME Desktop

```bash
apt install gnome-shell gnome-terminal -y
export DISPLAY=:0
gnome-session --session=gnome
```

(Note: GNOME is heavy; performance may be slow.)

### 9.5 Installing KDE Plasma

```bash
apt install plasma-desktop konsole -y
export DISPLAY=:0
startplasma-x11
```

### 9.6 Lightweight Desktops

Desktop Installation Notes
LXDE apt install lxde Very lightweight, good for older devices.
LXQt apt install lxqt Modern lightweight.
i3 apt install i3 Tiling window manager (keyboard-driven).
OpenBox apt install openbox Minimal stacking window manager.
Enlightenment apt install enlightenment Lightweight but visually appealing.

### 9.7 Troubleshooting X11 and Desktop Issues

Issue Solution
Blank Screen Ensure you set the correct DISPLAY variable. If using LinuxDroidMaster script, change "droidmaster" to your username.
DBus Errors Install dbus-x11: apt install dbus-x11.
No Sound Start PulseAudio: pulseaudio --start.
Input Not Working Check keyboard mapping; run setxkbmap us.
Performance Issues Use a lighter desktop (LXDE/i3) and disable compositing.
Android 12+ Kills Process Disable phantom process killer (requires ADB) or use termux-wake-lock.

### 9.8 Using VNC as an Alternative

```bash
# Inside proot
apt install tightvncserver
vncserver :1 -geometry 1280x720 -depth 24
```

Then connect using a VNC client.

---


## Part 10: Automation, Scheduling, and Background Services

### 10.1 Cron Jobs – The Scheduler

```bash
pkg install cronie
crontab -e
```

Syntax:

```
* * * * * command_to_run
│ │ │ │ │
│ │ │ │ └── Day of week (0=Sun)
│ │ │ └──── Month (1-12)
│ │ └────── Day of month (1-31)
│ └──────── Hour (0-23)
└────────── Minute (0-59)
```

Examples:

```cron
# Run backup at 3 AM daily
0 3 * * * /data/data/com.termux/files/home/backup.sh

# Sync photos every hour
0 * * * * rsync -av ~/storage/dcim/ user@server:/backup/photos/

# Check weather every 6 hours
0 */6 * * * curl -s "wttr.in/London" > ~/weather.txt
```

### 10.2 Termux:Boot – Startup Automation

Place scripts in ~/.termux/boot/. Ensure they are executable (chmod +x).

```bash
# ~/.termux/boot/start_ssh.sh
sshd
```

### 10.3 Termux:Services – Daemons with Runit

```bash
pkg install termux-services
sv-enable sshd
sv status sshd
sv start sshd
sv stop sshd
```

### 10.4 Termux:Widget – One-Tap Shortcuts

Place executable scripts in ~/bin/. The Termux widget will list them. Tap to run.

```bash
# ~/bin/sync_photos.sh
#!/bin/bash
rsync -av --delete ~/storage/dcim/ user@server:/backup/
termux-notification --title "Sync Complete" --content "Photos backed up"
```

### 10.5 Advanced Automation Techniques

· Inotifywait: Monitor file changes and trigger actions (requires inotify-tools in proot).
· Termux-wake-lock: Prevent CPU sleep during long-running scripts.
· Backgrounding: Use & and nohup for long-running tasks.

Example: Monitor a folder for new files and process them:

```bash
# Requires inotify-tools (in proot)
inotifywait -m ~/storage/downloads -e create -e moved_to |
while read dir action file; do
    if [[ "$file" == *.mp4 ]]; then
        yt-dlp -x --audio-format mp3 "$file"
        termux-notification --title "Converted" --content "$file to MP3"
    fi
done
```

---


## Current practice: VNC today, and jobs that survive the screen going off

*Added January 2027, checked against the `x11-repo` package list and Android's JobScheduler constraints.*

### Two ways to get a desktop, and why VNC is the lower-friction one

| Approach | Pieces | Feel | Notes |
| --- | --- | --- | --- |
| **Termux:X11** | `termux-x11` package + the Termux:X11 app (`x11-repo`) | Native speed, real window management | Best experience; requires the companion app, and the extra setup is fiddly |
| **VNC (TigerVNC)** | `tigervnc` (`x11-repo`) + any VNC viewer app | Slightly laggy, universally compatible | Simplest to get working; no extra Termux components |
| XSDL / Xserver apps | Third-party X server app | Variable | Works, unmaintained, do not build a workflow on it |

VNC first, because it works on every device and every viewer:

```bash
pkg install x11-repo
pkg install tigervnc
vncserver -geometry 1280x720 -depth 24   # first run asks for a password
# connect a VNC viewer to  localhost:5901  (same device) or <phone-ip>:5901
vncserver -kill :1
```

Running the viewer **on the same phone** is the killer feature: a desktop in a window, on a device that fits in a pocket, with the Termux shell alongside it.

### A desktop that is actually usable

Inside the VNC session, install a lightweight environment. On the Termux side that means `x11-repo` packages; inside `proot-distro` it means the distribution's own packages, which is usually more complete:

```bash
pkg install proot-distro
proot-distro install debian
proot-distro login debian
# inside Debian:
apt update && apt install -y xfce4 xfce4-terminal dbus-x11
export DISPLAY=:1
startxfce4 &
```

Weight, honestly:

| Environment | On a phone | Verdict |
| --- | --- | --- |
| XFCE | ~300 MB RAM | The sweet spot |
| LXQt | ~250 MB | Lighter, slightly rougher |
| MATE | ~400 MB | Fine on 6 GB+ |
| GNOME / KDE Plasma | 800 MB+ | Do not |
| A single app (GIMP, Firefox) with no desktop | 200–400 MB | Often all you actually need |

The last row is the honest recommendation: most "I need a desktop on my phone" tasks are one GUI application. Running `gimp` under VNC without a window manager is faster and simpler than running a whole session.

Two things to expect: **no GPU acceleration** beyond GLES through the X server, so anything animated is slow; and `dbus` needs to be running inside `proot-distro` for half the desktop apps to start at all (hence `dbus-x11`).

### Background automation: three mechanisms, three guarantees

| Mechanism | Survives screen off | Survives app death | Minimum interval | Use for |
| --- | --- | --- | --- | --- |
| `tmux` + `termux-wake-lock` | Yes | No (reboot, or force-stop) | — | Long jobs you start by hand |
| `termux-job-scheduler` | Yes | **Yes** (Android JobScheduler) | 15 minutes | Periodic sync, uploads, backups |
| `crond` via `termux-services` | Only with a wake lock | No | 1 minute | Classic cron semantics within a session |

`termux-job-scheduler` is the one that behaves like a real Android citizen: it registers work with the OS, which batches it with other jobs and runs it even if Termux has been closed (subject to Doze and battery settings).

```bash
pkg install termux-api

termux-job-scheduler -s ~/bin/nightly-backup.sh --period-ms 86400000 --persisted true
termux-job-scheduler --list
termux-job-scheduler -c <job-id>
```

`--period-ms` below 900000 (15 minutes) is rejected by Android, and the OS decides the actual time within a window — a "daily" job may run at 3 a.m. or 6 a.m. If the job must happen at a specific hour, it has to check the clock and exit if it is early.

For supervision inside a session, `termux-services` gives you runit:

```bash
pkg install termux-services
sv-enable sshd          # start now and at boot of the Termux session
sv status sshd
sv down sshd
```

`sv-enable` creates the service directory under `$PREFIX/var/service`; `termux-boot` (the companion app) is what makes services start when the *device* boots, and it is a separate install with its own signing key — see [installation](termux-encyclopedia-01-installation-and-history.md).

### The two automation recipes worth copying

**Nightly backup to shared storage**, battery-aware, silent unless something goes wrong:

```bash
#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
dest=~/storage/shared/backup
mkdir -p "$dest"
[ "$(termux-battery-status | jq -r .percentage)" -lt 20 ] && exit 0
termux-wake-lock
tar czf "$dest/home-$(date +%F).tgz" -C ~ . --exclude=storage --exclude=.cache
find "$dest" -name 'home-*.tgz' -mtime +14 -delete
termux-wake-unlock
```

**A file watcher that does not drain the battery** — poll on a schedule instead of watching continuously:

```bash
#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
in=~/storage/shared/Downloads
for f in "$in"/*.mp4; do
  [ -e "$f" ] || continue
  base=$(basename "$f" .mp4)
  [ -f "$in/$base.opus" ] && continue
  ffmpeg -nostdin -i "$f" -vn -c:a libopus -b:a 96k "$in/$base.opus"
done
```

Register it with `termux-job-scheduler --period-ms 3600000` and the phone converts new downloads in the background all day while using nothing when there is nothing to do.

### Limits worth stating plainly

- A desktop session holds a wake lock; the phone will be warm and the battery will drain in hours, not days.
- `proot` adds measurable overhead to filesystem-heavy work; compiling inside `proot-distro` is noticeably slower than in the native Termux environment.
- Doze mode (deep sleep when the phone is stationary and unplugged) can delay scheduled jobs by hours; if timing matters, ask the user to exempt the app from battery optimisation, and do not promise exact scheduling.
- No GPU compute, no Vulkan desktop stack, no container isolation. Everything here is userspace on top of Android's kernel.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
