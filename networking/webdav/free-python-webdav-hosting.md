---
title: Free Python WebDAV Hosting
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Free Python WebDAV Hosting

## Contents

- [Part 1: Understanding Your Options](#note-section-1)
- [Part 2: Free Hosting Platforms](#note-section-2)
- [Part 3: Complete Setup Guide — Serv00 + WsgiDAV](#note-section-3)
- [Part 4: Alternative Setup — Serv00 + WebDAV-go](#note-section-4)
- [Part 5: Alternative Setup — Copyparty (Simplest Python Option)](#note-section-5)
- [Part 6: Connecting Clients to Your WebDAV Server](#note-section-6)
- [Part 7: PM2 Process Management (Critical for Uptime)](#note-section-7)
- [Part 8: Advanced Configuration](#note-section-8)
- [Part 9: Security Best Practices](#note-section-9)
- [Part 10: Troubleshooting Common Issues](#note-section-10)
- [Part 11: Maintenance Checklist](#note-section-11)
- [Part 12: Summary — Which Path Should You Choose?](#note-section-12)


This guide covers everything you need to know to set up a fully functional, free WebDAV server using Python—from choosing the right hosting provider to connecting clients and maintaining your server long-term.


<a id="note-section-1"></a>

## Part 1: Understanding Your Options

### Why WebDAV?
WebDAV (Web-based Distributed Authoring and Versioning) lets you mount a remote server as a network drive on Windows, macOS, and Linux. You can drag and drop files, edit documents directly, and access your files from anywhere—just like a personal cloud storage service.

### The Two Python WebDAV Servers

| Feature | **WsgiDAV** | **Copyparty** |
|---------|-------------|---------------|
| **Best for** | Enterprise/standards compliance | Simplicity & feature richness |
| **Installation** | `pip install wsgidav cheroot` | Single Python file, no deps |
| **Protocols** | WebDAV only | HTTP, WebDAV, FTP, SFTP, TFTP, SMB |
| **SSL Support** | Yes | Yes (via reverse proxy or built-in) |
| **Complexity** | Moderate | Very simple |
| **Configuration** | YAML file | Command-line flags |

**Recommendation**: Choose **Copyparty** if you want the easiest setup and maximum features. Choose **WsgiDAV** if you need strict WebDAV compliance or plan to integrate with enterprise tools.


<a id="note-section-2"></a>

## Part 2: Free Hosting Platforms

### Option A: Serv00 — The Best Free VPS Alternative

Serv00 provides free virtual private server accounts with impressive specs:

- **3GB storage**
- **512MB RAM**
- **SSH access** (FreeBSD-based)
- **Free subdomain** (`your-username.serv00.net`)
- **SSL certificates** via Let's Encrypt
- **No credit card required**
- **3-month inactivity policy**: Login via SSH or panel at least once every 3 months

### Option B: Local Machine + Cloudflare Tunnel (100% Free, No Cloud Limits)

Run the server on any Linux machine you own (old PC, Raspberry Pi) and expose it publicly using Cloudflare Tunnel:

```
cloudflared tunnel --url localhost:8080
```

This creates a secure public URL without port forwarding.

### Option C: Other Free VPS Options

- **三丰云 (Sanfengyun)**: 1-core CPU, 1GB RAM, 10GB storage, 5M bandwidth
- **ST-Hosting**: 2 vCPU, 4GB RAM, 64GB storage (NAT + IPv6)


<a id="note-section-3"></a>

## Part 3: Complete Setup Guide — Serv00 + WsgiDAV

This is the most documented and reliable free hosting approach.

### Step 1: Register for Serv00

1. Go to [Serv00.com](https://www.serv00.com/)
2. Complete the free registration (no payment info required)
3. Check your email for the confirmation
4. Note your:
   - Username
   - Server address (e.g., `s1.serv00.com`, `s2.serv00.com`, etc.)
   - Password

### Step 2: SSH into Your Server

```bash
ssh username@sX.serv00.com
```
Replace `username` with your Serv00 username and `sX` with your server number (found in the Serv00 panel).

**Example**: `ssh johndoe@s1.serv00.com`

### Step 3: Clone and Run the Installation Script

```bash
git clone https://github.com/aigem/serv00-webdav.git
cd serv00-webdav
chmod +x install_wsgidav.sh
./install_wsgidav.sh
```


### Step 4: Follow the Interactive Prompts

The script will ask you for:

1. **WebDAV service port number**: 
   - You need an open port. Either use one you've already opened in the Serv00 panel, or the script can guide you.
   - **Important**: In the Serv00 panel, go to "Ports" and open a port (e.g., 8080, 8443) before running the script.

2. **Username and password**: 
   - Set credentials for accessing your WebDAV share. Choose something secure!

### Step 5: What the Script Installs Automatically

- **PM2**: Process manager that keeps WebDAV running in the background
- **WsgiDAV and Cheroot**: The WebDAV server and web server
- **Crontab entry**: `@reboot pm2 resurrect` ensures auto-start after system reboot

**Directory structure**:
- Root directory: `/usr/home/用户名/webdav/dav` — this is where your files will be stored

### Step 6: Verify the Installation

```bash
pm2 list
```
You should see `wsgidav` in the list of running processes.

### Step 7: Access Your WebDAV Server

Your WebDAV server is now available at:
```
https://你的用户名.serv00.net
```


Use the username and password you set during installation.

### Step 8: Set Up SSL Certificate (If Not Already Configured)

1. Go to the Serv00 panel
2. Click "Manage SSL certificates"
3. Click "Add certificate"
4. Select "Let's Encrypted certificate" and use your domain


<a id="note-section-4"></a>

## Part 4: Alternative Setup — Serv00 + WebDAV-go

If you prefer a Go-based server (faster, lighter), use this alternative script:

```bash
git clone https://github.com/aigem/serv00-webdav-go.git
cd serv00-webdav-go
chmod +x go-webdav.sh
./go-webdav.sh
```


The script will:
- Prompt for a port number (or auto-open one)
- Ask for username/password
- Optionally reset your website to point to the WebDAV port
- Auto-generate an `info.html` page at `https://<username>.serv00.net/info.html` with connection details


<a id="note-section-5"></a>

## Part 5: Alternative Setup — Copyparty (Simplest Python Option)

### On Serv00

```bash
# Download the single-file server
wget https://raw.githubusercontent.com/9001/copyparty/master/copyparty-sfx.py

# Make it executable
chmod +x copyparty-sfx.py

# Run it (replace 8080 with your open port)
python3 copyparty-sfx.py -p 8080 --dav-auth
```


The `--dav-auth` flag forces authentication for WebDAV, fixing Windows client bugs.

### On Any Linux Machine

```bash
# Download
curl -O https://raw.githubusercontent.com/9001/copyparty/master/copyparty-sfx.py

# Run
python3 copyparty-sfx.py -p 8080
```


**Copyparty features**:
- No dependencies—just Python
- WebDAV with read/write support
- Optional FTP, SFTP, TFTP, SMB protocols
- Resumable uploads
- Built-in web interface

### Copyparty with PM2 (For Persistence)

```bash
pm2 start python3 --name copyparty -- copyparty-sfx.py -p 8080 --dav-auth
pm2 save
```


<a id="note-section-6"></a>

## Part 6: Connecting Clients to Your WebDAV Server

### Windows

**GUI Method**:
1. Right-click "This PC" → "Map network drive"
2. Folder: `http://your-server:port/` or `https://your-username.serv00.net`
3. Username: Your WebDAV username (or put your password here to work around Windows bugs)
4. Password: Your WebDAV password (can be empty if username field contains the password)

**Command Line**:
```cmd
net use Z: http://your-server:port/ /user:username password
```


**Windows WebDAV Bugs to Know**:
- Windows 7+ doesn't send the password on reauthentication after reboot
- **Workaround**: Type your password in the username field
- Windows can't access folders with forbidden characters (`<>:"/\|?*`)
- May open too many TCP connections—reboot if issues occur

### macOS

1. Open Finder
2. Press `Cmd+K` (Connect to Server)
3. Enter: `http://your-server:port/` or `https://your-username.serv00.net`
4. Click Connect and enter credentials

### Linux (GNOME/Nautilus)

1. Open Nautilus
2. Click "Other Locations"
3. In "Connect to Server", enter: `dav://your-server:port/` or `davs://your-username.serv00.net`
4. Enter credentials

### Using rclone (Best Cross-Platform Tool)

```bash
# Configure
rclone config
# Choose "webdav" as the type
# Enter your URL, username, password

# Mount as a local filesystem
rclone mount webdav: /mnt/webdav
```


### Mobile Clients
- **iOS**: Documents by Readdle, FileBrowser
- **Android**: Solid Explorer, CX File Explorer (supports WebDAV)
- **Obsidian**: Remotely Save plugin with WebDAV


<a id="note-section-7"></a>

## Part 7: PM2 Process Management (Critical for Uptime)

PM2 keeps your WebDAV server running and auto-restarts it after crashes or system reboots.

### Essential PM2 Commands

| Command | Purpose |
|---------|---------|
| `pm2 list` | Show all running processes |
| `pm2 logs` | View server logs |
| `pm2 restart all` | Restart all processes |
| `pm2 stop webdav` | Stop the WebDAV service |
| `pm2 start wsgidav --interpreter /usr/home/用户名/venv_webdav/bin/python -- --config=/usr/home/用户名/wsgidav.yaml` | Manually start WsgiDAV |
| `pm2 save` | Save current process list |
| `pm2 resurrect` | Restore saved processes after reboot |

### Auto-Start on Boot (Serv00)

The installation script automatically adds this to crontab:
```bash
@reboot pm2 resurrect
```

Verify it:
```bash
crontab -l
```



<a id="note-section-8"></a>

## Part 8: Advanced Configuration

### Changing the WebDAV Port (WsgiDAV)

1. Edit the config file:
   ```bash
   nano /usr/home/用户名/wsgidav.yaml
   ```
2. Modify the `port` field
3. Restart:
   ```bash
   pm2 restart all
   ```


### Changing the Root Directory (WsgiDAV)

Edit `/usr/home/用户名/wsgidav.yaml` and change the `root` path.

### Copyparty Advanced Options

| Flag | Purpose |
|------|---------|
| `--dav-auth` | Force auth for all WebDAV requests (fixes Windows bugs) |
| `--dav-port 3924` | Run WebDAV on a separate port |
| `--daw` | Allow editing existing files (overwrites on PUT) |
| `--ftp 3921` | Enable FTP server |
| `--usernames` | Enable per-user authentication |

### Multiple Users (Copyparty)

```bash
python3 copyparty-sfx.py --users alice:pass1,bob:pass2
```


### HTTPS with Copyparty

```bash
python3 copyparty-sfx.py -p 443 --https-cert cert.pem --https-key key.pem
```



<a id="note-section-9"></a>

## Part 9: Security Best Practices

### 1. Use Strong Credentials
Never use default or weak passwords. Your WebDAV server is exposed to the internet.

### 2. Enable SSL/HTTPS
Always use HTTPS to encrypt your traffic. Serv00 provides free Let's Encrypt certificates.

### 3. Restrict Access
Consider using IP whitelisting if only you will access the server.

### 4. Keep Software Updated
- For WsgiDAV: `pip install --upgrade wsgidav cheroot`
- For Copyparty: Re-download the latest single file

### 5. Monitor Logs
Regularly check:
```bash
pm2 logs
```
Look for suspicious activity.

### 6. Serv00 Account Maintenance
**Critical**: Login via SSH or the panel at least once every 3 months, or your account will be deleted.


<a id="note-section-10"></a>

## Part 10: Troubleshooting Common Issues

### Issue: "Port already in use"
**Solution**: Choose a different port. In Serv00 panel, open a new port and update your config.

### Issue: Can't connect from Windows
**Solution**: 
- Try putting your password in the username field
- Use `--dav-auth` flag with Copyparty
- Try connecting twice: first to an auth-required folder, then to your target

### Issue: Server stops after SSH logout
**Solution**: PM2 should keep it running. Verify with `pm2 list`. If not, run:
```bash
pm2 save
pm2 startup
```

### Issue: Can't edit existing files (creates new copies)
**Solution**: Enable the `daw` flag in Copyparty:
```bash
python3 copyparty-sfx.py --daw
```

### Issue: WebDAV not accessible from outside
**Solution**: 
1. Check that your port is open in the Serv00 panel
2. Verify your server is running: `pm2 list`
3. Check firewall settings

### Issue: Slow performance
**Solution**: 
- Use rclone instead of Windows built-in WebDAV
- Ensure you're using a good network connection
- For Copyparty, consider using FTP instead for large transfers


<a id="note-section-11"></a>

## Part 11: Maintenance Checklist

### Daily/Weekly
- [ ] Check server status: `pm2 list`
- [ ] Review logs for errors: `pm2 logs --lines 50`

### Monthly
- [ ] Update software
- [ ] Check disk space: `df -h`
- [ ] Backup important files from `/usr/home/用户名/webdav/dav/`

### Every 3 Months (Critical for Serv00)
- [ ] Login via SSH or Serv00 panel to keep account active

### As Needed
- [ ] Change passwords periodically
- [ ] Add/remove users
- [ ] Adjust storage quotas if needed


<a id="note-section-12"></a>

## Part 12: Summary — Which Path Should You Choose?

| Your Situation | Recommended Path |
|----------------|------------------|
| **Newbie, want simplest setup** | Serv00 + Copyparty (single file, no dependencies) |
| **Want most features** | Serv00 + Copyparty (HTTP, WebDAV, FTP, SFTP, SMB) |
| **Need strict WebDAV compliance** | Serv00 + WsgiDAV |
| **Have an old PC/Raspberry Pi** | Local machine + Cloudflare Tunnel + Copyparty |
| **Want maximum storage** | Local machine + Cloudflare Tunnel (unlimited storage) |
| **Need enterprise features** | WsgiDAV with custom configuration |

### Quick Start Commands Summary

**WsgiDAV on Serv00**:
```bash
git clone https://github.com/aigem/serv00-webdav.git
cd serv00-webdav && ./install_wsgidav.sh
```


**Copyparty on Serv00**:
```bash
wget https://raw.githubusercontent.com/9001/copyparty/master/copyparty-sfx.py
python3 copyparty-sfx.py -p YOUR_PORT --dav-auth
```

**Local Machine + Cloudflare Tunnel**:
```bash
# Terminal 1: Start WebDAV
python3 copyparty-sfx.py -p 8080

# Terminal 2: Start tunnel
cloudflared tunnel --url localhost:8080
```


---

You now have everything you need to host a free, fully functional Python WebDAV server. The entire setup—from registration to first file upload—can be completed in under 15 minutes. Choose your preferred approach, follow the steps, and enjoy your personal free cloud storage!
