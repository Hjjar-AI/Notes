# Application and Website Filtering

The Complete Reference Guide to Blocking Facebook & Instagram (Websites and Apps)

1. Introduction: The Core Problem

You want to block Facebook and Instagram. A natural first step is to open your router's built-in IP/MAC filter page. However, this page is often ineffective for blocking modern social media for two key reasons:

1. HTTPS Encryption: Facebook and Instagram use HTTPS. The router can see the destination IP address and port (443), but it cannot see the domain name (e.g., facebook.com) or the specific page you are visiting. The URL is inside the encrypted tunnel.
2. Shared Infrastructure: These services use many IP addresses that are often shared with other websites. Blocking an IP can unintentionally break access to unrelated services.

Therefore, a more intelligent approach is required. This guide covers every viable strategy, from the simplest network-wide solution to advanced lockdown techniques.

---

2. Understanding Your Router's IP/MAC Filter Page

Before exploring alternatives, it is useful to understand exactly what the page you first encountered is designed to do. It operates at the Network and Transport layers (IP and Port) and is best for blocking traffic by IP address, port number, or protocol.

Key Fields Explained (Based on Standard Router Manuals)

Field What It Does Critical Detail
Direction Determines which traffic flow the rule affects. Options are typically Incoming (WAN to LAN), Outgoing (LAN to WAN), or Both .
Rule Type Chooses whether to filter by IP Address or MAC Address. MAC filtering identifies a specific physical device; IP filtering targets a logical address.
Source / Destination IP The IP address the traffic is coming from or going to. 0.0.0.0 means "any address" (Don't care).
Subnet Mask Defines the network range for the IP address. Used for blocking a range of IPs, not just a single one.
Port Number The specific port (e.g., 80 for HTTP, 443 for HTTPS). 0 means "any port" (Don't care).
Protocol The transport protocol: TCP, UDP, or ICMP. HTTPS uses TCP port 443.
Rule Unmatched Defines what happens if traffic does not match the rule. Forward = Allow the traffic and stop checking rules. Next = Skip this rule and check the next one in the list.

Why This Page Falls Short for Social Media
You could try to set a rule with Destination Port = 443 to block all HTTPS traffic, but this is a blunt instrument that would break nearly all secure websites. You could try to enter a Facebook IP address, but Meta uses thousands of IPs that change frequently, making this unreliable and prone to collateral damage.

---

3. The Recommended Solution: DNS Filtering

This is the most effective, all-round method for most homes. It works by intercepting the Domain Name System (DNS) request—the step where your device asks, "What is the IP address for instagram.com?"—and returning a block signal instead. Because the app or browser cannot find the server's IP, the connection fails.

Does it block apps? Yes, in most cases. The Facebook and Instagram apps rely on DNS lookups to connect to their servers. Blocking the domain at the DNS level prevents the app from establishing a connection, causing it to show errors or spin indefinitely.

Top DNS Filtering Services Compared

Service Cost Key Strengths Best For
NextDNS Free (300k queries/mo) or ~$20/year Highly customizable; block specific categories (e.g., Social Media); set time-based schedules (block during homework hours); detailed per-device logs. Users who want granular control and visibility.
OpenDNS FamilyShield Free (no account needed) Simple, set-and-forget. Blocks adult content by default. A free OpenDNS Home account allows you to check the "Social Networking" category for broader blocking. A straightforward, free, network-wide baseline.
CleanBrowsing Family Free / Paid Strong preset filters for family safety, including SafeSearch enforcement. The free tier is basic but effective. Simplicity and strong default protection.

How to Set Up DNS Filtering (General Steps)

1. Create an Account: Sign up with your chosen provider (e.g., NextDNS) and configure your blocklist in their dashboard (e.g., enable the "Social Media" category).
2. Access Router Admin: Log in to your router's admin panel, typically at 192.168.1.1 or 192.168.0.1.
3. Locate DNS Settings: Find the "DNS," "DHCP," or "Internet/WAN" settings section.
4. Enter DNS Addresses: Replace the existing DNS servers with the primary and secondary addresses provided by your filtering service.
   · Example (CleanBrowsing Family): 185.228.168.168 and 185.228.169.168 .
   · Example (OpenDNS Family Shield): 208.67.222.123 and 208.67.220.123 .
5. Save and Reboot: Save your changes and restart the router. You may need to reconnect devices to Wi-Fi for them to receive the new DNS settings.
6. Test: Try visiting a known blocked site to confirm the filter is active. OpenDNS provides internetbadguys.com as a safe test page.

Extending Protection Off-Home: For a child's phone, you can install the provider's configuration profile (e.g., from NextDNS) directly on the device. This applies the DNS filter even when the device is on mobile data or another Wi-Fi network.

---

4. Advanced Router-Based Methods

If you have a more sophisticated router (e.g., from LANCOM, MikroTik, or running OpenWrt), you can use features that operate at a deeper level than DNS.

Method A: Layer-7 Application Control

This feature identifies and blocks traffic based on the signature of the application, not just its IP or domain. It can distinguish between a Facebook app and a generic HTTPS connection.

· How it works: On routers that support it (like LANCOM with LCOS 10.30+), you can create a firewall rule that specifically targets the "Facebook" application or service and set it to "Block" .
· Key Requirement: For this to work effectively, the router must act as the DNS server, and clients must be prevented from bypassing it (see Section 6).
· MikroTik Example: On MikroTik routers, you can use the Layer7 Protocol filter. A rule can be added to the forward chain to drop packets matching a layer7-protocol pattern for facebook, instagram, etc.

Method B: IP-Based Blocking (for Advanced Firewalls)

The most reliable router-based method for blocking a service wholesale is to block the IP address ranges owned by Meta (the parent company of Facebook and Instagram). This works even against encrypted app traffic because you are blocking the destination network itself.

· How it works: On enterprise-grade firewalls (like FortiGate), you can create a "Deny" policy for the Internet Service Database (ISDB) entries for Meta-Web, Meta-Instagram, etc. This is a more robust version of the manual IP entry available on the basic filter page.

---

5. Device-Level Controls (Parental Control)

If you only need to block the apps on a specific phone or tablet, the built-in tools on iOS and Android are very effective and work regardless of the network (Wi-Fi or mobile data).

On iPhone / iPad (Screen Time)

1. Go to Settings > Screen Time.
2. Tap App Limits and then Add Limit .
3. Select the Social Networking category or choose the specific Facebook and Instagram apps.
4. Set the time limit to 0 minutes or a minimal value to effectively block them.
5. Alternatively, use Content & Privacy Restrictions > Allowed Apps & Features to toggle off the apps completely.

On Android (Digital Wellbeing / Family Link)

1. Open Settings > Digital Wellbeing & Parental Controls .
2. Tap App Timers and select the Facebook and Instagram apps.
3. Set the timer to 0 minutes to block usage.
4. For a more robust solution, use the Google Family Link app to approve or block specific apps on a child's supervised account.

Router-Based Parental Controls

Many consumer routers (TP-Link, Tenda, Mercusys, Hikvision) offer a dedicated Parental Control section. This is separate from the IP/MAC filter page and is specifically designed to block websites by domain name for specific devices on a schedule.

· How it works: You select a device, set a time schedule, and then enter the domain names to block (e.g., facebook.com, instagram.com).
· Important Formatting: When entering a website, use the plain domain format (e.g., facebook.com). Do not include https:// or www. .

---

6. Preventing Bypass: The Lockdown

A tech-savvy user can circumvent simple DNS filtering by changing their DNS settings, enabling encrypted DNS (DoH/DoT), or using a VPN. If you need to make the blocks stick, you must implement firewall rules on your router to close these loopholes.

Step 1: Force All DNS Traffic to Your Filter

Create firewall rules to intercept standard DNS traffic (UDP/TCP port 53) and redirect it to your router or filtering service. This prevents users from manually setting their device to a public DNS server like Google (8.8.8.8) to bypass your filter.

Step 2: Block Encrypted DNS (DoT & DoH)

· Block DoT: DNS-over-TLS uses port 853. Create a firewall rule to block all outbound TCP and UDP traffic on port 853 .
· Block DoH: DNS-over-HTTPS uses port 443, making it difficult to block without breaking all HTTPS traffic. You must block the specific IP addresses of known DoH providers (e.g., Google, Cloudflare, Quad9) at your firewall.

Step 3: Block VPN Connections

VPNs create an encrypted tunnel that bypasses all local filters. On advanced routers, you can use application control to identify and block VPN protocols, or block the specific ports they use (e.g., OpenVPN, WireGuard).

---

7. Quick Reference & Final Verdict

Goal Recommended Method Level of Difficulty
Block FB/Insta for everyone on Wi-Fi, including apps DNS Filtering (NextDNS or OpenDNS) Easy
Block FB/Insta on a specific phone/tablet Device-level controls (iOS Screen Time / Android Family Link) Easy
Block FB/Insta by domain name on a schedule Router Parental Controls (if available) Easy
Robust, network-level block (for advanced routers) Layer-7 Application Control or Meta IP Range Blocking Advanced
Stop a determined user from bypassing filters Firewall rules to block DoH, DoT, and VPNs Advanced

Final Verdict: For the vast majority of users, the single most effective and practical step is to set up a free NextDNS account and configure it on your router (Section 3). This will instantly block Facebook and Instagram—both websites and apps—for every device on your network. If you need to prevent circumvention, combine it with the bypass-prevention rules outlined in Section 6.

---
