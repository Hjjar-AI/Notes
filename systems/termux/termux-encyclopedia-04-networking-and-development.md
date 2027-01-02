---
title: Termux Encyclopedia - networking and development
---

# Termux encyclopedia — networking and development

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

sshd, remote access, wake locks, and the compilers and runtimes you can install on ARM64.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 6: Networking – Remote Control and Connectivity
- Part 7: Development Environment – From Code to Compilation

---

## Part 6: Networking – Remote Control and Connectivity

### 6.1 Secure Shell (SSH) – The Backbone of Remote Work

#### 6.1.1 SSH Client: Connecting to Other Machines

```bash
# Basic connection
ssh user@192.168.1.100

# Specify port
ssh -p 2222 user@example.com

# With private key
ssh -i ~/.ssh/id_ed25519 user@server

# Execute a single command remotely
ssh user@server "ls -la /var/log"
```

#### 6.1.2 SSH Server: Making Your Phone Accessible

1. Set a password: passwd (Required for first-time login.)
2. Start the server: sshd (Listens on port 8022 by default.)
3. Check IP address: ifconfig or ip a
4. Connect from a PC:
   ```bash
   ssh -p 8022 u0_aXXX@192.168.1.XXX
   ```
   (Find your username with whoami.)
5. Enable Key-Based Authentication:
   ```bash
   # On your phone (Termux)
   ssh-keygen -t ed25519 -C "termux"
   cat ~/.ssh/id_ed25519.pub >> ~/.ssh/authorized_keys
   chmod 600 ~/.ssh/authorized_keys
   ```
   Then copy the private key (id_ed25519) to your client and connect with -i.

#### 6.1.3 SSH Port Forwarding (Tunneling)

```bash
# Local port forwarding (forward local port to remote)
ssh -L 8080:localhost:80 user@server

# Remote port forwarding (expose local server to remote)
ssh -R 9000:localhost:8000 user@server

# Dynamic SOCKS proxy
ssh -D 1080 user@server
```

### 6.2 Rsync – The Ultimate Sync Tool

```bash
# Sync local folder to remote
rsync -avz --progress ~/storage/dcim/ user@server:/backup/photos/

# Sync remote to local
rsync -avz user@server:/backup/ ~/local_backup/

# Sync with deletion (mirror)
rsync -avz --delete source/ destination/

# Exclude certain files
rsync -av --exclude '*.tmp' source/ dest/
```

### 6.3 Rclone – Cloud Storage Integration

```bash
# Configure a cloud provider
rclone config

# List remote directories
rclone ls Gdrive:

# Sync local folder to cloud
rclone sync ~/Music Gdrive:MusicBackup

# Copy a single file
rclone copy photo.jpg Gdrive:Photos/

# Mount a cloud drive (experimental)
rclone mount Gdrive: ~/gdrive_mount
```

### 6.4 Network Tools and Diagnostics

Tool Install Description
ping Built-in Test connectivity and latency.
traceroute pkg install traceroute Trace the network path to a host.
nmap pkg install nmap Scan open ports and detect services.
tcpdump pkg install tcpdump Capture and analyze network packets.
iperf3 pkg install iperf3 Measure bandwidth between two points.
curl Built-in Transfer data with URLs (HTTP, FTP, etc.).
wget Built-in Download files from the web.
dig pkg install dnsutils DNS lookup.
whois pkg install whois Domain registration information.

Example: Network Bandwidth Test

```bash
# On the server
iperf3 -s

# On the client
iperf3 -c 192.168.1.100
```

### 6.5 Port Forwarding and Tunneling (Ngrok, Cloudflare)

Ngrok: Expose a local web server to the internet.

```bash
pkg install ngrok
ngrok config add-authtoken YOUR_TOKEN
ngrok http 8080
```

Cloudflare Tunnel:

```bash
# Inside proot-distro (Debian)
curl -L https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-arm64 -o cloudflared
chmod +x cloudflared
./cloudflared tunnel --url http://localhost:8080
```

### 6.6 VPN Integration (Tailscale, ZeroTier)

Tailscale:

