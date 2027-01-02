---
title: Termux Encyclopedia - use cases and troubleshooting
---

# Termux encyclopedia — use cases and troubleshooting

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Novelty and real use, the troubleshooting chapter, and customisation.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 15: Fun and Novelty – Terminal Entertainment
- Part 16: Real-World Use Cases – Stories from the Community
- Part 17: Troubleshooting – The Ultimate Problem Solver
- Part 18: Customization – Make It Yours

---

## Part 15: Fun and Novelty – Terminal Entertainment

### 15.1 ASCII Art and Animations

Command Description Install
telnet towel.blinkenlights.nl Watch Star Wars Episode IV in ASCII. Built-in (telnet)
ssh netris.rocketnine.space Play Tetris over SSH. Built-in (ssh)
cmatrix Matrix digital rain. pkg install cmatrix
sl Steam locomotive (run when you mistype ls). pkg install sl
cowsay A talking cow. pkg install cowsay
figlet Text to ASCII banners. pkg install figlet
lolcat Rainbow text output. pkg install lolcat
fortune Random quotes. pkg install fortune
pipes.sh Animated pipes screensaver. pkg install pipes.sh
cacafire Fireworks in terminal. pkg install cacafire
asciiquarium Animated aquarium. pkg install asciiquarium

Example:

```bash
figlet "Hello World" | lolcat
cowsay -f tux "I love Termux"
```

### 15.2 Text-Based Games

Game Description Install
Dungeon (Dunnet) Classic text adventure. pkg install emacs; emacs -batch -l dunnet
Nethack Roguelike dungeon crawler. pkg install nethack
Angband Another roguelike. pkg install angband
2048 CLI The popular number game. git clone https://github.com/tiehuis/2048-cli.git
PacMan4console ASCII Pac-Man. pkg install pacman4console
Snake Classic Snake game. pkg install snake

### 15.3 Terminal Radio Player (Community Script)

The community has shared a full radio player script with:

· ASCII banner.
· Menu of stations.
· Network connectivity checks.
· Integration with mpv and ffmpeg for recording.
· Rclone backup to Google Drive.

### 15.4 Terminal-based Git Client

Use tig for a beautiful Git repository browser.

```bash
pkg install tig
tig
```

---


## Part 16: Real-World Use Cases – Stories from the Community

### 16.1 The Sysadmin

"I use Termux to connect to my Kubernetes clusters using kubectl. When I'm away from my desk, I can check on pod statuses, scale deployments, and even troubleshoot issues without needing a laptop. My team thinks I'm a wizard."

### 16.2 The Developer

"I maintain a 25K+ lines of code codebase entirely in Termux. I use Neovim with LSP, run tests, and push to GitHub. The phone is my main development machine when I travel."

### 16.3 The Student

"I used Termux to complete a React Native tutorial during a long train commute. I had a full development environment, and by the time I arrived, I had built a working app."

### 16.4 The Digital Nomad

"Termux + Dex + a portable monitor is my entire workstation. I can develop, take notes, and manage my business from a Samsung phone. I haven't used a laptop in months."

### 16.5 The Farmer

"I don't have a smart home, but I use Termux to automate my farm operations. I have scripts that organize my work photos by date, calculate feed costs, and even turn on irrigation systems via MQTT."

### 16.6 The AI Enthusiast

"I run a fully offline AI assistant on my phone. I use termux-speech-to-text and termux-tts-speak with Ollama. It helps me take notes, answer questions, and even control my smart devices via voice."

### 16.7 The Maker

"I use Termux to flash firmware to microcontrollers (ESP8266, Arduino) via USB-OTG. I can program and debug my IoT devices directly from my phone in the field."

---


## Part 17: Troubleshooting – The Ultimate Problem Solver

### 17.1 Package Installation Issues

Symptom Solution
Package not found Run pkg update first.
Unable to locate package Ensure you have the correct repository (e.g., x11-repo for graphical packages).
Download failed Check internet connection; try termux-change-repo to change mirror.
Key expired Update packages: pkg upgrade.
DPKG interrupted Run dpkg --configure -a.

