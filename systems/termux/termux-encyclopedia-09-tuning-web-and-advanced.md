---
title: Termux Encyclopedia - tuning, web stacks and advanced topics
---

# Termux encyclopedia — tuning, web stacks and advanced topics

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Performance, external storage, data science, web stacks, CI, ethical security testing, game development, community, the FAQ and what comes next.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 19: Performance Optimization and Resource Management
- Part 20: External Storage and USB Peripherals
- Part 21: Data Science and Scientific Computing
- Part 22: Web Development Stacks and Server Environments
- Part 23: CI/CD and GitHub Actions Integration
- Part 24: Reverse Engineering and Penetration Testing (Ethical)
- Part 25: Game Development and Graphics Programming
- Part 26: Community Resources and Further Learning
- Part 27: Frequently Asked Questions (FAQ)
- Part 28: The Future of Termux
- Part 29: Conclusion – The Journey Awaits

---

## Part 19: Performance Optimization and Resource Management

### 19.1 Monitoring Resources

Command Description
htop Real-time CPU, memory, and process usage.
df -h Disk usage per file system.
du -sh * Total size of items in the current directory.
free -m Memory usage.
uptime System uptime and load average.

### 19.2 Reducing Memory Usage

· Use lighter packages: nano over emacs.
· Avoid running unnecessary background services.
· Use swap (requires proot or root) to extend virtual memory.

### 19.3 Storage Management

```bash
# Clean package cache
pkg clean

# Remove unused dependencies
pkg autoremove

# Remove old logs
rm -rf ~/.cache/*

# Find large files
find ~ -type f -size +100M
```

### 19.4 CPU Optimization

· Disable CPU-heavy animations in the desktop environment.
· Use nice to lower the priority of non-critical processes.

---


## Part 20: External Storage and USB Peripherals

### 20.1 Accessing SD Card and USB Drives

· Internal storage: ~/storage/emulated/0
· External SD card: /storage/XXXX-XXXX (use ls /storage to find it).

### 20.2 USB OTG

· Connect a flash drive or keyboard via USB OTG.
· Use termux-usb to detect devices.
· Mount drives (requires root or proot).

### 20.3 Connecting External Input Devices

· Bluetooth keyboards and mice work out of the box.
· Use Hacker's Keyboard app for better key support on screen.

---


## Part 21: Data Science and Scientific Computing

### 21.1 Python Data Stack

```bash
pkg install python
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
```

### 21.2 GNU Octave (MATLAB Alternative)

```bash
pkg install octave
octave
```

### 21.3 R Programming Environment

```bash
pkg install r-base
R
```

### 21.4 Jupyter Notebook

```bash
pip install jupyter
jupyter notebook --ip=127.0.0.1 --no-browser
```

Then access via http://localhost:8888.

### 21.5 Scientific Calculators

· bc – arbitrary precision calculator.
· qalc – unit converter and calculator.

---


## Part 22: Web Development Stacks and Server Environments

### 22.1 LAMP Stack (Linux, Apache, MySQL, PHP)

Inside proot-distro (Debian):

```bash
apt install apache2 mysql-server php php-mysql
systemctl start apache2
systemctl start mysql
```

### 22.2 MEAN/MERN Stack

```bash
npm install -g express-generator create-react-app
```

### 22.3 Static Site Generators

· Jekyll: gem install jekyll bundler
· Hugo: Download binary, run.
· Pelican: Python-based.

### 22.4 Lightweight Web Servers

· Python: python -m http.server 8080
· Node: npx serve
· PHP: php -S localhost:8000
· Nginx/Apache (via proot).

### 22.5 Reverse Proxies and Tunneling

· Ngrok: Expose local server to public internet.
· Cloudflare Tunnel: More secure alternative.

---


## Part 23: CI/CD and GitHub Actions Integration

### 23.1 Act: Run GitHub Actions Locally

Inside proot-distro:

```bash
curl -s https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash
act
```

