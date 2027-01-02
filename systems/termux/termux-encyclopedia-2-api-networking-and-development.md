---
title: Termux Encyclopedia Volume 2 — API, networking and development
---

# Termux encyclopedia, Volume 2 — API, networking and development

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

Hardware access through Termux:API, SSH and remote control, compilers and toolchains, and media work. Part of the [Termux encyclopedia](termux-encyclopedia.md), which indexes all four volumes; the text below is the original reference, unchanged.

Other volumes:

- [Volume 1 — Foundations and the command line](termux-encyclopedia-1-foundations-and-cli.md)
- [Volume 3 — Desktops, automation, AI and security](termux-encyclopedia-3-desktops-automation-and-security.md)
- [Volume 4 — Use cases, troubleshooting and tuning](termux-encyclopedia-4-use-cases-troubleshooting-and-tuning.md)

---

## Part 5: Termux:API – The Definitive Hardware Integration Guide

### 5.1 Installation and Setup

1. Install the Termux:API app from F-Droid or GitHub.
2. Install the package: pkg install termux-api.
3. Grant permissions when prompted (e.g., for camera, location, microphone).

### 5.2 Complete Command Reference with Usage Examples

#### 5.2.1 Battery and Power

Command Description Example Output
termux-battery-status JSON with level, health, temperature. {"level": 85, "health": "GOOD", "temperature": 28.5}
termux-brightness <0-255> Set screen brightness. termux-brightness 200

Script Example: Low Battery Notification

```bash
#!/bin/bash
level=$(termux-battery-status | jq '.percentage')
if [ $level -lt 20 ]; then
    termux-notification --title "Battery Low" --content "Please charge now!" --priority high
fi
```

#### 5.2.2 Camera and Images

Command Description
termux-camera-photo -c 0 photo.jpg Take photo with rear camera (0) or front (1).
termux-camera-info Show camera capabilities (resolutions, flash support).

Script Example: Timelapse Photos

```bash
#!/bin/bash
for i in {1..100}; do
    termux-camera-photo -c 0 timelapse_$(date +%Y%m%d_%H%M%S).jpg
    sleep 5
done
```

#### 5.2.3 Clipboard Operations

Command Description
termux-clipboard-set "text" Copy text to clipboard.
termux-clipboard-get Get text from clipboard.

Alias Setup:

```bash
alias cpy='termux-clipboard-set'
alias pst='termux-clipboard-get'
```

#### 5.2.4 Location and GPS

Command Description
termux-location Get current location (JSON with latitude, longitude, altitude, accuracy).

Script Example: Save Location Every Hour

```bash
#!/bin/bash
while true; do
    termux-location > ~/location_$(date +%Y%m%d_%H%M%S).json
    sleep 3600
done
```

#### 5.2.5 SMS and Telephony

Command Description
termux-sms-list List SMS messages (JSON).
termux-sms-send -n 123456789 "Hello" Send an SMS.
termux-telephony-deviceinfo Get device info (IMEI, SIM status).
termux-call-log List call history.

Script Example: SMS Backup

```bash
#!/bin/bash
termux-sms-list > ~/sms_backup_$(date +%Y%m%d).json
```

(Note: Requires permission to read SMS.)

#### 5.2.6 Audio and Microphone

Command Description
termux-microphone-record -f output.aac -d 10000 Record for 10 seconds.
termux-tts-speak "Hello World" Text-to-speech.
termux-speech-to-text Convert speech to text (returns JSON).

Script Example: Voice Note Saver

```bash
#!/bin/bash
termux-tts-speak "Speak now"
termux-microphone-record -f note.aac -d 5000
termux-tts-speak "Recording saved"
```

#### 5.2.7 Notifications and Toasts

Command Description
termux-notification --title "Title" --content "Message" Show notification.
termux-toast "Message" Show a short toast message.
termux-notification-remove Remove a specific notification.

Example with Button:

```bash
termux-notification --title "Backup" --content "Run backup?" --button1 "Yes" --button1-action "bash ~/backup.sh"
```

#### 5.2.8 WiFi and Network

Command Description
termux-wifi-connectioninfo Current WiFi connection details.
termux-wifi-scaninfo Scan for available WiFi networks.

Script Example: WiFi Status Check

```bash
#!/bin/bash
ssid=$(termux-wifi-connectioninfo | jq '.ssid')
if [ "$ssid" == '"Home"' ]; then
    termux-notification --title "WiFi" --content "Connected to Home network."
fi
```

#### 5.2.9 Sensors and Vibration

