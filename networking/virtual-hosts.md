---
title: Virtual Hosts
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Virtual Hosts

## Contents

- [📖 Part 1: Understanding Virtual Hosts](#note-section-1)
- [📲 Part 2: Download and Installation](#note-section-2)
- [📝 Part 3: Creating Your Custom Hosts File](#note-section-3)
- [⚙️ Part 4: Importing and Activating in Virtual Hosts](#note-section-4)
- [🌐 Part 5: How Your Staff Should Access the Site (The URL is Key!)](#note-section-5)
- [🛠️ Part 6: Advanced Features & Tips](#note-section-6)
- [🐛 Part 7: Complete Troubleshooting Checklist](#note-section-7)
- [🔒 Part 8: Security & Privacy](#note-section-8)
- [❓ Part 9: Frequently Asked Questions (FAQ)](#note-section-9)


This guide covers everything from downloading the app to troubleshooting every possible issue. Follow it step-by-step, and your staff will be able to access your site using a custom name instead of an IP address.

---

<a id="note-section-1"></a>

## 📖 Part 1: Understanding Virtual Hosts

**Virtual Hosts** is an open-source Android application. Its main superpower is allowing you to use a custom `hosts` file on your phone **without needing root access**.

- **How it works**: It creates a local VPN on your phone. This VPN intercepts all DNS requests and checks them against your custom rules before looking them up on the public internet.
- **Open-Source License**: The project is released under the **GPL-3.0** license, meaning the source code is publicly available for review.
- **Official Project**: [https://github.com/x-falcon/Virtual-Hosts](https://github.com/x-falcon/Virtual-Hosts)

---

<a id="note-section-2"></a>

## 📲 Part 2: Download and Installation

You can download the APK file from these official/trusted sources:

- **GitHub Releases** (Recommended): [https://github.com/x-falcon/Virtual-Hosts/releases](https://github.com/x-falcon/Virtual-Hosts/releases)
- **Google Play**: Search for "Vpn Hosts (ad blocker & no root)"

After downloading the APK, open it on your phone to install. If your system blocks it with a "Unknown sources" warning, simply tap "Allow" or "Install anyway" (this is safe because the app is open-source).

---

<a id="note-section-3"></a>

## 📝 Part 3: Creating Your Custom Hosts File

This is the most critical step. You need to create a plain text file that tells the phone which domain points to which IP address.

### 1. File Format Rules
- Each line represents one rule: `IP_address domain_name`.
- Separate the IP and the domain with a **space** or a **Tab**.
- Lines starting with `#` are **comments** and will be ignored by the app.

### 2. Creating the File for Your Office Project
Based on our discussion, your server IP is `178.253.110.93` and you chose the domain `q.psy`. Your file should contain exactly this:

```
# Office internal site
178.253.110.93 q.psy
178.253.110.93 www.q.psy
```

**A critical reminder**: Your server's IP address must be **static** (it should never change). If your office router assigns IPs dynamically (via DHCP), your server's IP might change one day, and `q.psy` will stop working for everyone.

### 3. Saving the File
- Use any text editor on your phone (like Simple Text Editor, or even Notepad if you copy it from a PC).
- **File name**: You can name it anything, but using a `.txt` extension (e.g., `office.txt`) is highly recommended for easy identification.
- **File encoding**: **CRITICAL** - Save the file as **UTF-8 without BOM**. If you save it with a BOM (Byte Order Mark), the app might read strange characters at the beginning of the file and fail. Most simple editors do this by default; advanced ones like VS Code let you choose the encoding.

### 4. (Optional) Advanced Feature: Wildcards
Virtual Hosts supports wildcard DNS records. If you want *every* possible subdomain of `q.psy` (like `test.q.psy`, `app.q.psy`, `api.q.psy`) to point to your IP, use a leading dot:

```
178.253.110.93 .q.psy
```

---

<a id="note-section-4"></a>

## ⚙️ Part 4: Importing and Activating in Virtual Hosts

1.  **Open the app**: Launch Virtual Hosts.
2.  **Select your file**: Tap the **blue button** located at the bottom-center of the screen.
3.  **Browse**: Navigate through your phone's storage and select your `office.txt` file.
4.  **Start the service**: Tap the **large white button** (it looks like a power/play button).
5.  **Grant VPN permission**: A system popup will ask for VPN connection permission. Tap **"OK"** or **"Allow"**. This is required for the app to intercept DNS requests.
6.  **Confirm it's active**: The big button will turn **GREEN**. This means your custom `hosts` rules are now active on the device.

---

<a id="note-section-5"></a>

## 🌐 Part 5: How Your Staff Should Access the Site (The URL is Key!)

This is the most common point of failure. Please share these exact instructions with your office staff.

### 1. The Correct Way to Type the URL
**DO NOT** type `q.psy` into the address bar by itself. If you do, the browser will treat it as a search term and send it to Google.

**You MUST type the full protocol**:
```
http://q.psy
```

### 2. The Port Number Rule (Absolutely Vital!)
The `hosts` file **only** maps a domain name to an IP address. It **cannot** specify a port number.

- If your web server is running on the **default HTTP port 80**, staff type `http://q.psy` and it will work.
- If your web server is running on **any other port** (e.g., `3000`, `5000`, `8080`, `8001`), they **must** include the port number in the URL:

```
http://q.psy:3000
```
*(Replace `3000` with your actual port number!)*

---

<a id="note-section-6"></a>

## 🛠️ Part 6: Advanced Features & Tips

1.  **Download a Hosts File directly from a URL**:
    - On the app's main screen, **long-press** the blue "select hosts file" button.
    - A dialog will pop up. Paste a direct URL to a `.txt` hosts file and tap download. This is very useful if you want to use public blocklists.

2.  **Custom DNS Server**:
    - The app lets you set a custom DNS server (the default is Google's `8.8.8.8`). If your office has its own internal DNS, you can change it here.

3.  **Sync Rules Across Phones**:
    - You can export your rule list and share the file with colleagues via Bluetooth, email, or a messaging app. They just have to open the file with Virtual Hosts.

---

<a id="note-section-7"></a>

## 🐛 Part 7: Complete Troubleshooting Checklist

If `http://q.psy` doesn't open, go through this checklist **in order**:

**1. Is the VPN active?**
- Open the Virtual Hosts app. Is the big button **GREEN**? If it's white/off, tap it to start. 

**2. Did you select the correct file?**
- Go back to the app and check the file path at the top. Is it definitely your updated `office.txt` file and not an older one?

**3. DNS Cache (Mobile Data / Wi-Fi)**
- Android sometimes caches DNS lookups. Force a reset:
    - Turn on **Airplane Mode** for 10 seconds, then turn it off.
    - OR, completely close your browser app (swipe it away from recent apps) and reopen it.

**4. Android "Private DNS" Conflict (Android 9 and above)**
- This is a hidden setting that breaks Virtual Hosts!
- Go to your phone's **Settings** > **Network & Internet** > **Advanced** > **Private DNS**.
- If it is set to **"Private DNS provider hostname"**, change it to **"Off"**.
- *Why?* Private DNS uses encrypted DNS-over-TLS, which bypasses the app's VPN interception.

**5. Test the IP Directly (The Ultimate Test)**
- Open your browser and type `http://178.253.110.93` (add `:your_port` if needed).
    - **If this opens your site**: The problem is 100% with the hosts file / DNS. Re-check the file content and restart the app.
    - **If this does NOT open your site**: The problem is with your **server or network**, not the Virtual Hosts app. Check your server firewall, Wi-Fi connectivity, and ensure the server is actually running.

**6. The HTTP vs HTTPS trap**
- If your server uses `HTTPS` (port 443), you must type `https://q.psy`. If it only uses HTTP, stick with `http://`.

---

<a id="note-section-8"></a>

## 🔒 Part 8: Security & Privacy

- **Open-Source Trust**: Because the source code is public, security researchers can verify it doesn't contain spyware or malware.
- **Data Collection**: According to its Google Play listing, this app **does not share user data with third parties** and **does not collect user data**.
- **VPN Scope**: Remember, because it creates a local VPN, all your phone's network traffic technically passes through it. This is how it intercepts DNS requests. It does not route traffic to an external server; everything stays locally on your device.

---

<a id="note-section-9"></a>

## ❓ Part 9: Frequently Asked Questions (FAQ)

**Q1: Do I need to root my phone?**
- **A:** Absolutely not. That is the main purpose of this app.

**Q2: Will this slow down my internet or drain my battery?**
- **A:** Negligibly. The app only intercepts DNS requests (tiny data packets). The battery and speed impact is so small you won't notice it.

**Q3: Can I use this to block ads?**
- **A:** Yes. You can download blocklists like StevenBlack's Unified Hosts and import them. However, you said you only want your office site, so we kept it clean!

**Q4: Why did the URL work one day and stop working the next?**
- **A:** Two likely reasons:
    1.  Your office server's IP address changed (it isn't static).
    2.  Your phone's Private DNS setting reverted to "Automatic" after a system update. Check Part 7.4 again.

**Q5: How do I turn the app off?**
- **A:** Open Virtual Hosts and tap the **green button** until it turns white. The service is now stopped.

**Q6: Can I use this on multiple devices simultaneously?**
- **A:** Yes! You can share your `office.txt` file with all your colleagues. Each person installs the app, loads the file, and activates it. There is no limit or central server dependency.

---

### 🎯 Final Summary Checklist for Your Staff

To make it super simple for them, give your staff these 4 instructions:

1. Download and install Virtual Hosts.
2. Receive and open the `office.txt` file (or scan a QR code with the file).
3. Open the app, select the file, and tap Start (make sure the button turns **GREEN**).
4. **IMPORTANT**: Open your browser and type **`http://q.psy`** (add `:port` if your server doesn't use port 80).

---

### Server side: what the host must do

This guide is the client side: each device is told where a name points, without a DNS server. When the network has its own resolver instead, the server-side setup lives in [local DNS and intranet hosting](local-dns-and-intranet-hosting/README.md): names and records, `dnsmasq` or Technitium, and [TLS on a LAN](local-dns-and-intranet-hosting/intranet-web-hosting.md#tls-on-a-lan), which the hosts-file approach cannot provide.
