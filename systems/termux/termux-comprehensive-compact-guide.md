---
title: Termux - Comprehensive Compact Guide
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:00:27Z
---

# Termux - Comprehensive Compact Guide

## Contents

- [1. 🖥️ Core Function: Setting Up Your Portable Linux Environment](#note-section-1)
- [2. 💻 Programming & Software Development](#note-section-2)
- [3. 🖧 Web Servers, Networking & Remote Access](#note-section-3)
- [4. 🛠️ Automation & Scripting](#note-section-4)
- [5. 🛡️ Ethical Hacking & Cybersecurity](#note-section-5)
- [6. 🎬 Media Processing & Downloading](#note-section-6)
- [7. 🤖 AI & Machine Learning (On-Device)](#note-section-7)
- [8. 🧠 System Administration & Diagnostics](#note-section-8)
- [9. 🚀 Advanced Setups & Power‑User Features](#note-section-9)
- [10. 📦 Essential Package Cheat Sheet](#note-section-10)
- [11. ⚠️ Critical Warnings, Limitations & Security](#note-section-11)
- [12. Further help](#note-section-12)


A consolidated reference for Linux/CLI students, mobile developers, administrators, security researchers, and automation users. Package names, examples, limitations, and version-specific claims come from the original notes.


<a id="note-section-1"></a>

## 1. 🖥️ Core Function: Setting Up Your Portable Linux Environment

Termux provides an Android Linux terminal without rooting: Linux packages, Bash/Zsh, file management with `nnn`, and editing with Nano, Vim, or Emacs. The saved source guides recommend F-Droid and describe the Play Store version as outdated. Initial storage setup creates `~/storage/` links to DCIM and Downloads.

### 1.1 Installation (Critical Step)

- Install Termux from F‑Droid – the Play Store version is outdated and broken.
  1. Open F‑Droid app, search for Termux, install.
  2. Also install Termux:API and Termux:Boot from F‑Droid (needed for advanced automation).
  3. Launch Termux and grant storage permissions when prompted (or run later).

### 1.2 Initial Configuration

```bash
# 1. Update package lists and upgrade all packages
pkg update && pkg upgrade -y

# 2. Grant access to your device's shared storage
termux-setup-storage
# This creates ~/storage/ with links to DCIM, Downloads, etc.

# 3. Install essential repositories and tools
pkg install wget git tur-repo x11-repo termux-x11-nightly pulseaudio curl -y

# 4. If you experience slow mirrors, run this and select a faster one
termux-change-repo
```


<a id="note-section-2"></a>

## 2. 💻 Programming & Software Development

Python includes pip; use `python -m venv` for virtual environments. Clang can compile with `clang myfile.c -o myfile`; Rust includes Cargo. Editors: Vim (modal), Nano (simple), Emacs (full GNU environment), Micro (`Ctrl+S` saves), and Neovim/LazyVim through Oh My Termux. Make handles build automation, GDB debugging, and Git version control.

### 2.1 Installing Language Interpreters/Compilers

Language Command
Python 3 pkg install python
Python 2 pkg install python2
C/C++ (Clang) pkg install clang
Go pkg install golang
Rust pkg install rust
Node.js pkg install nodejs
PHP pkg install php
Ruby pkg install ruby
Java (OpenJDK 17) pkg install openjdk-17

### 2.2 Code Editors

```bash
pkg install vim       # Classic modal editor
pkg install nano      # Simple terminal editor
pkg install emacs     # Full GNU Emacs
pkg install micro     # Modern, user-friendly (Ctrl+S to save)
```

### 2.3 Development Tools

```bash
pkg install make      # Build automation
pkg install gdb       # GNU debugger
pkg install git       # Version control
```

### 2.4 Example: Flask Web Server – Step by Step

1. Install Python and Flask:
   ```bash
   pkg install python
   pip install flask
   ```
2. Create a minimal app:
   ```bash
   echo 'from flask import Flask' > app.py
   echo 'app = Flask(__name__)' >> app.py
   echo '@app.route("/")' >> app.py
   echo 'def home():' >> app.py
   echo '    return "Hello from Termux!"' >> app.py
   echo 'app.run(host="0.0.0.0", port=5000)' >> app.py
   ```
3. Run the server:
   ```bash
   python app.py
   ```
4. Open a browser on your PC and visit http://<your-phone-ip>:5000.


<a id="note-section-3"></a>

## 3. 🖧 Web Servers, Networking & Remote Access

Server choices: Nginx (production-oriented), Apache (classic), Lighttpd (lightweight). Databases: MariaDB (MySQL-compatible), PostgreSQL (relational), Redis (in-memory key/value), SQLite (embedded SQL). `rsync` synchronizes directories between phone and PC; Wget/Curl download over HTTP/S; `net-tools` includes `ifconfig` and `netstat`; Tor provides anonymous routing and Proxychains routes apps through proxies. Netcat (`nc`) is a TCP/IP utility. The Python file server exposes the current directory.

### 3.1 Installing Web Servers

```bash
pkg install nginx        # Production-grade
pkg install apache2      # Classic
pkg install lighttpd     # Lightweight
```

- Configure Nginx:
  - Edit /data/data/com.termux/files/usr/etc/nginx/nginx.conf to change root directory or port.
  - Start: nginx
  - Stop: nginx -s stop

### 3.2 Databases

```bash
pkg install mariadb      # MySQL compatible
pkg install postgresql   # Advanced
pkg install redis        # In-memory key‑value
pkg install sqlite       # Embedded
```

- Start MariaDB: mysqld_safe &
- Start Redis: redis-server

### 3.3 SSH Server (Remote Access)

1. Install: pkg install openssh
2. Set a password for your Termux user: passwd
3. Start the SSH daemon: sshd (listens on port 8022)
4. Connect from another device:
   ```bash
   ssh -p 8022 username@your-phone-ip
   ```
5. For key‑based authentication:
   - On your PC: ssh-keygen -t rsa
   - Copy the public key: ssh-copy-id -p 8022 username@phone-ip

### 3.4 File Transfer Tools

```bash
pkg install rsync        # Sync directories
pkg install wget curl    # Downloaders
pkg install net-tools    # ifconfig, netstat
pkg install tor          # Anonymous routing
pkg install proxychains  # Force apps through proxy (see section 4)
```

### 3.5 Instant File‑Sharing Server

```bash
pkg install python
python -m http.server 8080
# Now browse to http://phone-ip:8080 to download files from current directory
```


<a id="note-section-4"></a>

## 4. 🛠️ Automation & Scripting

Automation supports Bash/Zsh scripts, cron jobs, boot execution, and Tasker triggers. Example uses: photo backups at 2 AM, SMS alerts below 15% battery, website price notifications, and location/time-based Wi-Fi or Bluetooth changes. `su-scheduler` is a systemless scheduler with sub-minute precision; `masix` integrates a Telegram bot; ADB Commander is a Node.js wrapper for Android Debug Bridge commands.

Additional API functions and saved argument variants:

```bash
termux-call-log
termux-sms-send -n 1234 "Hello"
termux-camera-photo -c 0 cam.jpg
termux-notification --title "Done" --content "Task finished"
termux-wifi-connectioninfo
termux-tts-speak "Hello from Termux"
```

### 4.1 Basic Scripts & Boot Execution

- Create a script:
  ```bash
  mkdir -p ~/scripts
  nano ~/scripts/backup.sh
  ```
  Add content (e.g., rsync -av ~/storage/DCIM/ user@server:/backup/), make executable: chmod +x ~/scripts/backup.sh.
- Run on boot (requires Termux:Boot app):
  1. Create ~/.termux/boot/ directory.
  2. Place your script there (e.g., start-sshd):
     ```bash
     #!/data/data/com.termux/files/usr/bin/sh
     termux-wake-lock
     sshd
     ```
  3. Make executable: chmod +x ~/.termux/boot/start-sshd.

### 4.2 Termux:API – Hardware Control

1. Install: pkg install termux-api
2. Example commands:
   - Send SMS: termux-sms-send -n 1234567890 "Hello"
   - Take photo: termux-camera-photo -c 0 photo.jpg
   - Show notification: termux-notification --title "Done" --content "Backup finished"
   - Battery info: termux-battery-status
   - Wake lock: termux-wake-lock (prevents sleep)
   - TTS: termux-tts-speak "Hello"

### 4.3 Tasker Integration

1. Install Termux:Tasker plugin from F‑Droid.
2. In Tasker, create a task → Action → Run Shell.
3. Command: /data/data/com.termux/files/usr/bin/bash /path/to/your/script.sh
4. Trigger with profiles (time, location, etc.).

### 4.4 Advanced: su-scheduler (Root required)

- Install via Magisk/KernelSU (see Advanced Section below).
- Configure /sdcard/Documents/su-scheduler/config.txt.

### 4.5 Advanced: masix – Automation Runtime with Telegram Bot

- Install:
  ```bash
  git clone https://github.com/overexpl0it/masix.git
  cd masix
  bash install.sh
  ```
- Follow the prompts to set up your Telegram bot token.


<a id="note-section-5"></a>

## 5. 🛡️ Ethical Hacking & Cybersecurity

Use these tools only on your own systems or with explicit written permission. Nmap discovers hosts, ports, and service versions. Hydra supports SSH, FTP, HTTP, RDP, and other protocols, with dictionary attacks and multithreading. Metasploit includes hundreds of modules, automated workflows, phishing, and backdoor tools. SQLmap detects/exploits SQL injection; Nikto scans web servers; Wifite audits WEP/WPA wireless networks; Aircrack-ng audits Wi-Fi; Tcpdump captures packets; Macchanger changes MAC addresses. Kali NetHunter is another Kali environment option.

⚠️ LEGAL WARNING: Use these tools only on networks/systems you own or have explicit permission to test.

### 5.1 Network Scanning

```bash
pkg install nmap
# Discover live hosts on your Wi‑Fi
nmap -sP 192.168.1.0/24
# Port scan with version detection
nmap -sV 192.168.1.1
```

- Install netcat (nc): pkg install netcat

### 5.2 Password Security Testing (Hydra)

```bash
pkg install hydra
# Example: brute‑force SSH
hydra -l admin -P /path/to/passwords.txt ssh://192.168.1.100
```

### 5.3 Penetration Testing Frameworks (Metasploit)

```bash
pkg install metasploit
# Start console
msfconsole
# Use an exploit (example)
use exploit/windows/smb/ms17_010_eternalblue
```

### 5.4 Web Application Security

```bash
pkg install sqlmap nikto wifite
# SQL injection test on a vulnerable URL
sqlmap -u "http://testphp.vulnweb.com/artists.php?artist=1" --batch
# Nikto scan
nikto -h http://example.com
```

### 5.5 Wi‑Fi & Packet Analysis (may require root)

```bash
pkg install aircrack-ng tcpdump macchanger
# Capture packets on wlan0 (if root)
tcpdump -i wlan0 -c 100
```

### 5.6 Kali Linux via proot-distro

```bash
pkg install proot-distro
proot-distro install kali
proot-distro login kali
# Now you have full Kali tools inside the proot
```


<a id="note-section-6"></a>

## 6. 🎬 Media Processing & Downloading

Youtube-dl supports YouTube, Vimeo, and hundreds of other sites. Wget/Curl cover general HTTP/S downloads. FFmpeg converts media, extracts audio, creates GIFs, and compresses video; ImageMagick resizes, makes PDFs, converts grayscale, and flattens transparency.

### 6.1 Downloaders

```bash
pkg install youtube-dl
# Download as MP3
youtube-dl -f bestaudio --extract-audio --audio-format mp3 <URL>
# Download best quality video
youtube-dl -f bestvideo+bestaudio <URL>
```

### 6.2 FFmpeg – Swiss Army Knife for Media

```bash
pkg install ffmpeg
# Convert video to GIF
ffmpeg -i input.mp4 -vf "fps=10,scale=320:-1" output.gif
# Extract audio
ffmpeg -i video.mp4 -q:a 0 -map a audio.mp3
# Compress with H.265
ffmpeg -i input.mp4 -vcodec libx265 -crf 28 output.mp4
```

### 6.3 ImageMagick – Image Processing

```bash
pkg install imagemagick
# Resize image
convert image.png -resize 50% smaller.png
# Merge JPGs to PDF
convert *.jpg -quality 80% optimized.pdf
# Grayscale
convert input.jpg -grayscale average output.jpg
# Remove transparency (flatten)
convert input.png -background white -flatten output.jpg
```


<a id="note-section-7"></a>

## 7. 🤖 AI & Machine Learning (On-Device)

Ollama provides a private offline chatbot after model download; the example model has 1B parameters. Scikit-learn supports text classification and sentiment analysis. Image recognition can use TensorFlow Lite, potentially requiring root for GPU acceleration. TensorFlow/PyTorch require custom or community precompiled builds; the source gives `pkg install tensorflow` as a community-build example to investigate.

### 7.1 Ollama – Run LLMs Locally

```bash
pkg install ollama
# Pull a small model (1B parameters)
ollama pull llama3.2:1b
# Run interactively
ollama run llama3.2:1b
# You can also use it as a server
ollama serve
```

### 7.2 Python ML Stack

```bash
pkg install python
pip install numpy pandas scikit-learn
# Note: For TensorFlow/PyTorch, search community builds (e.g., `pkg install tensorflow`)
```

### 7.3 Practical AI Applications

- Sentiment Analysis:
  ```python
  from sklearn.feature_extraction.text import TfidfVectorizer
  from sklearn.linear_model import LogisticRegression
  # ... (train or load model)
  ```


<a id="note-section-8"></a>

## 8. 🧠 System Administration & Diagnostics

Battery output includes level, temperature, and health. Wi-Fi output includes SSID, signal strength, and link speed; telephony information includes IMEI, model/manufacturer. Htop is an interactive alternative to Top. `pkg autoclean` removes old downloaded packages, while `pkg clean` clears the entire package cache.

### 8.1 Hardware Monitoring with Termux:API

```bash
termux-battery-status        # Battery %
termux-wifi-connectioninfo   # SSID, signal
termux-telephony-deviceinfo  # IMEI, model
```

### 8.2 Storage Management

```bash
df -h                         # Disk usage summary
du -sh ~/*                    # Size of each folder in home
ls -la /storage/emulated/0/   # Browse internal storage
```

### 8.3 Process Management

```bash
ps aux | grep python          # Find Python processes
kill -9 <PID>                 # Force kill
pkg install htop              # Interactive process viewer
```

### 8.4 System Maintenance

```bash
pkg autoclean                 # Remove old downloaded .deb files
pkg clean                     # Clear cache entirely
```


<a id="note-section-9"></a>

## 9. 🚀 Advanced Setups & Power‑User Features

The source lists Ubuntu, Kali, Fedora, Arch Linux, and Debian as distribution options; list availability before selecting one. Proot simulates root for package installation. VNC provides a Linux desktop without device root. Oh My Termux bundles Zsh, Neovim (including LazyVim in the source overview), Git, Herdr, and plugins to approximate desktop development. Termux-X11 supports experimental native GUI applications.

### 9.1 Full Linux Distributions with proot-distro

1. Install:
   ```bash
   pkg install proot-distro
   ```
2. List available distros:
   ```bash
   proot-distro list
   ```
3. Install Ubuntu:
   ```bash
   proot-distro install ubuntu
   ```
4. Login:
   ```bash
   proot-distro login ubuntu
   ```
   Now you're inside Ubuntu – use apt to install anything.
5. Arch Linux setup inside proot:
   - pacman -S sudo
   - ln -sf /usr/share/zoneinfo/Region/City /etc/localtime
   - echo "en_US.UTF-8 UTF-8" > /etc/locale.gen; locale-gen
   - useradd -m -G wheel myuser; passwd myuser
   - EDITOR=nano visudo and uncomment %wheel ALL=(ALL:ALL) ALL.

### 9.2 Graphical Desktop via VNC

Inside proot-distro Ubuntu:

```bash
apt update && apt install xfce4 tightvncserver -y
vncserver :1 -geometry 1280x720 -depth 24
```

On your phone/PC, install a VNC viewer (e.g., bVNC) and connect to localhost:5901 (or your phone's IP). Enter the password set during startup.

### 9.3 Terminal Customization (Zsh + Oh‑My‑Zsh)

```bash
pkg install zsh
sh -c "$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
# Choose Zsh as default: chsh -s zsh
```

### 9.4 Fun CLI Toys

```bash
pkg install figlet toilet cowsay cmatrix lolcat
# Example
cowsay "Hello from Termux" | lolcat
cmatrix
```

### 9.5 Oh My Termux – All‑in‑One Config

- Install:
  ```bash
  git clone https://github.com/PatrLim/Oh-My-Termux
  cd Oh-My-Termux
  bash install.sh
  ```
- This installs Neovim, Zsh, Git, Herdr, and many plugins.

### 9.6 Termux‑X11 (Native GUI Apps)

```bash
pkg install x11-repo termux-x11-nightly
# Run X11 applications (experimental)
termux-x11 &
export DISPLAY=:0
```


<a id="note-section-10"></a>

## 10. 📦 Essential Package Cheat Sheet

Additional installer references: **Termux-tools** (one-command setup for many security/development tools) and **TermuxAutomatorPro** (tool installation, project builds, server tunnels, and terminal customization).

Copy and run this to install a solid baseline:

```bash
pkg install -y \
  openssh \
  python \
  clang \
  git \
  vim \
  htop \
  nmap \
  ffmpeg \
  termux-api \
  proot-distro \
  nodejs \
  rust \
  golang \
  wget \
  curl \
  sqlite \
  redis \
  mariadb \
  zsh \
  neovim
```


<a id="note-section-11"></a>

## 11. ⚠️ Critical Warnings, Limitations & Security

Preserve SELinux and process isolation as security boundaries. Avoid unknown commands with sudo/root. Grant only needed permissions, especially storage, location, and camera; review them in Android settings. Shared storage is accessible through `/storage/emulated/0/` after `termux-setup-storage`. Heavy servers and AI models consume power and can cause thermal throttling. Release the wake lock with `termux-wake-unlock` when finished. Without root, use ports above 1024 such as 8000, 8080, or 8022 instead of 80/443. The source records CVE-2026-54574 and a pre-5.1.5 proot-distro symlink-escape issue allowing host-file writes; this source claim has not been independently checked.

### 11.1 No Root = Limited System Access

- Tools like iptables, raw sockets, binding to ports < 1024 are unavailable.
- Use proot (via proot-distro) to simulate root for package installs.

### 11.2 Battery & Performance

- Heavy loads drain battery quickly; use termux-wake-lock to prevent sleep but monitor battery.
- Thermal throttling may slow down the CPU; avoid extended heavy tasks.

### 11.3 Storage Permissions

- Run termux-setup-storage once.
- Access /sdcard via /storage/emulated/0/.

### 11.4 Android Kill Policy

- Background sessions may be killed. Use termux-wake-lock to hold a partial wake lock.
- Termux‑Services (runit) keeps services alive.

### 11.5 Network Port Restrictions

- Cannot bind to ports below 1024 without root. Use 8000, 8080, 8022, etc.

### 11.6 Security Vulnerabilities

- CVE-2026-54574: proot-distro before 5.1.5 has a symlink escape vulnerability. Fix:
  ```bash
  pkg upgrade proot-distro
  ```
- Permissions: Only grant minimal permissions (storage, camera if needed).
- Malware risk: Termux has been abused for data theft. Practice Zero Trust – only run trusted scripts.
- SELinux: Keep enabled to limit process capabilities.

### 11.7 Safe Usage Guidelines

- Install packages only from official Termux repositories.
- Regularly review granted permissions in Android settings.
- Keep everything updated: pkg update && pkg upgrade -y.
- Use ssh with key authentication only, disable password login in sshd_config.


<a id="note-section-12"></a>

## 12. Further help

Use Termux for portable development, automation, security education, server administration over SSH, or local AI. Respect others’ data and systems. For a specific project, share the goal with the r/termux community for scripting help.

## Notes from an installation run

From a saved terminal transcript.

- Installing `openssh` generates the RSA, ECDSA and Ed25519 host keys automatically.
- To run `ssh-agent` or `sshd` as services, install `termux-services`, then use `sv-enable ssh-agent` or `sv-enable sshd`.
- The same run also set up `proot-distro`, `clang`, `llvm`, `lld` and `pkg-config`.
