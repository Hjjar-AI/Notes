---
title: Termux Encyclopedia - installation and history
---

# Termux encyclopedia — installation and history

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Where Termux came from, why it exists, and how to install it in 2027 without ending up on the abandoned Play Store build.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Foreword: Why This Guide Exists
- Part 1: Genesis, History, and Core Philosophy
- Part 2: Installation – The Definitive Guide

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


## Current practice: where to install it in 2027

*Added January 2027, from the Termux wiki, the F-Droid listing and the maintainers' announcements about the Google Play build.*

### The Play Store build is an abandoned fork

This is the single most important fact about installing Termux today. The `com.termux` package on Google Play has been maintained by a different process since 2020 and is **not** built from the same sources, or signed with the same keys, as the official releases:

| Property | F-Droid / GitHub (official) | Google Play |
| --- | --- | --- |
| Maintained by | Termux upstream | A separate third-party process |
| Functionality | Current (`pkg`, all repositories) | Frozen at roughly the feature level of **v0.108** (2020) |
| Signing key | Upstream key | **Different key** |
| Companion apps (API, Boot, Float, Styling, Task, Widget) | Available, matching keys | Not published by the same signer |
| Status | Actively released | **Deprecated** — no updates |

Two practical consequences, both of which bite people in the middle of a workflow:

1. **You cannot update a Play install into an F-Droid install.** Android refuses an APK whose signature does not match the installed one. The only path is uninstall and reinstall — which deletes `/data/data/com.termux` and every file in `~`.
2. **You must uninstall *all* companion apps**, not just the base app. `Termux:API`, `:Boot`, `:Float`, `:Styling`, `:Task`, `:Widget` are signed separately; leaving one behind means the new base app cannot talk to it, and API calls fail with a permission or "not installed" error that looks like a bug in your script.

If the device currently runs the Play build, back up before switching:

```bash
# inside the old Termux: push $HOME somewhere the reinstall cannot delete
tar czf /sdcard/termux-home-$(date +%F).tgz -C ~ . 
ls -lh /sdcard/termux-home-*.tgz
```

Then uninstall everything, install from F-Droid, and restore:

```bash
tar xzf /sdcard/termux-home-$(date +%F).tgz -C ~
pkg update && pkg upgrade -y
```

### Install order that avoids the classic failure

1. Install **F-Droid** itself (from `f-droid.org`, not from a link in a chat message).
2. Install **Termux** from F-Droid. The listing is the authority on the current version and the minimum Android release; do not trust a version number quoted in a screenshot.
3. Install only the companion apps you will use, **from the same source, in the same session** — signature matching is per-app, and a mismatched set fails silently.
4. Open Termux and run:

```bash
pkg update -y && pkg upgrade -y
termux-setup-storage          # grants access to shared storage; asks for permission
pkg install termux-api        # only if the Termux:API app is installed too
```

`termux-setup-storage` creates `~/storage/` with symlinks (`shared`, `downloads`, `dcim`, `external-1`). It is a broad grant — everything on shared storage becomes readable — and it is required by almost every real workflow, so make the decision consciously rather than clicking through the dialog.

### Android 12 and later: the phantom process killer

Android 12 introduced a limit on child processes spawned by apps ("phantom processes"). Termux is exactly the kind of app it targets: run `sshd`, a language server, three `tmux` panes and a compiler, and Android starts killing them with no warning — the app stays open, the processes vanish.

Symptom: a long job dies at a random minute, `tmux` panes disappear, `sshd` stops accepting connections though the app looks alive.

Fixes, in order of reliability:

1. **Battery: Unrestricted.** Settings → Apps → Termux → Battery → *Unrestricted*. On some OEM skins this is under "App launch" or "Background activity" instead.
2. **Disable "Pause app activity if unused"** (same screen on Android 12+). Left on, an unused Termux is frozen.
3. **Lock the app in the recents screen** (the padlock icon, where the OEM provides one). Stops the task-killer sweeping it.
4. **`termux-wake-lock`** around long work, and `termux-wake-unlock` after — it holds a partial wake lock and shows a persistent notification, which is what keeps both the CPU and the process alive:

```bash
termux-wake-lock
ffmpeg -i in.mp4 -c:v libx264 -preset veryfast out.mp4
termux-wake-unlock
```

5. For the terminal-only case, `settings put global settings_enable_monitor_phantom_procs false` disables the killer system-wide through `adb` — it is a device-wide change, needs developer options, and resets on reboot. Treat it as a last resort, not a setup step.

### Why not just use a desktop VM or WSL instead

Because the phone is the device you always have. Termux runs natively on the same CPU, with no emulation layer, and can reach the phone's own sensors, SMS, camera and notification system through [Termux:API](termux-encyclopedia-03-termux-api-and-hardware.md). That combination — a real Linux userland plus the phone's hardware — is what nothing else on Android offers, and it is why the project is worth the installation friction.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
