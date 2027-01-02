---
title: Termux Encyclopedia - AI, emulation and security
---

# Termux encyclopedia — AI, emulation and security

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Local models on a phone, QEMU and proot, hardening the shell, and the deeper Android integration paths (ADB, Shizuku, `am`).

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 11: Artificial Intelligence and Large Language Models
- Part 12: Emulation and Virtualization
- Part 13: Security, Hardening, and Privacy
- Part 14: Advanced Android Integration (ADB, Shizuku, am)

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


## Current practice: what a phone can actually run, and how to keep it

*Added January 2027. Package availability differs per mirror — run `pkg search` before assuming anything below is packaged on your device.*

### Local models: the arithmetic first

A phone has 4–12 GB of RAM, of which Android and the user's apps occupy 2–4 GB. A quantised model needs roughly its file size plus 20% for the context window. That gives:

| Model size (Q4_K_M) | RAM needed | Realistic experience |
| --- | --- | --- |
| 1–2 B parameters (~0.7–1.5 GB) | 1.5–2 GB | Usable, several tokens/s, decent for autocomplete and short answers |
| 3–4 B (~2–2.5 GB) | 3 GB | The practical ceiling on 8 GB phones |
| 7–8 B (~4.5 GB) | 5.5 GB | Only on 12 GB devices, and Android will fight you for it |
| 13 B+ | 9 GB+ | Not on a phone |

Speed: expect single-digit tokens per second on CPU-only inference. That is fine for batch work (summarise 200 notes overnight) and painful for chat.

### Getting an inference engine running

There is no GPU compute path exposed to Termux, so everything is CPU (or `hexagon`/OpenCL on a few devices through vendor-specific builds, which is not a portable answer). Three routes, in order of how often they work:

1. **A packaged engine**, if your mirror has one — search first:

```bash
pkg search llama        # or: pkg search ollama
pkg show <the-package-you-found>
```

2. **Build from source.** `llama.cpp` builds with `cmake` and `clang` from `build-essential`, and its build script handles ARM64 with NEON:

```bash
pkg install git cmake build-essential
git clone https://github.com/ggml-org/llama.cpp ~/src/llama.cpp
cmake -S ~/src/llama.cpp -B ~/src/llama.cpp/build -DCMAKE_BUILD_TYPE=Release -DLLAMA_CURL=OFF
cmake --build ~/src/llama.cpp/build -j4 --target llama-cli llama-server
```

Building takes 10–30 minutes on a phone and will make it warm. Do it with a wake lock and on a charger.

3. **Ollama inside `proot-distro`**, because the official Ollama Linux builds link glibc and will not run natively in Termux:

```bash
proot-distro install ubuntu
proot-distro login ubuntu
# inside: install Ollama from its Linux install script, then
ollama run llama3.2:1b
```

This works and is slow: `proot` adds overhead on every syscall, and there is still no GPU. It is the right answer only if you specifically need Ollama's model registry and API shape.

Model files are large: a 4 GB GGUF will not fit comfortably in `$PREFIX` alongside a compiler toolchain. Keep them on shared storage and load from there:

```bash
llama-cli -m ~/storage/shared/models/qwen2.5-1.5b-instruct-q4_k_m.gguf -p "Summarise:" -n 200
```

### Emulation: QEMU versus proot, and why proot usually wins

| Guest | Mechanism | Speed | Use |
| --- | --- | --- | --- |
| Debian/Ubuntu **aarch64** | `proot-distro` (no emulation, same instruction set) | 70–95% of native | Development, glibc software, desktops |
| x86_64 Linux | QEMU TCG (full CPU emulation) | 2–10% of native | Almost never on a phone |
| Retro consoles | Emulator apps, not Termux | Native | Use a dedicated app |

There is no KVM on an unrooted Android device, so QEMU runs in pure software-emulation mode (TCG). Booting a minimal x86_64 Linux to a shell takes tens of minutes; anything graphical is hopeless. If you need a *different architecture*, the honest answer is a remote server, not a phone.

`proot-distro` is the one to use daily:

```bash
pkg install proot-distro
proot-distro list
proot-distro install alpine      # smallest, fastest to install
proot-distro login alpine --shared-tmp
```

It is not isolation — `proot` fakes `chroot`, `uid` and `mount` with ptrace, and a process inside can reach your Termux home if you let it. Treat a `proot-distro` guest as *the same machine* for security purposes, because it is.

### Security, for a device that is also a phone

Termux changes the threat model of the whole device: a shell with access to shared storage, the clipboard, SMS and the camera, running on a device that is with you everywhere.

**What to do, in priority order:**

1. **Never run `curl … | bash`,** and never run an install script from a tutorial. The permission model means an untrusted script gets everything Termux has: [Termux:API](termux-encyclopedia-03-termux-api-and-hardware.md) permissions included. Download, read, then run.
2. **Keys, not passwords.** `ssh-keygen -t ed25519`, `ssh-copy-id`; `PasswordAuthentication no` in `sshd_config`; a passphrase on the key, with `ssh-agent` in `~/.bashrc`.
3. **Scope `termux-setup-storage` deliberately.** It grants read (and on newer Android, write) access to shared storage — photos, downloads, other apps' exported files. Revoke it in Android settings when you are not using it.
4. **Keep the base system patched.** `pkg upgrade` monthly. An out-of-date `openssh`, `libcurl` or `openssl` on a device that joins café Wi-Fi is the realistic risk, far more than anything exotic.
5. **Back up `~` off-device.** The single most likely disaster is losing the app's data — a reinstall from a different source (Play vs F-Droid) destroys it, and so does "Clear storage". A weekly `tar` to `/sdcard` plus a sync somewhere else is the whole insurance policy.
6. **Assume the clipboard is shared.** Android 10+ restricts background clipboard access, but Termux:API can still read it when invoked. Do not paste secrets into a shell you are about to log.
7. **GPG for anything you care about**: `pkg install gnupg`, `gpg --full-generate-key`, and keep the private key off the phone (a hardware token or an encrypted backup), because a phone is lost more often than a laptop.

**Deeper Android integration, and its risks.** `pkg install android-tools` gives you `adb`. Android 11+ supports wireless debugging with pairing:

```bash
adb pair 192.168.1.20:37421        # code shown in Developer options
adb connect 192.168.1.20:5555
adb shell pm list packages | grep -i termux
adb shell am start -n com.example/.MainActivity
```

Shizuku exposes a similar ADB-level shell to apps without a PC, and `rish` gives you a shell with those privileges. Both are genuinely powerful — `pm disable-user`, `settings put`, `am force-stop` — and both mean a script in Termux can uninstall apps or change system settings. Only on your own device, only with the pairing code read by you, and revoke wireless debugging when finished.

**The legal line:** everything in this section is legitimate on hardware you own. Using these techniques against a device or network you do not own, without written permission, is a criminal offence in most jurisdictions — including Canada (Criminal Code s. 342.1) and under Syria's 2025 Decision 24/T regime for app-based services. The tools do not know the difference; you have to.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
