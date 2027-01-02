---
title: Termux Encyclopedia Volume 1 — Foundations and the command line
---

# Termux encyclopedia, Volume 1 — Foundations and the command line

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Why the guide exists, where Termux came from, how to install it, the command line itself, and package management. Part of the [Termux encyclopedia](termux-encyclopedia.md), which indexes all four volumes; the text below is the original reference, unchanged.

Other volumes:

- [Volume 2 — API, networking and development](termux-encyclopedia-2-api-networking-and-development.md)
- [Volume 3 — Desktops, automation, AI and security](termux-encyclopedia-3-desktops-automation-and-security.md)
- [Volume 4 — Use cases, troubleshooting and tuning](termux-encyclopedia-4-use-cases-troubleshooting-and-tuning.md)

---

## Foreword: Why This Guide Exists

This document aims to be the single most comprehensive, exhaustive, and meticulously detailed reference for Termux ever assembled. It is not a quick-start guide nor a superficial overview. It is a deep dive into every facet of the application, its ecosystem, its capabilities, and its community. Whether you are a curious beginner, a seasoned sysadmin, a mobile developer, or a digital nomad, this encyclopedia is designed to serve as your constant companion.

Termux is more than an app. It is a movement towards freedom, flexibility, and the democratization of computing power. In a world of walled gardens and locked-down devices, Termux stands as a bastion of the open-source ethos, proving that your phone is not just a consumption device but a powerful creation tool.

---

## Part 1: Genesis, History, and Core Philosophy

### 1.1 The Origins of Termux

Termux was created by a group of developers who saw the potential of the Android platform as a full-fledged computing environment. The project began in 2015, driven by the desire to bring a genuine Linux userland to Android devices without requiring root access. The initial versions were simplistic, offering a basic Bash shell and a handful of utilities. Over the years, it evolved into a mature, robust ecosystem with thousands of packages and millions of users worldwide.

#### 1.1.1 The Founding Principles

The core principles guiding Termux's development have remained consistent:

· Accessibility: Provide a powerful Linux environment to any Android user, regardless of their technical background or device privileges.
· Openness: Maintain a fully open-source codebase, allowing for community contributions, audits, and forks.
· Freedom: Offer a tool that enables users to do what they want with their devices, from development to automation to learning.
· Simplicity: Strive for ease of use while retaining the raw power of the command line.

#### 1.1.2 The Google Play Saga

A pivotal chapter in Termux's history was the decision to move away from the Google Play Store. Starting in 2020, Google Play's policy changes required apps to target newer Android APIs, which broke Termux's ability to run certain packages. The version on the Play Store became stagnant and incompatible with the latest repositories. The development team decided to abandon the Play Store entirely, directing users to F-Droid and GitHub. This move, while initially confusing, was essential to the project's survival and growth. Today, the Play Store version is officially deprecated and considered a "trap" for new users.

### 1.2 Under the Hood: Technical Architecture

To truly master Termux, it is essential to understand how it works beneath the surface.

#### 1.2.1 The Android Kernel and Bionic Libc

Termux runs on top of the Android kernel, which is a modified Linux kernel. However, Android uses a custom C library called Bionic. Bionic is optimized for mobile devices and is smaller and faster than the standard GNU C Library (glibc) used in most desktop Linux distributions. This means that many desktop Linux binaries cannot run directly on Termux without emulation or compatibility layers.

#### 1.2.2 The Termux File System

Termux maintains its own file system hierarchy, isolated from the main Android system:

· Base directory: /data/data/com.termux/files
· Home directory: /data/data/com.termux/files/home (symlinked to ~)
· Executables: /data/data/com.termux/files/usr/bin
· Libraries: /data/data/com.termux/files/usr/lib
· Configuration: /data/data/com.termux/files/usr/etc

This isolation is a key security feature. It means that even if you accidentally run a destructive command like rm -rf /, you will only delete the Termux environment, not the entire phone.

#### 1.2.3 The Sandbox and Permissions

Termux operates within the Android application sandbox. It has limited permissions by default. It can only access:

· Its own internal file system.
· The external storage directories provided via the Storage Access Framework (SAF) or the termux-setup-storage command.
· Hardware features (via the Termux:API plugin), which require explicit user consent.

#### 1.2.4 Proot: The Chroot Alternative

Since Termux cannot use the traditional chroot system call without root, it relies on proot. Proot is a user-space implementation of chroot, mount --bind, and ptrace. It allows Termux to run a completely different root file system (e.g., Debian, Ubuntu, Arch) without any special privileges. This is the foundation of proot-distro.

### 1.3 The Philosophy of "Purpose"

As repeated by the community, Termux is an "empty shell." It does not come with a specific purpose. It is a tool, and like any tool, its value is determined by how it is used. Installing Termux without a goal will lead to confusion and disillusionment. Successful users approach Termux with a question: "What problem do I want to solve?" The answers range from "I want to learn Linux" to "I want to automate my photo backup" to "I want to run a local AI model."