Command Description
termux-vibrate -d 500 Vibrate for 500 ms.
termux- infrared (If supported) IR blaster control.
termux-fingerprint Authenticate with fingerprint.

#### 5.2.10 Storage and File Management

Command Description
termux-storage-get Open a file picker and return the selected file path.
termux-media-scan Trigger the Android media scanner (makes downloaded files appear in gallery).

Script Example: Download and Scan

```bash
#!/bin/bash
yt-dlp -f best "URL" -o ~/storage/downloads/video.mp4
termux-media-scan ~/storage/downloads/video.mp4
```

#### 5.2.11 Dialogs and User Input

Command Description
termux-dialog -t "Title" -i "Input" Show an input dialog.
termux-dialog -t "Pick Date" -d Show a date picker.
termux-dialog -t "Options" -c "Option1,Option2" Show a spinner/checkbox.

Script Example: Get User Input

```bash
#!/bin/bash
name=$(termux-dialog -t "Enter your name" -i "" | jq '.text' -r)
termux-tts-speak "Hello, $name"
```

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

## Part 8: Multimedia – Downloading, Converting, and Editing

### 8.1 yt-dlp: The Universal Downloader

```bash
pkg install yt-dlp

# Download best quality video+audio
yt-dlp -f best "https://www.youtube.com/watch?v=VIDEO_ID"

# Download audio-only (MP3)
yt-dlp -x --audio-format mp3 "URL"

# Download a specific format
yt-dlp -f "bestvideo[height<=1080]+bestaudio" "URL"

# Download an entire playlist
yt-dlp -f best --playlist-start 1 --playlist-end 10 "PLAYLIST_URL"

# Download subtitles
yt-dlp --write-subs --write-auto-subs --sub-lang en "URL"

# Extract to a specific folder
yt-dlp -o "~/storage/downloads/%(title)s.%(ext)s" "URL"
```

### 8.2 FFmpeg: The Multimedia Swiss Army Knife

```bash
pkg install ffmpeg

# Extract audio from video
ffmpeg -i input.mp4 -vn -acodec copy audio.aac

# Convert video to GIF
ffmpeg -i input.mp4 -vf "fps=10,scale=320:-1" output.gif

# Resize video
ffmpeg -i input.mp4 -vf scale=640:480 output.mp4

# Change frame rate
ffmpeg -i input.mp4 -r 30 output.mp4

# Record screen (Android)
ffmpeg -f android_camera -i 0 -t 10 output.mp4

# Record radio stream
ffmpeg -i http://stream.url -t 3600 -c copy recording.mp3

# Concatenate multiple videos
ffmpeg -f concat -i filelist.txt -c copy output.mp4

# Add a watermark
ffmpeg -i input.mp4 -i watermark.png -filter_complex "overlay=10:10" output.mp4

# Extract a specific frame
ffmpeg -i input.mp4 -ss 00:01:00 -vframes 1 frame.jpg
```

### 8.3 ImageMagick: Image Editing and Manipulation

```bash
pkg install imagemagick

# Convert between formats
convert input.png output.jpg

# Resize an image (50%)
convert large.jpg -resize 50% small.jpg

# Resize to exact dimensions
convert input.jpg -resize 800x600! output.jpg

# Batch resize all PNG files
mogrify -resize 800x800 *.png

# Convert PDF to image
convert input.pdf output.jpg

# Create a collage
convert image1.jpg image2.jpg +append horizontal.jpg

# Create a GIF from images
convert -delay 100 -loop 0 frame*.jpg animation.gif

# Invert colors
convert input.jpg -negate output.jpg

# Apply a filter (blur)
convert input.jpg -blur 0x8 blurred.jpg
```

### 8.4 Exiftool: Metadata Management

```bash
pkg install exiftool

# View all metadata
exiftool photo.jpg

# Remove all EXIF data (privacy)
exiftool -all= photo.jpg

# Add copyright information
exiftool -Copyright="Your Name" photo.jpg

# Set GPS coordinates
exiftool -GPSLatitude=37.7749 -GPSLongitude=-122.4194 photo.jpg

# Batch remove metadata
exiftool -all= *.jpg
```

### 8.5 Audio Players and Converters

Tool Install Purpose
cmus pkg install cmus Terminal music player.
mpv pkg install mpv Video player that supports audio.
moc pkg install moc Music on Console.
ncspot pkg install ncspot Spotify client (requires premium).
sox pkg install sox Sound exchange – audio processing.

---


---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux hub](README.md)