### 17.2 Permission Errors

Symptom Solution
Permission denied on script chmod +x script.sh
Storage access denied Run termux-setup-storage and grant permission in Android settings.
Cannot write to /sdcard Use ~/storage/emulated/0 instead of /sdcard.
Operation not permitted You may need proot or root.

### 17.3 Process and Performance Issues

Symptom Solution
Screen off kills the process Use termux-wake-lock.
Termux is slow Use termux-change-repo for faster package downloads; limit background processes.
Out of memory Close other apps; use lighter packages.
Termux is killed by Android On Android 12+, disable the phantom process killer (requires ADB).

### 17.4 Network and Connectivity Issues

Symptom Solution
Cannot connect to SSH Check sshd is running: `ps aux
Ping fails Check internet connectivity; check DNS: dig google.com.
WiFi not available Check permissions in Android settings.
Port forwarding fails Ensure port is not blocked by firewall.

### 17.5 X11 and Desktop Issues

Symptom Solution
Blank screen Check DISPLAY variable; ensure termux-x11 :0 -ac is running.
DBus errors Install dbus-x11 inside proot: apt install dbus-x11.
No sound Start PulseAudio: pulseaudio --start.
Input not working Run setxkbmap us inside proot.
Poor performance Use a lighter desktop (LXDE, i3).

### 17.6 API Issues

Symptom Solution
command not found Ensure termux-api package is installed.
Permission denied Grant the permission in Android settings for that specific API (camera, location, etc.).
API returns error Check the JSON output for error messages.

### 17.7 Complete Reinstall (Nuclear Option)

1. Uninstall all Termux apps (main + add-ons).
2. Reinstall from F-Droid.
3. Restore backup (if available).
4. Run pkg update && pkg upgrade.

---


## Part 18: Customization – Make It Yours

### 18.1 Shell Customization (Zsh with Oh-My-Zsh)

```bash
pkg install zsh curl
sh -c "$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

### 18.2 Powerline and Starship Prompt

```bash
pkg install starship
echo 'eval "$(starship init bash)"' >> ~/.bashrc
```

### 18.3 Custom Aliases

Add to ~/.bashrc:

```bash
alias cpy='termux-clipboard-set'
alias pst='termux-clipboard-get'
alias ll='ls -la'
alias ..='cd ..'
alias ...='cd ../..'
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'
alias update='pkg update && pkg upgrade'
alias edit='nano'
```

### 18.4 Keyboard Configuration

Edit ~/.termux/termux.properties to add extra keys:

```
extra-keys = [['ESC','/', '-', 'HOME', 'END', 'PGUP', 'PGDN']]
```

### 18.5 Theme (Termux:Styling)

· Select from dozens of color schemes: monokai, solarized, dracula, nord, gruvbox, etc.
· Choose fonts like Fira Code for programming ligatures.

### 18.6 Motd (Message of the Day)

Create ~/.termux/motd.sh to display a custom message on startup.

```bash
#!/bin/bash
echo "Welcome to Termux!"
echo "Today is $(date)"
echo "Uptime: $(uptime | awk '{print $3}')"
```

---


## Current practice: the errors people actually hit

*Added January 2027. Each entry below is a message you will see verbatim; the diagnosis is the part that is hard to search for.*

### Error to cause to fix