---

## Part 2: Installation – The Definitive Guide

### 2.1 Prerequisites and System Requirements

Before you begin, ensure your device meets the minimum requirements:

· Android Version: 7.0 (Nougat) or higher. Newer versions (10+) are recommended for better compatibility with modern packages.
· Storage Space: At least 500 MB of free storage (Termux itself is ~50 MB; packages can take up to 2-3 GB).
· CPU Architecture: Supports ARM, ARM64, x86, and x86_64. ARM64 (aarch64) is the most common and well-supported.
· Internet Connection: Required for package installation and updates.

### 2.2 Where to Download: The Goldilocks Principle

Source Link Recommendation
F-Droid https://f-droid.org/packages/com.termux/ Highly Recommended – Stable, automatic updates, verified signatures.
GitHub Releases https://github.com/termux/termux-app/releases For bleeding-edge features and testing.
Google Play Do Not Use Deprecated and Broken. Packages will fail to install.

### 2.3 Installation Steps for the Main App

1. Download the APK from F-Droid or GitHub.
2. Enable "Unknown Sources" in your Android settings if required (Android 7-8 only; newer versions prompt you during installation).
3. Install the APK.
4. Open the app. Do not panic if the screen is blank—this is normal.

### 2.4 Installing the Add-ons (Plugins)

Add-on Purpose Installation Note
Termux:API Access hardware (camera, GPS, SMS, etc.) Install app, then pkg install termux-api.
Termux:Styling Change colors, fonts, and keyboard. Install app from F-Droid.
Termux:Widget Run scripts from the home screen. Install app. Place scripts in ~/bin.
Termux:Boot Run scripts at device boot. Install app. Place scripts in ~/.termux/boot/.
Termux:Float Floating window mode. Install app.
Termux:X11 Run graphical applications. Install app, then pkg install termux-x11.

### 2.5 The First-Time Setup Script

Automate the initial setup with this script:

```bash
#!/bin/bash
# setup.sh – Complete Termux First-Time Setup

# Update and upgrade
pkg update -y && pkg upgrade -y

# Grant storage access
termux-setup-storage

# Install essential packages
pkg install -y python git curl wget nano vim openssh termux-api proot proot-distro

# Install extra repositories
pkg install -y x11-repo tur-repo

# Set up a basic .bashrc with aliases
echo "alias cpy='termux-clipboard-set'" >> ~/.bashrc
echo "alias pst='termux-clipboard-get'" >> ~/.bashrc
echo "alias ll='ls -la'" >> ~/.bashrc
echo "alias ..='cd ..'" >> ~/.bashrc
echo "alias ...='cd ../..'" >> ~/.bashrc
source ~/.bashrc

# Display completion message
echo "Setup complete! Termux is ready to use."
```

Run with: chmod +x setup.sh && ./setup.sh

---

## Part 3: The Linux Command Line – An Exhaustive Reference

### 3.1 File System Navigation and Management

Command Syntax Description Extended Notes
ls ls -la List files and directories. -l (long format), -a (all, including hidden), -h (human-readable sizes).
cd cd ~/storage/downloads Change directory. cd - returns to the previous directory.
pwd pwd Print working directory. Shows absolute path.
mkdir mkdir -p project/src Create a directory. -p creates parent directories if they don't exist.
rmdir rmdir empty_folder Remove an empty directory. Fails if folder is not empty.
rm rm -rf folder_name Remove files or directories. DANGEROUS: -r recursive, -f force. Use with extreme caution.
cp cp -r source dest Copy files or directories. -r for directories, -i for interactive prompt.
mv mv old_name new_name Move or rename. Can also move files between directories.
touch touch file.txt Create empty file or update timestamp. Also used to create lock files.
cat cat file.txt Display file content. Use less for large files.
less less log.txt View file content page by page. Press q to quit, / to search.
head head -n 20 file.txt Display first N lines. Default is 10.
tail tail -f log.txt Display last N lines, with real-time updates. -f for "follow" (great for logs).
ln ln -s target link Create symbolic links. -s for symbolic (soft) link. Hard links are not supported on Android.

### 3.2 Text Processing and Searching

Command Syntax Description Advanced Use
grep grep "error" log.txt Search for patterns. -r recursive, -i case-insensitive, -v invert.
ripgrep (rg) rg "TODO" ./src Faster, modern grep. Automatically ignores .gitignore files.
sed sed 's/old/new/g' file.txt Stream editor. Can replace text in files directly with -i.
awk awk '{print $1}' data.csv Pattern scanning and text processing. Powerful for data extraction and reporting.
cut cut -d',' -f2 data.csv Extract columns from delimited files. -d delimiter, -f field.
sort sort -n file.txt Sort lines. -n numeric, -r reverse, -u unique.
uniq uniq -c file.txt Report or omit repeated lines. -c count occurrences.
wc wc -l file.txt Word count. -l lines, -w words, -c characters.

