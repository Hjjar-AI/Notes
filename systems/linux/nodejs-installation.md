---
title: Node.js Installation
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Node.js Installation

Here is the **final, long, comprehensive guide** for installing Node.js on **Debian 12.15 (Bookworm) i386 (32-bit)**. This guide includes every essential detail, critical warnings, and thorough troubleshooting steps.

---

## Table of Contents
1. [Prerequisites & System Preparation](#prep)
2. [Method 1: APT Package Manager (Most Stable)](#method-apt)
3. [Method 2: NodeSource Repository (Newer Versions - PROCEED WITH CAUTION)](#method-nodesource)
4. [Method 3: NVM (Node Version Manager) (Most Flexible)](#method-nvm)
5. [Post-Installation Verification & Testing](#post-install)
6. [Critical Notes & Troubleshooting (Read This!)](#important)
7. [How to Uninstall Node.js](#uninstall)
8. [Final Summary & Recommendations](#summary)

---

<a name="prep"></a>
## 1. Prerequisites & System Preparation

Before you start any installation, ensure the following:

1.  **Sudo Privileges**: All installation commands require administrative rights.
2.  **Update Package Lists**: Open a terminal and refresh the local package index to fetch the latest available software information.
    ```bash
    sudo apt update
    ```
3.  **Install Basic Tools**: Make sure `curl` and `wget` are installed, as they will be used in some installation methods.
    ```bash
    sudo apt install -y curl wget
    ```
4.  **Check Your Architecture**: Confirm you are indeed running a 32-bit i386 system.
    ```bash
    uname -m
    ```
    The output should be `i686` or `i386`.

---

<a name="method-apt"></a>
## 2. Method 1: APT Package Manager (Most Stable)

This is the simplest, most reliable, and officially recommended method, especially for servers and production environments. Debian's official repositories provide Node.js packages for the i386 architecture, ensuring maximum stability and seamless dependency management.

- **Advantages**: Stable, auto-handles dependencies, integrates with system updates.
- **Disadvantages**: The version may not be the absolute latest. On Debian 12 (Bookworm), the repository provides **Node.js 18.x** LTS.

**Step-by-Step Instructions:**

1.  **Update the package list** (if not already done):
    ```bash
    sudo apt update
    ```

2.  **Install Node.js**:
    ```bash
    sudo apt install nodejs -y
    ```
    On Debian 12 i386, this installs the `nodejs` package (version `18.20.4+dfsg-1~deb12u2` or similar).

3.  **Install npm (Optional)**: npm is the Node.js package manager. Install it separately if you need it.
    ```bash
    sudo apt install npm -y
    ```

4.  **Verify the installation**:
    ```bash
    node --version
    npm --version
    ```
    You should see outputs similar to `v18.20.4` and `9.2.0`.

---

<a name="method-nodesource"></a>
## 3. Method 2: NodeSource Repository (Newer Versions - PROCEED WITH CAUTION)

If you need a more recent version than Debian's default repository (e.g., 20.x or 22.x), you can use the third-party NodeSource repository.

### ⚠️ **CRITICAL WARNING FOR i386 USERS**

NodeSource **officially states** that they **do not provide** pre-built binaries for the i386 (32-bit) architecture for Node.js versions 10 and above. While some older forum posts might suggest workarounds, the official stance is clear: **this method will very likely fail** on a pure i386 system. You may encounter dependency errors or "cannot execute binary file" messages.

If you still wish to attempt it (perhaps you are running a multi-architecture setup, which is advanced), follow these steps:

1.  **Install dependencies**:
    ```bash
    sudo apt install -y ca-certificates curl gnupg
    ```

2.  **Download and run the NodeSource setup script**. Replace `20.x` with your desired major version (e.g., `22.x`).
    ```bash
    curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
    ```
    This script adds the NodeSource APT repository and updates the package list.

3.  **Install Node.js** (npm is included automatically):
    ```bash
    sudo apt-get install -y nodejs
    ```

4.  **Verify the installation**:
    ```bash
    node --version
    npm --version
    ```

**If this fails**, do not be surprised. Move on to Method 3 (NVM), which can compile from source.

---

<a name="method-nvm"></a>
## 4. Method 3: NVM (Node Version Manager) - Most Flexible

NVM is a version manager for Node.js. It allows you to install, switch between, and manage multiple Node.js versions on a per-user basis. This is the **best choice for development environments**, especially on i386, because it can compile Node.js from source if pre-built binaries are not available for your architecture.

- **Advantages**: Install any version, switch between versions instantly, no `sudo` required (user-level installation).
- **Disadvantages**: Requires a separate installation; compiling from source for the first time can take a long time (15–30 minutes) and requires sufficient memory.

**Step-by-Step Instructions:**

1.  **Install build dependencies** (necessary for compiling from source):
    ```bash
    sudo apt install -y build-essential libssl-dev
    ```
    This installs `gcc`, `g++`, `make`, and OpenSSL development headers.

2.  **Install NVM**: Run the following command to download and execute the NVM installation script. Check the [nvm GitHub repository](https://github.com/nvm-sh/nvm) for the absolute latest version number and replace `v0.40.3` if needed.
    ```bash
    curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
    ```

3.  **Reload your terminal configuration**: Close and reopen your terminal, or run the following command to activate NVM in the current session:
    ```bash
    source ~/.bashrc
    ```

4.  **Verify NVM is installed**:
    ```bash
    nvm --version
    ```

5.  **Install Node.js**:
    - To install the latest LTS (Long-Term Support) version:
      ```bash
      nvm install --lts
      ```
    - To install a specific version, e.g., 20.x:
      ```bash
      nvm install 20
      ```
    - To install the absolute latest version:
      ```bash
      nvm install node
      ```
    - **Important**: If no pre-built binary is available for i386, NVM will automatically download the source code and compile it. This process can take 15-30 minutes, depending on your CPU. Do not interrupt it.

6.  **Switch between installed versions** (if you have multiple):
    ```bash
    nvm use 20
    ```

7.  **Set a default version** so it loads automatically in new terminals:
    ```bash
    nvm alias default 20
    ```

8.  **List all installed versions**:
    ```bash
    nvm ls
    ```

---

<a name="post-install"></a>
## 5. Post-Installation Verification & Testing

Regardless of which method you used, perform these checks to ensure everything works correctly.

1.  **Check versions**:
    ```bash
    node -v
    npm -v
    ```

2.  **Run a simple test program**: Create a basic HTTP server to verify Node.js functions properly.
    ```bash
    # Create a new test file
    echo 'const http = require("http");
    const server = http.createServer((req, res) => {
      res.writeHead(200, { "Content-Type": "text/plain" });
      res.end("Hello, World!\n");
    });
    server.listen(3000, () => {
      console.log("Server running at http://localhost:3000/");
    });' > test.js

    # Run the file
    node test.js
    ```
    Open your browser and navigate to `http://localhost:3000/`. You should see "Hello, World!". Press `Ctrl+C` in the terminal to stop the server.

3.  **Test npm** by installing a small package:
    ```bash
    npm install -g cowsay
    cowsay "Node.js works!"
    ```

---

<a name="important"></a>
## 6. Critical Notes & Troubleshooting (Read This!)

### 🔴 CPU Must Support SSE2 Instruction Set (The #1 Deal-Breaker)

This is the single most important requirement. The official Debian Node.js package for i386 **depends on `sse2-support`**. Your CPU **must support the SSE2 instruction set**; otherwise, installation will fail, or the binary will crash with "illegal instruction" errors.

- **How to check**: Run the following command. If the output includes `sse2`, your CPU supports it.
    ```bash
    cat /proc/cpuinfo | grep sse2
    ```
- **What if my CPU does NOT support SSE2?** You have limited options:
    - **Use NVM**: It will compile Node.js from source specifically for your CPU. This is your best bet, though it will be slow.
    - **Unofficial builds**: Download pre-compiled binaries from [unofficial-builds.nodejs.org](https://unofficial-builds.nodejs.org/download/release/), which provide builds for older CPUs.
    - **Upgrade hardware**: Consider moving to a 64-bit system if your hardware supports it (most CPUs from 2006 onward do).

### 📦 About npm

- With the **APT** method, `npm` is a separate package and must be installed manually.
- With **NodeSource** and **NVM**, `npm` is bundled with Node.js automatically.

### 🔄 The `node` vs `nodejs` Command

On Debian, the standard binary is `/usr/bin/nodejs`. However, many scripts expect `node`. Debian provides a symbolic link (via the `nodejs` package's post-install script) so that both `node` and `nodejs` usually work. If `node` is not found, try:
```bash
sudo apt install -y nodejs-legacy
```

### 🧹 Cleaning Up Conflicts

If you previously installed Node.js from a different source (e.g., a manual tarball), remove it first to avoid path conflicts:
```bash
sudo apt remove -y nodejs npm
```

### 📊 Memory Requirements for Compilation

If using NVM to compile from source, ensure your system has at least 1 GB of RAM (2 GB recommended). On low-memory systems, the compilation may fail with a "killed" error. You can add swap space temporarily:
```bash
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```
Remember to remove it afterward if needed.

---

<a name="uninstall"></a>
## 7. How to Uninstall Node.js

- **If installed via APT**:
    ```bash
    sudo apt remove nodejs npm
    sudo apt autoremove
    ```

- **If installed via NodeSource**:
    ```bash
    sudo apt remove nodejs
    sudo rm -f /etc/apt/sources.list.d/nodesource.list   # Clean up the repository
    sudo apt update
    ```

- **If installed via NVM**:
    ```bash
    nvm uninstall <version>   # e.g., nvm uninstall 20
    ```
    Or remove NVM entirely:
    ```bash
    rm -rf ~/.nvm
    ```
    Then remove the NVM lines from your `~/.bashrc`.

---

<a name="summary"></a>
## 8. Final Summary & Recommendations

| Method | Best For | Node.js Version | i386 Compatibility | Recommendation |
| :--- | :--- | :--- | :--- | :--- |
| **APT** | Servers, production, stability-first | 18.x (LTS) | ✅ Fully supported | ⭐⭐⭐⭐⭐ (Top Pick) |
| **NodeSource** | Needing a newer LTS | 20.x / 22.x | ❌ Officially unsupported | ⭐ (Avoid on i386) |
| **NVM** | Development, testing, multi-version | Any version | ✅ Works (compiles from source) | ⭐⭐⭐⭐ (Dev Choice) |

### ✅ Final Recommendation for Most Users

- If you want a **stable, hassle-free production environment**, use **Method 1 (APT)**. You get a well-tested Node.js 18.x LTS that works perfectly with Debian.
- If you are a **developer** needing the latest features or multiple versions for different projects, use **Method 3 (NVM)**. It is the most robust solution for i386 because it can adapt to your specific CPU, even if it lacks SSE2.

**Do not use Method 2 (NodeSource) on i386** — it is almost guaranteed to fail.

---

This guide covers everything from start to finish. If you encounter any specific errors, check the SSE2 requirement and your available memory first — those are the two most common pitfalls on 32-bit systems.
