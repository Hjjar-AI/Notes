---
title: Termux Encyclopedia Volume 4 — Use cases, troubleshooting and tuning
---

# Termux encyclopedia, Volume 4 — Use cases, troubleshooting and tuning

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Novelty and real use cases, the troubleshooting chapter, customisation, performance, storage, data science, web stacks, CI, game dev, the FAQ and what comes next. Part of the [Termux encyclopedia](termux-encyclopedia.md), which indexes all four volumes; the text below is the original reference, unchanged.

Other volumes:

- [Volume 1 — Foundations and the command line](termux-encyclopedia-1-foundations-and-cli.md)
- [Volume 2 — API, networking and development](termux-encyclopedia-2-api-networking-and-development.md)
- [Volume 3 — Desktops, automation, AI and security](termux-encyclopedia-3-desktops-automation-and-security.md)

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

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux hub](README.md)