### 23.2 Jenkins Agent

```bash
pkg install openjdk-17
wget https://get.jenkins.io/war-stable/latest/jenkins.war
java -jar jenkins.war
```

### 23.3 Automated Deployment Scripts

```bash
#!/bin/bash
cd ~/project
git pull origin main
npm install
npm run build
rsync -av build/ user@server:/var/www/
```

---


## Part 24: Reverse Engineering and Penetration Testing (Ethical)

### 24.1 Ethical Pentesting Tools

Tool Install Description
nmap pkg install nmap Network scanning.
netcat pkg install netcat-openbsd Networking Swiss Army knife.
hydra pkg install hydra Password cracking.
sqlmap pkg install sqlmap SQL injection testing.
metasploit (via proot) Exploit framework.

⚠️ Legal Warning: Only use these tools on systems you own or have explicit permission to test. Unauthorized penetration testing is illegal.

### 24.2 Reverse Engineering Tools

Tool Install Description
apktool pkg install apktool Decompile APK files.
dex2jar pkg install dex2jar Convert DEX to JAR.
radare2 pkg install radare2 Binary analysis and reverse engineering.
gdb (via proot) GNU Debugger.

---


## Part 25: Game Development and Graphics Programming

### 25.1 SDL2 Development

```bash
pkg install sdl2 sdl2-image sdl2-mixer sdl2-ttf
gcc -o game main.c -lSDL2 -lSDL2_image -lSDL2_mixer
```

### 25.2 OpenGL ES

Use mesa libraries (via proot) to compile OpenGL ES programs.

### 25.3 Love2D Game Engine

```bash
pkg install love
love mygame.love
```

### 25.4 TIC-80 Fantasy Console

```bash
pkg install tic-80
tic80
```

---


## Part 26: Community Resources and Further Learning

### 26.1 Official Resources

Resource URL
Official Wiki wiki.termux.com
GitHub Repo (App) github.com/termux/termux-app
GitHub Repo (Packages) github.com/termux/termux-packages
Subreddit reddit.com/r/termux
Donation Page termux.dev/en/donate.html

### 26.2 Community Projects

· Termux-Desktops (LinuxDroidMaster): Setup scripts for various desktop environments.
· Termux-Packages: The main package repository.
· Termux-Apps: Collection of scripts and utilities.

### 26.3 Arch Wiki (Highly Recommended)

The Arch Linux Wiki is applicable to Termux for many topics:

· Pacman Rosetta
· Systemd (though Termux uses runit)
· Network Configuration

### 26.4 Learning Resources

· Linux Journey: Interactive Linux learning.
· Codecademy: Free interactive coding courses.
· The Bash Guide: Excellent Bash scripting tutorial.

---


## Part 27: Frequently Asked Questions (FAQ)

Q1: Can Termux brick my phone?

A: No. Termux runs in a sandbox and cannot modify the core Android system. The worst that can happen is you accidentally delete your Termux environment, which can be fixed by reinstalling.

Q2: Do I need to root my phone?

A: No. Termux works perfectly without root. Some advanced features (like chroot or USB access) may require root, but most functionality does not.

Q3: Can I run Docker or Podman on Termux?

A: No. Docker and Podman require kernel features that Android does not provide. However, you can use proot or chroot for similar isolation.

Q4: Can I run X11/Desktop on a non-rooted device?

A: Yes. Termux:X11 works with proot-distro without root. The performance may be limited, but it works.

Q5: How do I install APKs from Termux?

A: Use ADB: adb install path/to/app.apk.

Q6: Is Termux a security risk?

A: Termux itself is secure. However, if you run untrusted scripts or grant unnecessary permissions to Termux:API, you could expose your data. Always review scripts before running them.

Q7: Can I use Termux for ethical hacking?

A: Yes, you can install tools like nmap and sqlmap. However, using them on systems you don't own is illegal. Use them for learning on your own lab environment.

Q8: How do I update Termux?

