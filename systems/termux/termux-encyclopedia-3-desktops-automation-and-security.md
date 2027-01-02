---
title: Termux Encyclopedia Volume 3 — Desktops, automation, AI and security
---

# Termux encyclopedia, Volume 3 — Desktops, automation, AI and security

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Running a desktop environment, scheduling work, local models, emulators, hardening, and reaching into Android itself. Part of the [Termux encyclopedia](termux-encyclopedia.md), which indexes all four volumes; the text below is the original reference, unchanged.

Other volumes:

- [Volume 1 — Foundations and the command line](termux-encyclopedia-1-foundations-and-cli.md)
- [Volume 2 — API, networking and development](termux-encyclopedia-2-api-networking-and-development.md)
- [Volume 4 — Use cases, troubleshooting and tuning](termux-encyclopedia-4-use-cases-troubleshooting-and-tuning.md)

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

## Part 11: Artificial Intelligence and Large Language Models

### 11.1 AI Coding Assistants (CLI)

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
claude "Write a Python script to download a webpage"
```

Gemini CLI:

```bash
npm install -g @google/generative-ai
```

Codex CLI:

```bash
npm install -g @openai/codex
codex "Explain the code in this file" < file.py
```

### 11.2 Ollama: Local LLMs

Installation inside proot-distro (Debian/Ubuntu):

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull deepseek-r1:7b
ollama pull llama3.2:3b
ollama pull codellama:7b
```

Run a model interactively:

```bash
ollama run deepseek-r1:7b
```

Run a query from a script:

```bash
ollama run deepseek-r1:7b "Explain the concept of recursion in Python" > answer.txt
```

Use with Termux:API for voice interaction:

```bash
#!/bin/bash
termux-tts-speak "Speak your question"
query=$(termux-speech-to-text)
answer=$(ollama run deepseek-r1:7b "$query")
termux-tts-speak "$answer"
```

### 11.3 Phone as MCP (Model Context Protocol) Server

Expose Termux functionality to AI agents via an API. For example, allow an AI to:

· Send SMS: curl http://localhost:5000/sms -d "number=123&message=Hello"
· Take photo: curl http://localhost:5000/camera
· Toggle flashlight: curl http://localhost:5000/flashlight

### 11.4 Local Vector Databases (Chroma, Milvus)

Install inside proot-distro to build RAG (Retrieval-Augmented Generation) applications.

```bash
pip install chromadb
```

---

## Part 12: Emulation and Virtualization

### 12.1 QEMU – Full System Emulation

```bash
pkg install qemu-system-x86_64
```

Run a lightweight OS:

```bash
qemu-system-x86_64 -m 512 -cdrom TinyCore.iso -boot d -vnc :1
```

Then connect via a VNC client.
Run a more powerful OS (requires more memory):

```bash
qemu-system-x86_64 -m 2048 -hda windows.img -boot c
```

### 12.2 DOSBox – Retro DOS Gaming

```bash
pkg install dosbox
dosbox
```

Mount a directory and run games:

```
mount c /storage/emulated/0/dosgames
c:
doom.exe
```

### 12.3 MAME – Arcade Emulator

```bash
pkg install mame-tools
mame pacman
```

### 12.4 RetroArch – All-in-One Emulator Frontend

Install via proot-distro:

```bash
apt install retroarch
retroarch
```

---

## Part 13: Security, Hardening, and Privacy

### 13.1 Basic Hardening

Step Command/Description
Change Password passwd
SSH Key Authentication Disable password authentication in ~/.ssh/sshd_config
Disable Root Login PermitRootLogin no
Change SSH Port Port 2222
Firewall Install ufw in proot and set rules.
Regular Updates pkg upgrade -y

### 13.2 Privacy Considerations

· Termux:API requests permissions. Grant only what you need.
· Scripts can access your files. Review them before running.
· Use exiftool to strip metadata from photos before sharing.

### 13.3 Avoiding Malicious Scripts

· Never run: curl <unknown_url> | bash without checking the script first.
· Download first: wget <unknown_url> then cat script.sh to inspect.
· Check permissions: Only run scripts from trusted sources.

### 13.4 Backup Your Environment

```bash
# Backup home directory
tar -czf /sdcard/termux_home_backup.tar.gz ~

# Backup entire Termux (excluding cache)
tar -czf /sdcard/termux_full_backup.tar.gz /data/data/com.termux/files
```

(Restore by extracting to the same location.)

---

## Part 14: Advanced Android Integration (ADB, Shizuku, am)

### 14.1 ADB (Android Debug Bridge)

Termux can talk to ADB locally using the android-tools package.

```bash
pkg install android-tools
adb tcpip 5555
adb connect localhost:5555
```

Useful ADB Commands:

Command Description
adb shell Get an Android system shell.
adb install app.apk Install an APK.
adb uninstall com.example.app Uninstall an app.
adb shell pm list packages List installed packages.
adb shell dumpsys battery Battery information.
adb shell wm density 320 Change screen density (reset with wm density reset).
adb shell input keyevent 3 Simulate home button press.
adb logcat View system logs.

### 14.2 Shizuku – Elevated Privileges

Shizuku allows apps to use system APIs without root. Termux can use Shizuku via rish.

1. Install Shizuku app.
2. Enable via ADB or root.
3. In Termux: rish to get an elevated shell.

### 14.3 Activity Manager (am) – Control Android GUI

```bash
# Open a URL
am start -a android.intent.action.VIEW -d https://google.com

# Open a specific app
am start -n com.android.chrome/com.google.android.apps.chrome.Main

# Open settings
am start -a android.settings.SETTINGS

# Force stop an app
am force-stop com.android.chrome

# Turn on/off WiFi (requires root or ADB)
am start -a android.net.wifi.WIFI_MODE
```

### 14.4 input Command – Simulate User Input

```bash
# Press home button
input keyevent 3

# Press back button
input keyevent 4

# Tap at coordinates
input tap 500 1000

# Swipe
input swipe 100 100 200 200 1000

# Type text
input text "Hello World"
```

### 14.5 System Properties

```bash
getprop ro.build.version.release
setprop persist.sys.locale en-US
```

---


---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux hub](README.md)
