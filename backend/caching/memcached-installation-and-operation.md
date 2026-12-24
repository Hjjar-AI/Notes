---
title: Memcached - Installation and Operation
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Memcached - Installation and Operation

## Contents

- [1. Prerequisites](#note-section-1)
- [2. Download the Source Code](#note-section-2)
- [3. Configure the Build](#note-section-3)
- [4. Compile](#note-section-4)
- [5. Run Self‑Tests (Highly Recommended)](#note-section-5)
- [6. Install System‑Wide](#note-section-6)
- [7. Running Memcached](#note-section-7)
- [8. Verify the Server Is Running](#note-section-8)
- [9. Using Memcached with Your Application](#note-section-9)
- [10. Security Considerations](#note-section-10)
- [11. Optional Feature – TLS/SSL](#note-section-11)
- [12. Troubleshooting Common Build/Install Issues](#note-section-12)
- [13. Uninstalling](#note-section-13)
- [14. References](#note-section-14)


This guide walks you through the entire process of compiling **Memcached** from source on a Linux system (Ubuntu/Debian–based), verifying it, installing it system‑wide, and running it in production. It also covers common configuration options and troubleshooting.

---

<a id="note-section-1"></a>

## 1. Prerequisites

Memcached depends on **libevent** – a high‑performance event‑notification library. You also need a C compiler and standard development tools.

**Install required packages (Debian/Ubuntu):**
```bash
sudo apt update
sudo apt install build-essential autoconf libevent-dev libssl-dev libsasl2-dev
```

> **Note:**  
> - `libevent-dev` is mandatory.  
> - `libssl-dev` enables TLS/SSL support.  
> - `libsasl2-dev` enables SASL authentication.  
> - If you plan to use the **proxy** feature, you may need additional libraries (check the official docs).

---

<a id="note-section-2"></a>

## 2. Download the Source Code

Get the latest stable release from the [official website](https://memcached.org/downloads) or use `wget`:

```bash
wget https://memcached.org/files/memcached-1.6.45.tar.gz
tar -xzf memcached-1.6.45.tar.gz
cd memcached-1.6.45
```

(Replace `1.6.45` with the current version if newer.)

---

<a id="note-section-3"></a>

## 3. Configure the Build

The `configure` script detects your system and allows you to enable optional features.

**Basic configuration (minimal):**
```bash
./configure
```

**Common optional flags:**
| Flag | Purpose |
|------|---------|
| `--enable-tls`           | Enable SSL/TLS support (requires OpenSSL) |
| `--enable-sasl`          | Enable SASL authentication |
| `--enable-proxy`         | Enable the proxy layer (experimental) |
| `--enable-seccomp`       | Enable seccomp‑based sandboxing |
| `--disable-coverage`     | Disable code coverage instrumentation (speeds up build) |
| `--prefix=/usr/local`    | Set installation prefix (default is `/usr/local`) |
| `--with-libevent=/path`  | Specify libevent installation path if not found automatically |

**Example with TLS and SASL:**
```bash
./configure --enable-tls --enable-sasl
```

**If you see a message like `checking for sasl/sasl.h... no`**, install the SASL development package and re‑run `configure`.

---

<a id="note-section-4"></a>

## 4. Compile

```bash
make -j$(nproc)
```
The `-j` option speeds up compilation by using all CPU cores.

---

<a id="note-section-5"></a>

## 5. Run Self‑Tests (Highly Recommended)

```bash
make test
```
This runs two test suites:
- **`testapp`** – quick unit tests.
- **A full Perl‑based test suite** – extensive functional tests.

All tests should pass. Some may be skipped if optional features are not compiled in – that’s expected.

> **What to look for:**  
> `Result: PASS` and `All tests successful` – if you see that, your build is solid.

---

<a id="note-section-6"></a>

## 6. Install System‑Wide

```bash
sudo make install
```
This copies:
- The binary `memcached` → `/usr/local/bin`
- The man page → `/usr/local/share/man/man1`
- Header files → `/usr/local/include/memcached` (useful for developers)

Now you can run `memcached` from any terminal.

---

<a id="note-section-7"></a>

## 7. Running Memcached

### 7.1 Basic Startup (Foreground)

```bash
memcached -u mhmmd-ali -m 64 -p 11211 -v
```
- `-u` – user to run as (do **not** run as root).
- `-m` – maximum memory in MB (default 64).
- `-p` – port (default 11211).
- `-v` – verbose logging (use `-vv` for even more details).

### 7.2 Run as a Daemon (Background)

```bash
memcached -d -u mhmmd-ali -m 128 -p 11211
```
- `-d` – daemon mode.

### 7.3 Start with Specific Options

| Option | Description |
|--------|-------------|
| `-c 1024` | Max simultaneous connections (default 1024) |
| `-t 4`   | Number of threads to use (default 4) |
| `-I 2m`  | Maximum item size (default 1 MB) |
| `-l 127.0.0.1` | Bind to a specific IP (default all interfaces) |
| `-U 0`   | Disable UDP (recommended for security) |
| `-o modern` | Use modern presets (e.g., `modern`, `no_hashtable_expand`) |

**Example (production‑ready):**
```bash
memcached -d -u memcache -m 2048 -c 4096 -t 8 -l 10.0.0.1 -p 11211 -U 0 -o modern
```

---

<a id="note-section-8"></a>

## 8. Verify the Server Is Running

```bash
# Check process
ps aux | grep memcached

# Connect with telnet and issue stats
telnet localhost 11211
stats
quit
```

Or use `echo "stats" | nc localhost 11211`.

---

<a id="note-section-9"></a>

## 9. Using Memcached with Your Application

Memcached speaks a simple text protocol (and a binary protocol). Most programming languages have clients:

- **PHP**: `php-memcached` or `php-memcache`
- **Python**: `pylibmc` or `python-memcached`
- **Java**: `spymemcached`
- **Node.js**: `memcached` npm package

Example storing and retrieving a key using `telnet`:

```bash
set mykey 0 0 5\r
hello
get mykey
```

---

<a id="note-section-10"></a>

## 10. Security Considerations

- **Never run as root** – always use a dedicated user (e.g., `memcache`).
- **Bind to localhost** (`-l 127.0.0.1`) if only local services need it.
- **Disable UDP** (`-U 0`) to avoid amplification attacks.
- **Use firewalls** to restrict access to trusted IP ranges.
- **Consider SASL authentication** and TLS encryption if data is sensitive.

---

<a id="note-section-11"></a>

## 11. Optional Feature – TLS/SSL

If you compiled with `--enable-tls`, you can enable encryption:

```bash
memcached -o ssl_chain_cert=/path/to/cert.pem,ssl_key=/path/to/key.pem
```
Clients must then connect via TLS.

---

<a id="note-section-12"></a>

## 12. Troubleshooting Common Build/Install Issues

| Problem | Likely Fix |
|---------|------------|
| `configure: error: libevent is required` | Install `libevent-dev` and retry. |
| `checking for sasl/sasl.h... no` | Install `libsasl2-dev`. |
| `checking for openssl/ssl.h... no` | Install `libssl-dev` or disable TLS with `--disable-tls`. |
| `make test` fails with “Resource temporarily unavailable” | Try increasing system limits (e.g., `ulimit -n 4096`) or run tests with fewer parallel jobs. |
| `sudo make install` prompts for password and times out | Run it interactively, or configure sudo to allow passwordless execution for this command (not recommended for production). |
| Binary not found after install | Ensure `/usr/local/bin` is in your `PATH`. |
| Running gives “can't run as root” | Use `-u` to specify a non‑root user. |

---

<a id="note-section-13"></a>

## 13. Uninstalling

If you need to remove Memcached:

```bash
sudo rm /usr/local/bin/memcached
sudo rm /usr/local/share/man/man1/memcached.1
sudo rm -rf /usr/local/include/memcached
```

Or, if you used a custom `--prefix`, just delete that directory.

---

<a id="note-section-14"></a>

## 14. References

- Official documentation: [https://memcached.org/](https://memcached.org/)
- Man page: `man memcached`
- GitHub: [https://github.com/memcached/memcached](https://github.com/memcached/memcached)

---

**Now you have a fully built, tested, and installed Memcached server ready for production!**