A: Update via F-Droid or download the latest APK from GitHub. Package updates are handled by pkg upgrade.

Q9: Can I run background services?

A: Yes. Use termux-services (runit) or cron for scheduled tasks. Use termux-wake-lock to prevent the phone from sleeping.

Q10: Why do packages fail to install?

A: Usually because you haven't updated (pkg update) or you're using the outdated Play Store version. Install from F-Droid.

---


## Part 28: The Future of Termux

Termux continues to evolve. The development team and community are actively working on:

· Better Android 14+ compatibility: Addressing changes in scoped storage and process management.
· Improved proot performance: Faster emulation and better resource usage.
· More packages: Expanding the repository with new tools and libraries.
· Official GitHub Actions: Automated builds and releases.
· Better integration with Android's newer features (Material You, etc.).

As of 2025, Termux remains the premiere Linux environment for Android, with a passionate community and a bright future.

---


## Part 29: Conclusion – The Journey Awaits

This encyclopedia has covered every conceivable aspect of Termux—from installation to advanced integration, from coding to automation, from multimedia to AI. The journey of learning Termux is never truly complete; there is always a new command to discover, a new script to write, a new problem to solve.

Termux is not just an app. It is a statement that our devices are capable of more than we imagine. It is proof that the command line is not dead; it is more alive than ever, reborn on the devices we carry every day.

To the new user: Start slow, learn the basics, and build from there.
To the experienced user: Share your knowledge, contribute to the community, and push the boundaries of what is possible.

As the community says: "Termux is only as useful as your needs and how technical you're able to use it for."

Now go forth, explore, create, and automate. The power is in your pocket.

---

End of the Definitive Termux Encyclopedia.
Version 2.0 – Last Updated: 2025
Compiled with love from the Termux Community and Open Source Movement.


---


## Current practice: tuning, web stacks, CI and where the line is

*Added January 2027. Package names vary by mirror; the commands that assume a package are marked.*

### Performance: what actually helps

There is no `sysctl` tuning to do — you do not own the kernel, and `vm.swappiness` and `zram` settings are read-only without root. What is left is discipline about what runs:

- **Fewer processes.** Android's phantom-process limit is a hard ceiling, and every background language server, watcher and daemon counts. One `tmux` session with three panes costs less than three app launches.
- **`pkg clean` and no build caches.** `$PREFIX` is on the phone's internal storage, which is also the app's data partition; a few GB of `.cargo` and `node_modules` makes the whole device slower when storage passes ~90% full.
- **Keep `~/.cache` small.** Set `XDG_CACHE_HOME` to `$TMPDIR` for tools that respect it, and let Android reclaim it.
- **`termux-wake-lock` only while working.** A held wake lock prevents deep sleep and will drain a full battery in a night.
- **Prefer `--no-cache-dir` for `pip` and `--frozen` for lockfile installs**; compiling is the expensive part, reinstalling is not.
- **`renice` and `nice` work** (`nice -n 10 make`), which is enough to keep the shell responsive during a build.

### Storage: SD cards, adoptable storage and the permission maze

```bash
termux-setup-storage
ls ~/storage
# shared  downloads  dcim  pictures  music  movies  external-1
```

`external-1` appears when a physical SD card is mounted. Two hard rules:

1. **Never symlink `$PREFIX` or `~/.cache` to `/sdcard`.** The FUSE layer does not support the POSIX permissions and file modes those directories need, and packages will fail to install with confusing errors.
2. **Read/write large media on `/sdcard`, but do heavy I/O in `~`.** Copy in, process, copy out.

Adoptable storage (SD card formatted as internal) makes the whole app partition smaller — which is the opposite of what a Termux user wants. If the SD card is adopted, the phone's usable internal storage drops and `$PREFIX` starts hitting `ENOSPC` sooner.

Where Termux *cannot* write: `Android/data` and `Android/obb` on Android 11+ (scoped storage blocks it), other apps' private directories, and `/system` without root.