```bash
# Install via proot-distro or use the Android app
# After connecting, you can SSH to your phone's Tailscale IP.
```

ZeroTier:

```bash
pkg install zerotier-one
zerotier-cli join NETWORK_ID
```

---


## Part 7: Development Environment – From Code to Compilation

### 7.1 Setting Up a Complete Development Stack

#### 7.1.1 Python Environment

```bash
pkg install python python-pip
pip install virtualenv
virtualenv myenv
source myenv/bin/activate
pip install django flask pandas numpy matplotlib jupyter
```

#### 7.1.2 Node.js Ecosystem

```bash
pkg install nodejs
npm install -g yarn create-react-app express-generator
```

#### 7.1.3 C and C++ Development

```bash
pkg install clang make cmake
# Write your .c file
clang -o program program.c
./program
```

#### 7.1.4 Go Programming

```bash
pkg install golang
mkdir ~/go
export GOPATH=~/go
go mod init example.com/mymodule
go build
```

#### 7.1.5 Rust Development

```bash
pkg install rust cargo
cargo new myproject
cd myproject
cargo build
cargo run
```

#### 7.1.6 Java Development

```bash
pkg install openjdk-17
javac Main.java
java Main
```

### 7.2 Editors: An In-Depth Comparison

Editor Install Strengths Weaknesses
Nano pkg install nano Simplicity, easy to learn. Limited features.
Vim pkg install vim Ubiquitous, powerful, modal editing. Steep learning curve.
Neovim pkg install neovim Modern Vim, Lua config, better API. Similar learning curve.
Emacs pkg install emacs Highly extensible, self-documenting. Heavy, steep learning curve.
Micro pkg install micro Mouse support, modern features out of the box. Less customizable.
Helix pkg install helix Modal, built-in LSP, less config. Newer, smaller community.

### 7.3 Neovim Configuration for Termux (Complete Starter)

Create ~/.config/nvim/init.lua:

```lua
-- Minimal Neovim config for Termux
vim.g.mapleader = ' '
-- Install lazy.nvim
local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.loop.fs_stat(lazypath) then
    vim.fn.system({
        "git", "clone", "--filter=blob:none",
        "https://github.com/folke/lazy.nvim.git", "--branch=stable", lazypath
    })
end
vim.opt.rtp:prepend(lazypath)
-- Plugins
require("lazy").setup({
    "nvim-treesitter/nvim-treesitter",
    "neovim/nvim-lspconfig",
    "hrsh7th/nvim-cmp",
    "williamboman/mason.nvim",
})
```

### 7.4 Running Code-Server (VS Code in Browser)

```bash
pkg install tur-repo
pkg install code-server
code-server --auth none --bind-addr 0.0.0.0:8080
```

Then open http://localhost:8080 in your browser.

### 7.5 Compiling Android APKs (Pure NDK)

You can compile native Android apps using the Android NDK within Termux:

```bash
pkg install android-sdk
# Set up environment variables
export ANDROID_HOME=$PREFIX/lib/android-sdk
export PATH=$PATH:$ANDROID_HOME/tools/bin
```

Then use gradle to build APKs.

---


## Current practice: sshd, tunnels and compilers on ARM64

*Added January 2027, from the Termux wiki's SSH page and the package list of the main repository.*

### The SSH server, set up so it survives

```bash
pkg install openssh
passwd                      # set a password if you will allow password auth at all
sshd                        # starts on port 8022 by default
whoami                      # the "username" you will log in as, e.g. u0_a123
ifconfig | grep 'inet '     # or: ip addr show  (needs root for some operations)
```

Port **8022**, not 22: binding below 1024 requires root, which Termux does not have. From another machine:

```bash
ssh -p 8022 u0_a123@192.168.1.42
```

Set up key authentication and turn passwords off, because the phone will be on networks you do not control:

```bash
# on the phone
mkdir -p ~/.ssh && chmod 700 ~/.ssh
cat >> ~/.ssh/authorized_keys <<'EOF'
ssh-ed25519 AAAA... your-laptop
EOF
chmod 600 ~/.ssh/authorized_keys

# /data/data/com.termux/files/usr/etc/ssh/sshd_config
PasswordAuthentication no
PubkeyAuthentication yes
PermitRootLogin no
```

