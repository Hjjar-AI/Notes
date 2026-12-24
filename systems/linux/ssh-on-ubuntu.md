---
title: SSH on Ubuntu
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# SSH on Ubuntu

## Contents

- [Part 1: Understanding the SSH Protocol](#note-section-1)
- [Part 2: Installing and Enabling SSH on Ubuntu](#note-section-2)
- [Part 3: SSH Security Hardening (Critical)](#note-section-3)
- [Part 4: SSH Client Configuration (Advanced)](#note-section-4)
- [Part 5: SSH Port Forwarding (Tunneling)](#note-section-5)
- [Part 6: Troubleshooting Common SSH Issues](#note-section-6)
- [Part 7: Service Management Commands](#note-section-7)
- [Part 8: Key Files and Directories](#note-section-8)
- [Summary](#note-section-9)


Here is a comprehensive guide to configuring SSH on Ubuntu, covering everything from the basics to enterprise-grade security hardening and advanced features.

---


SSH (Secure Shell) is the standard for remotely managing Linux servers. It provides encrypted communication between a client and a server, replacing insecure protocols like Telnet and rlogin. Developed in 1995 by Tatu Ylönen, SSH has become an indispensable tool for system administrators, developers, and DevOps engineers worldwide. With over 80 million SSH connections made daily, understanding how to properly configure and secure SSH is a critical skill.

This guide will walk you through the complete process, including installation, basic setup, security hardening, advanced client configurations, port forwarding, and troubleshooting.

---

<a id="note-section-1"></a>

## Part 1: Understanding the SSH Protocol

SSH follows a client-server architecture and operates in three layers:

1.  **Transport Layer**: Handles the initial key exchange, server authentication, and sets up encryption. Modern algorithms like `curve25519-sha256` are commonly used for key exchange.
2.  **User Authentication Layer**: Verifies the client's identity. Supports password, public key, keyboard-interactive, and other methods.
3.  **Connection Layer**: Manages the encrypted tunnel and multiplexes it into multiple logical channels for remote shells, command execution, file transfers, and port forwarding.

**The SSH connection process has four phases**:
- **TCP Connection**: The client connects to the server on port 22 (by default).
- **Protocol Version Exchange**: Both sides agree on the SSH protocol version (SSH-2 is the standard).
- **Key Exchange**: A shared secret is generated using algorithms like Diffie-Hellman or ECDH.
- **User Authentication**: The client proves its identity to the server.

**OpenSSH** is the most popular open-source implementation, maintained by the OpenBSD project. Its core components include:
- `ssh` – the client
- `sshd` – the server daemon
- `ssh-keygen` – key pair generator
- `ssh-copy-id` – installs public keys on a server
- `scp` & `sftp` – secure file transfer tools
- `ssh-agent` & `ssh-add` – manage private keys

---

<a id="note-section-2"></a>

## Part 2: Installing and Enabling SSH on Ubuntu

### Step 1: Install OpenSSH Server

On the machine you want to act as the server, update your package index and install the `openssh-server` package:

```bash
sudo apt update
sudo apt install openssh-server
```

> **Note**: Ubuntu desktop installations do not include the SSH server by default. The client (`openssh-client`) is usually pre-installed.

### Step 2: Start and Enable the Service

After installation, the SSH service (`sshd`) typically starts automatically. Verify its status and enable it to start on boot:

```bash
sudo systemctl status ssh
sudo systemctl enable --now ssh
```

Look for `active (running)` in the output.

### Step 3: Configure the Firewall

If UFW (Uncomplicated Firewall) is active, allow SSH traffic:

```bash
sudo ufw allow ssh
```

For a custom port (e.g., 2222), use:
```bash
sudo ufw allow 2222/tcp
```

### Step 4: Verify SSH is Listening

Confirm that the SSH daemon is listening on the expected port:

```bash
sudo ss -tlnp | grep sshd
```

---

<a id="note-section-3"></a>

## Part 3: SSH Security Hardening (Critical)

> **⚠️ WARNING**: Before making changes to the SSH configuration, keep an **existing SSH session open** in case you make a mistake and lock yourself out. Always test your new configuration in a separate terminal before closing the original session.

SSH hardening is essential for any server exposed to the internet. These configurations significantly reduce the risk of brute-force attacks and unauthorized access.

### 3.1 Set Up Key-Based Authentication (Before Disabling Passwords)

Key-based authentication is more secure than passwords because it is immune to brute-force attacks. You must set this up before disabling password login.

**On your client machine**, generate an Ed25519 key pair (recommended for its strong security and performance):

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

You will be prompted to set a passphrase for additional security. Press Enter to accept the default file location (`~/.ssh/id_ed25519`).

**Copy your public key to the server**:

```bash
ssh-copy-id username@your_server_ip
```

You will be asked for your server password once. After this, test that you can log in without a password:

```bash
ssh username@your_server_ip
```

### 3.2 Create a Hardening Configuration File

Instead of editing the main `/etc/ssh/sshd_config` file directly, create a dedicated hardening file in the `sshd_config.d` directory. This keeps your customizations organized and easier to manage:

```bash
sudo nano /etc/ssh/sshd_config.d/00-hardening.conf
```

Add the following lines to this file:

```
# Disable root login
PermitRootLogin no

# Disable password authentication (force key-based auth)
PasswordAuthentication no
PubkeyAuthentication yes

# Limit authentication attempts per connection
MaxAuthTries 3

# Allow only specific users (replace 'your_username')
AllowUsers your_username

# (Optional) Change the default port to reduce automated scans
# Port 2222
```

**Explanation of directives**:
- **`PermitRootLogin no`**: Prevents direct root access. Always use a regular user with `sudo` privileges.
- **`PasswordAuthentication no`**: **This is the most important security setting**. It forces all users to authenticate with SSH keys, making password brute-force attacks impossible.
- **`MaxAuthTries 3`**: Limits failed authentication attempts to 3 per connection.
- **`AllowUsers`**: Whitelists specific users who are allowed to log in via SSH. All others are denied.

### 3.3 Apply the Configuration

Always validate your configuration before restarting the service:

```bash
sudo sshd -t
```

If there are no errors, restart SSH:

```bash
sudo systemctl restart ssh
```

### 3.4 Additional Hardening Measures

- **Change the default SSH port** (from 22 to something like 2222) in your hardening file. This reduces automated scanning attempts. **Note**: On newer Ubuntu versions using socket activation, you may also need to override the socket configuration.
- **Use `fail2ban`** to automatically block IPs with repeated failed login attempts.
- **Enable UFW rate limiting** to limit connection attempts from a single IP:
  ```bash
  sudo ufw limit ssh
  ```

---

<a id="note-section-4"></a>

## Part 4: SSH Client Configuration (Advanced)

The `~/.ssh/config` file allows you to define connection profiles, simplifying complex or frequently used connections.

### 4.1 Basic Host Aliases

Add a block for each server to create a shortcut:

```
Host myserver
    HostName 192.168.1.100
    User myusername
    Port 2222
    IdentityFile ~/.ssh/id_ed25519
```

Now you can connect with simply `ssh myserver`.

### 4.2 Useful Client Options

```
Host *
    ServerAliveInterval 60      # Send keep-alive every 60 seconds
    Compression yes              # Enable compression for faster transfers
    TCPKeepAlive yes             # Keep the TCP connection alive
```

### 4.3 Jump Host (ProxyJump)

If you need to connect to a server through a bastion host:

```
Host internal-server
    HostName 10.0.0.5
    User admin
    ProxyJump jump-host
```

---

<a id="note-section-5"></a>

## Part 5: SSH Port Forwarding (Tunneling)

SSH port forwarding creates encrypted tunnels for other traffic, securing otherwise insecure protocols. There are three main types:

### 5.1 Local Port Forwarding (`-L`)

Forwards a local port to a remote destination through the SSH server.

**Example**: Access a remote MySQL database (port 3306) as if it were running locally on port 3307:

```bash
ssh -L 3307:127.0.0.1:3306 user@remote_server -N -f
```

- `-N`: Do not execute a remote command (useful for just forwarding)
- `-f`: Run in the background

Now connect your local application to `127.0.0.1:3307`.

### 5.2 Remote Port Forwarding (`-R`)

Forwards a port on the remote server to a local destination. Useful for exposing a local service to the internet.

**Example**: Allow external users to access your local web server (port 80) via the remote server's port 8080:

```bash
ssh -R 8080:127.0.0.1:80 user@remote_server -N -f
```

### 5.3 Dynamic Port Forwarding (`-D`)

Creates a SOCKS5 proxy that can tunnel any traffic.

**Example**:

```bash
ssh -D 1080 user@remote_server -N -f
```

Configure your browser or application to use a SOCKS proxy at `localhost:1080`. All traffic will be routed through the SSH tunnel.

---

<a id="note-section-6"></a>

## Part 6: Troubleshooting Common SSH Issues

### 6.1 "Connection Refused"

This error means the server is reachable but nothing is listening on the port. Common causes include:
- The `openssh-server` package is not installed
- The SSH service is not running
- A firewall is blocking the port
- SSH is listening on a non-default port
- The `sshd_config` file contains an error

**Diagnostic steps**:
```bash
# Check if the package is installed
dpkg -l openssh-server

# Check service status
sudo systemctl status ssh

# Verify the listening port
sudo ss -tlnp | grep sshd

# Check firewall rules
sudo ufw status

# Review SSH logs
sudo journalctl -u ssh -n 50
```

### 6.2 "Permission Denied" (Authentication Failed)

This usually means:
- Password authentication is disabled but you don't have a key set up
- The `authorized_keys` file or `~/.ssh` directory has incorrect permissions
- The wrong username or password was used

**Fix permissions**:
```bash
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
```

### 6.3 "Connection Timeout"

The server is not reachable at all. Check:
- Network connectivity (can you ping the server?)
- DNS resolution
- Firewall rules on the server or in the network path

### 6.4 Key-Related Issues

- **Wrong key format**: Modern OpenSSH may reject older RSA keys. Use Ed25519.
- **Wrong key in agent**: If using `ssh-agent`, verify with `ssh-add -l`.
- **GNOME Keyring interference**: Sometimes the keyring stores the wrong passphrase.

---

<a id="note-section-7"></a>

## Part 7: Service Management Commands

| Action | Command |
|--------|---------|
| Start SSH | `sudo systemctl start ssh` |
| Stop SSH | `sudo systemctl stop ssh` |
| Restart SSH | `sudo systemctl restart ssh` |
| Enable at boot | `sudo systemctl enable ssh` |
| Disable at boot | `sudo systemctl disable ssh` |
| Check status | `sudo systemctl status ssh` |
| Validate config | `sudo sshd -t` |

---

<a id="note-section-8"></a>

## Part 8: Key Files and Directories

| File/Directory | Purpose |
|----------------|---------|
| `/etc/ssh/sshd_config` | Server configuration file |
| `/etc/ssh/sshd_config.d/` | Drop-in directory for custom configurations |
| `/etc/ssh/ssh_host_*` | Server host keys |
| `/var/log/auth.log` | SSH authentication logs |
| `~/.ssh/` | User's SSH directory |
| `~/.ssh/id_ed25519` | Private key (keep secret!) |
| `~/.ssh/id_ed25519.pub` | Public key (share with servers) |
| `~/.ssh/authorized_keys` | List of public keys allowed to log in |
| `~/.ssh/known_hosts` | Verified remote host keys |
| `~/.ssh/config` | User-specific client configuration |

---

<a id="note-section-9"></a>

## Summary

A secure and well-configured SSH setup is the foundation of remote server management. The key takeaways are:

1.  **Always use key-based authentication** and disable password login.
2.  **Create a separate hardening file** in `/etc/ssh/sshd_config.d/` for your customizations.
3.  **Whitelist users** with `AllowUsers` and disable root login.
4.  **Test your configuration** with `sudo sshd -t` before restarting.
5.  **Keep an existing session open** when making changes to avoid locking yourself out.
6.  **Use the client config file (`~/.ssh/config`)** to simplify connections.
7.  **Leverage port forwarding** to securely tunnel other services.
8.  **Monitor logs** (`/var/log/auth.log` or `journalctl -u ssh`) to detect issues and potential attacks.

With these practices, your SSH server will be both secure and efficient, ready for production deployment.