### Data science without a laptop

```bash
pkg install python python-numpy python-pandas python-matplotlib
pip install jupyterlab scikit-learn
export MPLBACKEND=Agg                 # no display in the shell
jupyter lab --no-browser --port 8888  # open the printed URL on the same device
```

- `python-numpy` and `python-pandas` are **prebuilt**; `pip install` of the same pulls source and compiles for a very long time. Always check `pkg search python-<package>` first.
- `matplotlib` needs `Agg` or it will try to open a window and fail.
- Notebooks are usable on a phone for reading and light editing; typing code in a browser on a 6-inch screen is the real bottleneck.
- Memory is the limit for large frames: `pd.read_csv(..., chunksize=...)` and `dtype=` specifications are not optional at 4 GB.

### Web stacks on the phone

A small site or an internal tool is genuinely feasible:

```bash
pkg install nginx                  # if packaged on your mirror; else: caddy
nginx -c ~/nginx.conf              # listen on 8080, never 80
pkg install php php-fpm            # if packaged; WordPress-class software is painful but works
sqlite3 ~/site.db
```

What is realistic: SQLite-backed apps, static sites, small Node/Python/PHP services, reverse-proxied behind a TLS terminator. What is not: PostgreSQL at scale (works, but memory), Redis under load, anything with a JVM, and any expectation of uptime beyond "while the phone is charged and awake".

To expose it beyond the LAN, put a tunnel in front rather than opening a port: a Cloudflare Tunnel binary from its GitHub releases, or `ssh -R 8080:localhost:8080` to a VPS. A phone on mobile data has no stable public address, and a home router port-forward to a device that joins café Wi-Fi is a bad idea.

### CI on a phone: honest scope

Two viable shapes:

1. **A test runner, not a build farm.** `pkg install git`, clone, `pytest`/`npm test`, report. This works and is genuinely useful for "does this branch pass" checks on a train.
2. **A self-hosted runner inside `proot-distro`**, if the runner requires glibc (the GitHub Actions runner does):

```bash
pkg install proot-distro
proot-distro install ubuntu
proot-distro login ubuntu
# inside: follow the runner's Linux x64/arm64 instructions
```

What does not work: Docker-based CI, anything needing nested virtualisation, anything needing more than ~2 GB of RAM per job, and jobs that run longer than the device stays awake. A free CI tier on a hosted service is a better use of the phone's battery, and the phone is better used as the *trigger* than the runner.

### Game development and graphics

Realistic constraints: no GPU compute exposed to Termux, OpenGL ES only through the X server, and audio latency that is fine for turn-based and hopeless for rhythm games. What works: 2D games in Python (`pygame` via pip, with prebuilt wheels on some mirrors), LÖVE if your mirror packages it, terminal games, and prototyping game logic before moving it to a laptop. What does not: 3D engines, shader-heavy work, and anything requiring a stable 60 fps.

### Community, support and where the answers are

- **The wiki** (`wiki.termux.com`) documents the package management, API, SSH and X11 setup; it is maintained and mostly accurate.
- **GitHub issues** (`termux/termux-app`, `termux/termux-packages`) are for bugs, with `termux-info` output attached.
- **r/termux** is where the community answers "how do I…" questions.
- **F-Droid's listing** is the authority on the current version and the minimum Android release — not a screenshot, not a blog post, and not a version number in a guide like this one.

Two etiquette notes that get questions answered: say which repository source you installed from (F-Droid, GitHub or the Play fork), and paste the exact command and the exact error. Most unanswered issues are missing one of those two.

### What comes next

The direction of travel is clear enough to plan around: Android keeps tightening background execution and storage access, and Termux keeps adapting by pushing work into `termux-job-scheduler`, foreground services and the API app's notification interface. Practically, that means **design automation to be resumable and idempotent**, assume a job may be killed at any point, and keep the state in files rather than in memory. Everything else in this encyclopedia will age; that advice will not.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