| Message | Cause | Fix |
| --- | --- | --- |
| `CANNOT LINK EXECUTABLE "...": library "libX.so" not found` | A leftover `tur-repo` package pulled a newer library, or an interrupted upgrade | `pkg remove tur-repo`, `pkg upgrade -y`, reinstall the affected package |
| `E: Unable to locate package foo` | Repo not added (`x11-repo`, `root-repo`), or a stale mirror index | Add the repo, or `termux-change-repo`, then `pkg update` |
| `Signature verification failed` | Old `termux-keyring`, or a mirror serving a mismatched `Release` file | `pkg upgrade termux-keyring`; `termux-change-repo` |
| `dpkg was interrupted, you must manually run 'dpkg --configure -a'` | An upgrade was killed (battery, phantom killer, closed terminal) | `dpkg --configure -a`, then `apt --fix-broken install` |
| `Permission denied` writing to `/sdcard` | Shared storage not set up, or scoped storage restrictions | `termux-setup-storage`, then write to `~/storage/shared/...` |
| `No space left on device` | `$PREFIX` or `~` is full | `df -h $PREFIX ~`, `pkg clean`, remove build directories, move media to `/sdcard` |
| Command hangs with no output (API) | Termux:API app missing or signed differently | Install the app from the same source as the base app |
| `sshd` unreachable after a while | Screen off → process frozen or killed | Battery Unrestricted, `termux-wake-lock`, disable "Pause app activity if unused" |
| Job dies at a random minute | Android 12+ phantom-process killer | See [installation](termux-encyclopedia-01-installation-and-history.md#android-12-and-later-the-phantom-process-killer) |
| `error: only position independent executables (PIE) are supported` | Running a binary built for a non-Android target | Use the Termux package, or `proot-distro` |
| `bash: /system/bin/sh: ...: not found` in scripts | Script has CRLF line endings from a Windows editor | `sed -i 's/\r$//' script.sh` |
| `pip install` fails compiling a C extension | Missing headers, or no wheel for `aarch64` | `pkg install python-numpy`-style prebuilt package, or `pkg install build-essential` and a lot of patience |

### First-line diagnostics

Keep these four commands in muscle memory:

```bash
termux-info                                  # version, device, Android level, repos
uname -a                                     # kernel and architecture
df -h $PREFIX ~ /sdcard                      # space, in three places
pkg upgrade -y                               # fixes a surprising share of everything
```

`termux-info` output is also what the issue tracker will ask for first, so it is worth running *before* the problem, to know what "normal" looks like.

For the app-level view, `logcat` shows why Android killed something (needs `android-tools`, and on newer Android versions a normal app can only see its own logs):

```bash
logcat -d | grep -i -E 'termux|lowmemorykiller|phantom'
```

### Recovering a broken install

When `$PREFIX` is genuinely wedged, there are three escalating options. Back up `~` before any of them.

```bash
# 1. repair packages in place
dpkg --configure -a && apt --fix-broken install && pkg upgrade -y

# 2. reset the package tree, keeping your files
termux-reset         # removes installed packages from $PREFIX; $HOME is untouched
pkg update && pkg upgrade -y

# 3. full reinstall (last resort)
tar czf /sdcard/termux-home-$(date +%F).tgz -C ~ .
# uninstall the app, reinstall from F-Droid, then:
termux-setup-storage && tar xzf /sdcard/termux-home-$(date +%F).tgz -C ~
```

The backup line is the important one: it makes option 3 a twenty-minute inconvenience instead of a data loss. Run it on a schedule (see [desktops and automation](termux-encyclopedia-06-desktops-and-automation.md)) rather than deciding to do it later.

### Use cases where Termux is the right tool

| Task | Why the phone wins | Watch out for |
| --- | --- | --- |
| SSH jump box / remote admin | Always with you, on the same network as the problem | Battery restrictions killing `sshd` |
| Log and note capture into a Git repo | Capture in the moment, `git push` later | Editor friction; `neovim` + `tmux` is the answer |
| Media conversion and download for offline use | The media is already on the phone | Heat and storage |
| Field data collection with sensors | Real sensors, real GPS, no extra hardware | Screen-off sensor throttling |
| Learning Linux without a VM | Real shell, real compiler, no emulator penalty | No root means some tutorials do not apply |
| On-device CI for a small project | Runs the tests where you are | Not Docker; runners needing glibc need `proot-distro` |
| Small always-on service (webhook receiver, poller) | Cheap, low power, already on | Doze mode delays; never expose it publicly without TLS and auth |

### Use cases where it is the wrong tool

Anything needing Docker or kernel features, anything needing GPU compute, long CPU-bound builds, anything with a hard latency requirement, and anything that must run unattended for months without a charger. A €5 VPS outperforms a phone for all of those, and saying so early saves a week.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