### 3.3 Process Management

Command Description
ps aux List all running processes.
top Real-time process viewer.
htop Enhanced top with mouse support.
kill PID Terminate a process by ID.
killall process_name Terminate all processes with that name.
jobs List background jobs in the current shell.
bg Resume a suspended job in the background.
fg Bring a background job to the foreground.
nohup Run a command immune to hangups (use & to background).

### 3.4 Disk and Storage Management

Command Description
df -h Show disk usage for all mounted file systems.
du -sh * Show total size of each item in the current directory.
du -h --max-depth=1 Show sizes of subdirectories.
mount Show mounted file systems.
umount Unmount a file system (requires root/proot).

### 3.5 User and Permissions Management

Command Description
whoami Show current username.
passwd Change password for the current user.
chmod Change file permissions (e.g., chmod +x script).
chown Change file ownership (requires root/proot).
su Switch user (requires root/proot).

### 3.6 The Hidden Power: Environment Variables

Environment variables configure the behavior of the shell and programs.

Variable Description Example
PATH List of directories to search for executables. export PATH=$PATH:~/bin
HOME Home directory. Default is /data/data/com.termux/files/home.
PREFIX Termux installation directory. Default is /data/data/com.termux/files/usr.
TERM Terminal type. export TERM=xterm-256color
EDITOR Default text editor. export EDITOR=nano
LANG Language/locale setting. export LANG=en_US.UTF-8

---

## Part 4: Package Management – The Heart of Termux

### 4.1 Understanding the pkg Command

pkg is a wrapper around apt that automatically handles permissions and fixes common issues. Use pkg in all cases to avoid problems.

#### 4.1.1 Core pkg Commands

Command Description Example
pkg update Refresh the package list. pkg update
pkg upgrade Upgrade all installed packages. pkg upgrade -y
pkg install Install a package. pkg install python
pkg uninstall Remove a package. pkg uninstall vim
pkg list-installed List installed packages. pkg list-installed
pkg search Search for a package. pkg search ffmpeg
pkg show Show package details. pkg show nodejs
pkg files List files installed by a package. pkg files git
pkg reinstall Reinstall a package. pkg reinstall openssh
pkg clean Remove downloaded .deb files (frees space). pkg clean

#### 4.1.2 Repository Management

Termux uses multiple repositories to organize packages:

Repository Purpose Installation Command
main Core packages (default). Included.
root Packages that require root (still usable with proot). pkg install root-repo
x11 Graphical and desktop-related packages. pkg install x11-repo
tur Third-party user repository (code-server, etc.). pkg install tur-repo

To change the mirror (if downloads are slow):

```bash
termux-change-repo
```

Controls: SPACE to select, ENTER to confirm.

### 4.2 Advanced Package Management with apt

While pkg is recommended, you can also use apt directly for more granular control.

Command Description
apt update Update package index.
apt upgrade Upgrade packages.
apt install Install package.
apt remove Remove package.
apt purge Remove package and configuration files.
apt autoremove Remove unused dependencies.
apt clean Clean package cache.

### 4.3 The Complete Package Catalog (Essential Picks)

Category Package Description
Essentials python Python 3 interpreter.
 git Version control.
 curl HTTP client.
 wget Download utility.
 nano Simple text editor.
 vim Advanced text editor.
 openssh SSH client and server.
 termux-api Hardware integration.
 proot User-space chroot.
Development clang C/C++ compiler.
 gcc GNU C compiler (alternative).
 make Build automation.
 cmake Cross-platform build system.
 nodejs JavaScript runtime.
 ruby Ruby interpreter.
 golang Go language.
 rust Rust language.
 openjdk-17 Java development kit.
 php PHP interpreter.
 lua Lua interpreter.
Networking nmap Network scanner.
 iperf3 Bandwidth measurement.
 tcpdump Packet capture.
 netcat-openbsd Networking Swiss Army knife.
 dnsutils DNS tools (dig, nslookup).
Text Processing ripgrep Faster grep.
 jq JSON processor.
 yq YAML processor.
 csvkit CSV manipulation tools.
Multimedia ffmpeg Audio/video conversion.
 yt-dlp YouTube/downloader.
 imagemagick Image editing.
 exiftool Metadata viewer/editor.
 mpv Media player.
System Tools htop Interactive process viewer.
 tmux Terminal multiplexer.
 zsh Enhanced shell.
 fish Friendly interactive shell.
 cronie Cron scheduler.
 rsync Fast file synchronization.
 rclone Cloud storage sync.
 proot-distro Install Linux distros.
Database sqlite Lightweight SQL database.
 mariadb MySQL compatible.
Web Servers nginx High-performance web server.
 apache2 Apache web server.
Fun cmatrix Matrix rain.
 sl ASCII train.
 cowsay Talking cow.
 figlet ASCII banners.
 lolcat Rainbow output.

---


---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux hub](README.md)