Then `pkill sshd && sshd` to reload. The Android battery rules will kill the daemon when the screen is off unless all three of these are true: battery **Unrestricted** for Termux, the phantom-process killer not reaping it, and a wake lock held:

```bash
termux-wake-lock            # before starting sshd for a long session
sshd
# ... later
pkill sshd && termux-wake-unlock
```

The classic symptom of getting this wrong is an SSH session that works on the sofa and drops after five minutes of the phone being in a pocket.

### Reaching the phone from outside the LAN

Options, in order of how much I would trust them:

| Method | How | Caveats |
| --- | --- | --- |
| **Tailscale / WireGuard** | Android app joins the tailnet, `sshd` listens on 8022, connect to the tailnet IP | No port forwarding, no public exposure. The best default |
| Cloudflare Tunnel | `cloudflared` from the GitHub releases, `cloudflared tunnel --url ssh://localhost:8022` | Public hostname; put an access policy in front of it |
| `ngrok`/`ssh -R` to a VPS | Reverse tunnel from the phone to a server you own | Requires a public server and a keepalive |
| Router port forward to 8022 | Direct | Only with key-only auth and a non-default port; the phone's IP changes, so DDNS |

Tailscale is the one to reach for: it is a userspace VPN, it does not need root, and it makes the phone addressable from your laptop and your server with no inbound port open anywhere. WireGuard via the official Android app plus `wg-quick` inside Termux also works but needs the kernel module path; the app-only route is simpler.

### The toolchain, and the ARM64 caveat

```bash
pkg install build-essential          # clang, make, binutils, pkg-config
pkg install rust golang nodejs-lts python cmake ninja git
```

Everything compiles natively — there is no emulation layer — so a `cargo build` on a modern phone is real CPU work, not a simulation. The caveat is **prebuilt binaries**: much of the Python and Node ecosystem ships wheels/binaries for `x86_64` and `aarch64`, and the phone is `aarch64` (`uname -m`), so far more works than people expect. What does not work is anything linking glibc:

```bash
ldd $(which some-binary)     # "not a dynamic executable" or musl/glibc references
```

Termux uses **Bionic libc** and its own `$PREFIX`; a binary built for a normal Linux distribution expects `/lib64/ld-linux-x86-64.so.2` and glibc symbol versions, and will fail with `CANNOT LINK EXECUTABLE` or "no such file or directory" even though the file exists. Three answers:

1. **Use the Termux package** if one exists (`pkg install python-numpy` rather than `pip install numpy`, which compiles for ten minutes).
2. **`proot-distro`** for a Debian/Ubuntu userland with glibc:

```bash
pkg install proot-distro
proot-distro install debian
proot-distro login debian --shared-tmp
```

3. Build from source with `pkg install`-provided libraries, and accept the compile time.

For Python specifically: `pkg install python-numpy python-pandas` gives prebuilt scientific packages; `pip install` of the same compiles from source and is often the difference between a two-minute and a forty-minute setup. `pip install --no-cache-dir` keeps `$PREFIX` from filling with wheels, and `matplotlib` needs a non-interactive backend (`MPLBACKEND=Agg`) because there is no display.

### A development setup that fits in a pocket

```bash
pkg install git neovim tmux ripgrep fd fzf jq
git config --global user.name "..." ; git config --global user.email "..."
ssh-keygen -t ed25519 -C "phone"
cat ~/.ssh/id_ed25519.pub      # add to GitHub → Settings → SSH keys
tmux new -s dev                # survives screen-off and app switching
```

`tmux` plus `termux-wake-lock` is the whole trick to long-running work on Android: the session lives in a server process that the wake lock keeps alive, and reattaching after the app is reopened is `tmux attach -t dev`.

Node and Python dev servers bind to localhost by default; to reach them from a laptop on the same network, bind to `0.0.0.0` (e.g. `python -m http.server 8080 --bind 0.0.0.0`, `npm run dev -- --host`) and open `http://<phone-ip>:8080`. Ports above 1024 only.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
