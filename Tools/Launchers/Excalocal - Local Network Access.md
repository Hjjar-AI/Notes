---
title: Excalocal - Local Network Access
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Excalocal - Local Network Access

This guide covers everything you need to know to make `excalocal` accessible from other devices (phones, tablets, other computers) on your local network. It combines all the solutions discussed, with every tiny detail included.

---

## Table of Contents

1. [Understanding the Problem](#understanding-the-problem)
2. [Prerequisites](#prerequisites)
3. [Solution 1: Modify the Source Code (Recommended)](#solution-1-modify-the-source-code-recommended)
4. [Solution 2: Use a Proxy Server](#solution-2-use-a-proxy-server)
5. [Solution 3: Use Windows Port Forwarding](#solution-3-use-windows-port-forwarding)
6. [Firewall Configuration (Critical)](#firewall-configuration-critical)
7. [Finding Your Computer's IP Address](#finding-your-computers-ip-address)
8. [Automating with a Batch File](#automating-with-a-batch-file)
9. [Running Multiple Instances](#running-multiple-instances)
10. [Troubleshooting Checklist](#troubleshooting-checklist)
11. [Important Security Note](#important-security-note)

---

## Understanding the Problem

**The core issue:** `excalocal` is **hardcoded to bind only to `127.0.0.1` (localhost)**. This means it only accepts connections from the same computer it's running on.

Setting the `HOST` environment variable (`HOST=0.0.0.0`) **does not work** with `excalocal` because the application ignores it. The server is explicitly configured in its source code to listen on `127.0.0.1` only.

To make it accessible from other devices, you must either:
- **Modify the source code** to change the bind address (permanent fix), or
- **Use a proxy or port forwarding** to relay traffic from all network interfaces to `127.0.0.1` (workaround).

---

## Prerequisites

Before starting, ensure you have:

| Requirement | Details |
|-------------|---------|
| **Node.js** | Installed on the host computer |
| **excalocal** | Installed globally (`npm install -g excalocal`) or available via `npx` |
| **Administrator access** | Required for firewall changes and port forwarding |
| **Same network** | All devices must be on the same local network (same Wi-Fi or LAN) |

---

## Solution 1: Modify the Source Code (Recommended)

This is the **cleanest, most permanent solution**. No extra tools, no proxies, no port forwarding.

### Step 1: Locate the `excalocal` Script

Open **Command Prompt** and run:
```cmd
where excalocal
```

This will show the path to the executable. Typically, it's in:
```
C:\Users\YourUsername\AppData\Roaming\npm\excalocal
```

If that's a `.cmd` file, open it in Notepad to find the path to the actual JavaScript file. It usually contains a line like:
```
"%~dp0\node_modules\excalocal\excalocal"
```

The actual script is typically located at:
```
C:\Users\YourUsername\AppData\Roaming\npm\node_modules\excalocal\excalocal
```

### Step 2: Edit the File

1. Right-click the file and open it with **Notepad** (or any text editor).
2. Search for the line that contains:
   ```javascript
   host: '127.0.0.1'
   ```
3. Change it to:
   ```javascript
   host: '0.0.0.0'
   ```
4. **Save the file** (you may need administrator privileges to save in the `npm` folder).

### Step 3: Verify the Change

Run `excalocal` manually in Command Prompt:
```cmd
excalocal
```

Check the output. It should now be listening on all interfaces.

### Step 4: Test from Another Device

1. Find your computer's IP address (see [Finding Your Computer's IP Address](#finding-your-computers-ip-address) below).
2. On another device on the same network, open a browser and go to:
   ```
   http://[YOUR_IP]:3030
   ```
   (e.g., `http://192.168.1.100:3030`)

> **Note:** After modifying the source code, you don't need to set any environment variables. Your original batch file will work as-is.

---

## Solution 2: Use a Proxy Server

If you prefer not to modify the source code, you can use `local-ssl-proxy` to forward traffic.

### Step 1: Install the Proxy

```cmd
npm install -g local-ssl-proxy
```

### Step 2: Start `excalocal` Normally

```cmd
excalocal
```
(This binds to `127.0.0.1:3030`.)

### Step 3: Start the Proxy

In a **new** Command Prompt window:
```cmd
local-ssl-proxy --source 3031 --target 3030
```

**Important:** The `--source` port **cannot** be the same as the target port (3030). Use a different port like `3031`.

### Step 4: Connect from Other Devices

On other devices, use:
```
http://[YOUR_IP]:3031
```

### Why This Works

The proxy listens on `0.0.0.0:3031` (all interfaces) and forwards all traffic to `127.0.0.1:3030` where `excalocal` is running.

---

## Solution 3: Use Windows Port Forwarding

This uses **built-in Windows networking** (no extra software needed). It requires **Administrator privileges**.

### Step 1: Start `excalocal` Normally

```cmd
excalocal
```

### Step 2: Set Up Port Forwarding (Run as Administrator)

Open **Command Prompt as Administrator** and run:
```cmd
netsh interface portproxy add v4tov4 listenport=3031 listenaddress=0.0.0.0 connectport=3030 connectaddress=127.0.0.1
```

This forwards all traffic from `0.0.0.0:3031` to `127.0.0.1:3030`.

### Step 3: Connect from Other Devices

On other devices, use:
```
http://[YOUR_IP]:3031
```

### Step 4: Remove the Forwarding Rule (When Done)

```cmd
netsh interface portproxy delete v4tov4 listenport=3031 listenaddress=0.0.0.0
```

### View Active Forwarding Rules

```cmd
netsh interface portproxy show all
```

---

## Firewall Configuration (Critical)

**This is the most common reason why other devices cannot connect.** Even if the server is configured correctly, Windows Firewall will block incoming connections by default.

### Method 1: Quick Test (Temporary)

1. Go to **Windows Security** > **Firewall & network protection**.
2. Click on your active network (e.g., **Public network** or **Private network**).
3. Turn off the firewall temporarily.
4. Test the connection from another device.
5. **Turn the firewall back on immediately** after testing.

### Method 2: Add a Permanent Inbound Rule (Recommended)

1. Press **Windows Key + R**, type `wf.msc`, and press **Enter**.
   This opens **Windows Defender Firewall with Advanced Security**.

2. In the left pane, click **Inbound Rules**.

3. In the right pane, click **New Rule...**.

4. Select **Port** and click **Next**.

5. Select **TCP** and enter `3030` (or the port you're using) under **Specific local ports**. Click **Next**.

6. Select **Allow the connection**. Click **Next**.

7. **Check all three profiles**:
   - ☑ Domain
   - ☑ Private
   - ☑ Public
   Click **Next**.

8. Give the rule a name (e.g., "Excalocal") and click **Finish**.

### If Using a Different Port

If you're using a proxy or port forwarding on port `3031`, you need to add a separate rule for that port as well (or create a rule for a port range).

---

## Finding Your Computer's IP Address

On the **host computer** (the one running `excalocal`):

1. Open **Command Prompt**.
2. Run:
   ```cmd
   ipconfig
   ```
3. Look for the **IPv4 Address** under your active network connection:
   - **Wi-Fi**: Look under "Wireless LAN adapter Wi-Fi"
   - **Ethernet**: Look under "Ethernet adapter Ethernet"

   It will look like `192.168.1.100` or `10.0.0.5`.

4. **On other devices**, use this IP address (not `localhost` or `127.0.0.1`).

### Important

| Address | Works On | Description |
|---------|----------|-------------|
| `127.0.0.1` or `localhost` | Host computer only | Points back to itself |
| `192.168.x.x` or `10.x.x.x` | Any device on the same network | Your computer's actual network address |

---

## Automating with a Batch File

If you've modified the source code (Solution 1), your original batch file works without changes. Here's a complete, production-ready batch file that handles everything:

### Complete `Exca.bat` (After Source Code Modification)

```batch
@echo off
setlocal

:: ========================================
:: 1. CONFIGURATION
:: ========================================
set "BROWSER=firefox.exe"
set "URL=http://127.0.0.1:3030/"
set "PORT=3030"

:: ========================================
:: 2. KILL ANY PROCESS USING PORT 3030
:: ========================================
echo Checking for processes on port %PORT%...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :%PORT%') do (
    echo Killing process with PID %%a...
    taskkill /f /pid %%a >nul 2>&1
)

:: ========================================
:: 3. START EXCALOCAL
:: ========================================
echo Starting Excalidraw server...
start /b cmd /c "npx excalocal" >nul 2>&1

:: ========================================
:: 4. WAIT FOR SERVER TO START
:: ========================================
echo Waiting for server to initialize...
timeout /t 3 /nobreak > nul

:: ========================================
:: 5. OPEN FIREFOX
:: ========================================
echo Opening Firefox...
start "" "%BROWSER%" "%URL%"

:: ========================================
:: 6. DISPLAY NETWORK INFORMATION
:: ========================================
echo.
echo ========================================
echo Excalocal is running!
echo ========================================
echo Local access:  %URL%
echo.
echo To connect from other devices on this network, use:
echo http://[YOUR_IP]:%PORT%
echo.
echo Find your IP with: ipconfig ^| findstr IPv4
echo ========================================

exit
```

### Batch File with Proxy (If You Didn't Modify Source Code)

```batch
@echo off
setlocal

:: ========================================
:: 1. CONFIGURATION
:: ========================================
set "BROWSER=firefox.exe"
set "URL=http://127.0.0.1:3030/"
set "EXCALOCAL_PORT=3030"
set "PROXY_PORT=3031"

:: ========================================
:: 2. KILL PROCESSES ON BOTH PORTS
:: ========================================
echo Cleaning up ports...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :%EXCALOCAL_PORT%') do (
    taskkill /f /pid %%a >nul 2>&1
)
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :%PROXY_PORT%') do (
    taskkill /f /pid %%a >nul 2>&1
)

:: ========================================
:: 3. START EXCALOCAL
:: ========================================
echo Starting Excalidraw server...
start /b cmd /c "npx excalocal" >nul 2>&1

:: ========================================
:: 4. WAIT FOR EXCALOCAL
:: ========================================
timeout /t 2 /nobreak > nul

:: ========================================
:: 5. START PROXY
:: ========================================
echo Starting proxy on port %PROXY_PORT%...
start /b cmd /c "local-ssl-proxy --source %PROXY_PORT% --target %EXCALOCAL_PORT%" >nul 2>&1

:: ========================================
:: 6. WAIT FOR PROXY
:: ========================================
timeout /t 2 /nobreak > nul

:: ========================================
:: 7. OPEN FIREFOX
:: ========================================
echo Opening Firefox...
start "" "%BROWSER%" "%URL%"

:: ========================================
:: 8. DISPLAY NETWORK INFORMATION
:: ========================================
echo.
echo ========================================
echo Excalocal is running with proxy!
echo ========================================
echo Local access:  %URL%
echo.
echo To connect from other devices on this network, use:
echo http://[YOUR_IP]:%PROXY_PORT%
echo.
echo Find your IP with: ipconfig ^| findstr IPv4
echo ========================================

exit
```

### Important Batch File Notes

| Element | Explanation |
|---------|-------------|
| `start /b` | Runs the process in the background without opening a new window |
| `>nul 2>&1` | Suppresses all output (keeps things clean) |
| `timeout /t 3` | Waits 3 seconds for the server to start |
| `taskkill /f` | Force-kills any process using the port |

---

## Running Multiple Instances

You can run multiple isolated instances of `excalocal` for different projects.

### Command Syntax

```cmd
excalocal -b -n [NAME] -p [PORT]
```

| Flag | Description |
|------|-------------|
| `-b` | Run in background (headless mode) |
| `-n [NAME]` | Name the instance (creates a separate data directory) |
| `-p [PORT]` | Specify the port (default is 3030) |

### Examples

**Project 1 (Work):**
```cmd
excalocal -b -n work -p 3031
```

**Project 2 (Personal):**
```cmd
excalocal -b -n personal -p 3032
```

**Project 3 (Testing):**
```cmd
excalocal -b -n testing -p 3033
```

Each instance:
- Has its own separate data storage
- Runs on its own port
- Is completely isolated from other instances

### Accessing Multiple Instances

| Instance | Local Access | Network Access |
|----------|--------------|----------------|
| Work | `http://127.0.0.1:3031` | `http://[YOUR_IP]:3031` |
| Personal | `http://127.0.0.1:3032` | `http://[YOUR_IP]:3032` |
| Testing | `http://127.0.0.1:3033` | `http://[YOUR_IP]:3033` |

### How Many Connections Can One Instance Handle?

**There is no built-in limit.** One `excalocal` instance can serve an unlimited number of browser tabs and devices simultaneously. The practical limit depends on:
- Your computer's CPU and RAM
- Network bandwidth
- Complexity of the drawings

For typical use (a few people or a handful of tabs), performance will be fine.

---

## Troubleshooting Checklist

If other devices still can't connect, go through this checklist:

### 1. [ ] Correct IP Address
- **On other devices**, are you using the host computer's **actual IPv4 address** (e.g., `192.168.1.100`)?
- **Are you using `localhost` or `127.0.0.1` on other devices?** These only work on the host computer.

### 2. [ ] Firewall
- **Is Windows Firewall blocking the port?** Add an inbound rule for TCP port `3030` (or your chosen port).
- **Temporarily disable the firewall** to test if this is the issue.

### 3. [ ] Same Network
- **Are all devices on the same local network?** (Same Wi-Fi, same router)
- **Is one device on a guest network?** Guest networks are often isolated.

### 4. [ ] VPN
- **Is a VPN active on the host computer?** VPNs can interfere with local network traffic. Disable it temporarily to test.

### 5. [ ] Port Conflict
- **Is port `3030` being used by another application?** Run `netstat -ano | findstr :3030` to check.
- **Try a different port**: `excalocal -p 8080`

### 6. [ ] Server Status
- **Is `excalocal` actually running?** Check Task Manager for Node.js processes.
- **Run `excalocal` manually** in a Command Prompt window to see if there are any error messages.

### 7. [ ] Bind Address
- **Run `netstat -ano | findstr :3030`** and check the "Local Address" column:
  - `0.0.0.0:3030` or `[::]:3030` → **Good** (listening on all interfaces)
  - `127.0.0.1:3030` → **Problem** (only listening locally)

### 8. [ ] Proxy/Forwarding
- **If using a proxy**, is it running and configured correctly?
- **If using port forwarding**, was it set up with Administrator privileges?

---

## Important Security Note

**⚠️ Security Warning**

When you make `excalocal` accessible on your network by binding to `0.0.0.0`:

1. **Any device on your local network can access it** without authentication.
2. **No built-in authentication** or encryption is provided.
3. **Do not expose this to the public internet** (port forwarding on your router).

### Best Practices

| Do | Don't |
|----|-------|
| ✅ Use only on trusted local networks | ❌ Expose to the public internet |
| ✅ Use a firewall to restrict access | ❌ Disable firewall permanently |
| ✅ Turn off the server when not in use | ❌ Leave it running 24/7 |
| ✅ Use different ports for different projects | ❌ Share the port with other services |

---

## Quick Reference Card

| Task | Command |
|------|---------|
| Start excalocal | `excalocal` |
| Start on different port | `excalocal -p 8080` |
| Start named instance | `excalocal -b -n project1 -p 3031` |
| Find your IP | `ipconfig \| findstr IPv4` |
| Check port usage | `netstat -ano \| findstr :3030` |
| Kill process on port | `taskkill /f /pid [PID]` |
| Add firewall rule | Use `wf.msc` GUI |
| Add port forwarding | `netsh interface portproxy add v4tov4 listenport=3031 listenaddress=0.0.0.0 connectport=3030 connectaddress=127.0.0.1` |
| Remove port forwarding | `netsh interface portproxy delete v4tov4 listenport=3031 listenaddress=0.0.0.0` |

---

## Summary

| Solution | Difficulty | Permanent? | Extra Tools? |
|----------|------------|------------|--------------|
| **Modify Source Code** | Easy | ✅ Yes | ❌ No |
| **Proxy (local-ssl-proxy)** | Medium | ❌ No | ✅ Yes |
| **Windows Port Forwarding** | Medium | ❌ No | ❌ No |

**The recommended approach is Solution 1 (Modify the Source Code)** because it's:
- A one-time fix
- No extra tools required
- Works with your existing batch file
- No additional ports or processes to manage
