# Networking Fundamentals

🌐 The Complete Beginner-to-Intermediate Networking Guide

Everything we discussed, expanded, connected, and organized into one reference document.

---

Table of Contents

1. Why Networking Models Exist
2. The OSI Model (All 7 Layers, In Depth)
3. The TCP/IP Model (What We Actually Use)
4. Layer 2 vs Layer 3 (The Full Deep Dive)
5. IP Addresses (Complete Guide)
6. Subnetting & Netmasks (Comprehensive)
7. ARP (The Bridge Between L2 and L3)
8. Hardware: Hubs, Switches, Routers
9. The Services That Make It Work (DHCP, NAT, DNS)
10. The Complete End-to-End Journey (Typing "google.com")
11. Troubleshooting Using the OSI Model
12. Common Beginner Mistakes
13. Quick Reference Cheat Sheet
14. Glossary

---

1. Why Networking Models Exist

Imagine two companies trying to build a bridge from opposite sides of a river. If they don't agree on the exact measurements, materials, and connection points beforehand, the bridge won't connect.

Networking has the same problem. Thousands of manufacturers (Apple, Cisco, Intel, Samsung) build network hardware and software. Without a shared blueprint, none of it would talk to each other.

The OSI model and TCP/IP model are those blueprints. They:

· Standardize how data is packaged and sent.
· Divide complex tasks into smaller, manageable pieces (layers).
· Allow troubleshooting by isolating problems to a specific layer.
· Let vendors specialize — one company can build a great cable (Layer 1) while another builds a great app (Layer 7), and they still work together.

Key mindset: The models are conceptual frameworks, not physical things. Your data doesn't "climb down 7 stairs" — the model just describes what happens at each stage.

---

2. The OSI Model (All 7 Layers, In Depth)

OSI = Open Systems Interconnection. Created by ISO (International Organization for Standardization) in 1984. It has 7 layers, numbered from 1 (bottom, physical) to 7 (top, software).

Mnemonic (Top → Bottom): All People Seem To Need Data Processing
Mnemonic (Bottom → Top): Please Do Not Throw Sausage Pizza Away

---

Layer 7 — Application

What it does: The layer closest to the user. It provides network services directly to applications (web browsers, email clients, chat apps).

Important clarification: This layer is NOT the application itself (Chrome, Outlook). It's the protocols those apps use. Chrome uses HTTP/HTTPS (Layer 7 protocols). Outlook uses SMTP/IMAP (Layer 7 protocols).

Protocols: HTTP, HTTPS, FTP, SMTP, IMAP, POP3, DNS, SSH, Telnet, SNMP

Data name: Data

Real-world example: You type google.com into Chrome. Chrome uses HTTP/HTTPS (a Layer 7 protocol) to format your request.

Troubleshooting clue: If your browser says "This site can't be reached" but your WiFi is connected, it might be a Layer 7 issue (DNS problem, HTTP error).

---

Layer 6 — Presentation

What it does: Translates, encrypts, compresses, and formats data so the receiving device can understand it.

Three jobs:

1. Translation: Converts data between formats (e.g., ASCII to EBCDIC, or JPEG to raw pixels).
2. Encryption: SSL/TLS encryption happens here (HTTPS).
3. Compression: Reduces file size (e.g., GZIP for web pages, MP3 for audio).

Protocols/Standards: SSL/TLS, JPEG, GIF, PNG, MP3, MP4, ASCII, Unicode

Data name: Data

Real-world example: When you visit an HTTPS site, your data is encrypted at this layer before being sent. The receiving server decrypts it at its own Layer 6.

Troubleshooting clue: SSL certificate errors ("Your connection is not private") are Layer 6 issues.

---

Layer 5 — Session

What it does: Opens, manages, and closes conversations (sessions) between two devices. It also sets checkpoints so if a large transfer fails, it can resume from the last checkpoint instead of starting over.

Key functions:

· Session establishment: "Hello, I want to talk to you."
· Session maintenance: Keeps the conversation alive.
· Session termination: "Goodbye, conversation over."
· Checkpointing: Saves progress (e.g., resuming a file download).
· Dialog control: Decides who speaks when (half-duplex vs full-duplex).

Protocols: NetBIOS, RPC (Remote Procedure Call), PPTP, SIP (for VoIP calls)

Data name: Data

Real-world example: When you log into a website and stay logged in for 30 minutes, a session is maintained. When you close the browser and the session ends, you're logged out.

Troubleshooting clue: "Session expired" errors or being randomly logged out = Layer 5 issue.

---

Layer 4 — Transport

What it does: Takes data from the layers above and breaks it into segments, numbers them, and ensures they arrive correctly (or not, depending on the protocol). This is the first layer that deals with end-to-end delivery (source device → destination device).

Two main protocols:

TCP (Transmission Control Protocol) — Reliable:

· Connection-oriented: Establishes a connection first (the "3-way handshake").
· Reliable: Confirms every segment arrived (ACKs). Retransmits lost data.
· Ordered: Numbers segments so they can be reassembled in the right order.
· Slower but guarantees delivery.
· Used by: Web browsing (HTTP/HTTPS), email, file transfers (FTP), SSH.

The TCP 3-Way Handshake:

1. SYN: Client → Server: "Can we talk?"
2. SYN-ACK: Server → Client: "Yes, let's talk."
3. ACK: Client → Server: "Great, confirmed."

UDP (User Datagram Protocol) — Fast:

· Connectionless: No handshake. Just fire and forget.
· Unreliable: No ACKs, no retransmission. If a packet is lost, it's gone.
· Unordered: Segments may arrive out of order.
· Faster but no guarantees.
· Used by: Live video streaming, online gaming, VoIP, DNS queries.

Port Numbers: Layer 4 uses ports to identify which application should receive the data.

· TCP/UDP Port 80 = HTTP (web)
· TCP/UDP Port 443 = HTTPS (secure web)
· TCP Port 22 = SSH (remote login)
· TCP Port 25 = SMTP (email sending)
· UDP Port 53 = DNS (name resolution)
· TCP/UDP Port 3389 = RDP (Windows Remote Desktop)

Data name: Segment (TCP) / Datagram (UDP)

Real-world example: When you download a file, TCP chops it into numbered segments. If segment #47 gets lost, TCP asks for it again. When you watch a live stream, UDP sends video frames without caring if a few are lost — a tiny glitch is better than a 5-second pause.

Troubleshooting clue: "Connection refused" or "Port blocked" = Layer 4 issue. Firewall blocking a port = Layer 4.

---

Layer 3 — Network

What it does: Logical addressing (IP addresses) and routing. This layer figures out the best path from source to destination across multiple networks (the internet).

Key functions:

· Logical addressing: Assigns IP addresses (source and destination).
· Routing: Determines the best path through routers.
· Fragmentation: Breaks packets into smaller pieces if a link can't handle the size.
· TTL (Time to Live): Prevents packets from looping forever (each router decreases TTL by 1; at 0, the packet dies).

Protocols: IP (IPv4, IPv6), ICMP (ping), OSPF, BGP, RIP

Device: Router

Data name: Packet

Real-world example: Your PC sends a packet to Google. The packet has your IP as source and Google's IP as destination. Routers along the way read the destination IP and forward it closer to Google.

Troubleshooting clue: "Destination host unreachable" or "Request timed out" (ping fails) = Layer 3 issue. Wrong IP or wrong gateway = Layer 3.

---

Layer 2 — Data Link

What it does: Physical addressing (MAC addresses) and local delivery. This layer moves data between devices on the same local network (same subnet). It also detects and corrects errors from Layer 1.

Key functions:

· MAC addressing: Source and destination hardware addresses.
· Framing: Wraps the Layer 3 packet in a frame with MAC addresses.
· Error detection: Uses FCS (Frame Check Sequence) to detect corrupted frames.
· Flow control: Prevents a fast sender from overwhelming a slow receiver.
· Switch operation: Switches use MAC addresses to forward frames to the correct port.

Sub-layers:

· LLC (Logical Link Control): Handles error checking and flow control.
· MAC (Media Access Control): Handles physical addressing and access to the medium.

Protocols: Ethernet, Wi-Fi (802.11), PPP, ARP (bridges L2 and L3)

Device: Switch

Data name: Frame

Real-world example: Your PC needs to send a packet to your router. Layer 2 wraps that packet in a frame with your PC's MAC as source and the router's MAC as destination. The switch reads the destination MAC and delivers the frame only to the router's port.

Troubleshooting clue: "WiFi connected but no internet" often means Layer 2 works (you're talking to the router) but Layer 3 is broken (router can't reach the internet). Duplicate MAC addresses or switch port failures = Layer 2.

---

Layer 1 — Physical

What it does: The actual hardware — cables, connectors, radio waves, electrical signals, light pulses. It transmits raw bits (1s and 0s) from one device to another.

Key functions:

· Encoding: Converts bits into electrical/light/radio signals.
· Signaling: Defines voltage levels, cable pinouts, data rates.
· Physical topology: How devices are physically connected (star, bus, ring).

Standards: Ethernet cables (Cat5e, Cat6), RJ45 connectors, fiber optic, WiFi radio frequencies (2.4 GHz, 5 GHz), USB, Bluetooth

Device: Hub, Repeater, cables, connectors, network interface card (NIC)

Data name: Bits

Real-world example: An Ethernet cable carries electrical pulses representing 1s and 0s. A fiber cable carries light pulses. WiFi carries radio waves.

Troubleshooting clue: "Cable unplugged," "No link light," "WiFi won't turn on" = Layer 1 issue. This is the first thing to check in any troubleshooting scenario.

---

OSI Model Summary Table

Layer Name Data Name Key Device Address Main Job
7 Application Data — — User-facing protocols
6 Presentation Data — — Encryption, compression, translation
5 Session Data — — Manage conversations
4 Transport Segment/Datagram Firewall Ports End-to-end delivery, reliability
3 Network Packet Router IP Address Routing across networks
2 Data Link Frame Switch MAC Address Local delivery, error detection
1 Physical Bits Hub, Cable — Raw signal transmission

---

3. The TCP/IP Model (What We Actually Use)

The OSI model is conceptual. The real internet runs on the TCP/IP model, which has 4 layers:

TCP/IP Layer Maps to OSI Layers What It Does
Application 7, 6, 5 User protocols (HTTP, DNS, SMTP)
Transport 4 TCP/UDP, ports
Internet 3 IP addressing, routing
Network Access 2, 1 MAC, physical transmission

Why does this matter? When IT pros say "Layer 3," they usually mean the Network layer (IP/routing). When they say "Layer 2," they mean Data Link (MAC/switching). The OSI model gives us a shared vocabulary for troubleshooting, even though TCP/IP is what actually runs.

---

4. Layer 2 vs Layer 3 (The Full Deep Dive)

This is the most important distinction in networking. Here's everything:

Feature Layer 2 (Data Link) Layer 3 (Network)
Address MAC Address (physical, burned into hardware) IP Address (logical, configurable)
Address Format AA:BB:CC:DD:EE:FF (48 bits) 192.168.1.10 (IPv4, 32 bits) or 2001:db8::1 (IPv6, 128 bits)
Address Changes? Never (permanent hardware ID) Yes (changes per network)
Key Device Switch Router
Data Name Frame Packet
Scope Local network (LAN) only Global (WAN, internet)
Routing? No — just delivers to the next hop Yes — chooses the best path
Broadcast Domain Yes — broadcasts stay within the subnet No — broadcasts don't cross routers
Decision Making Blindly delivers to a MAC address Reads routing table, makes decisions
Analogy The delivery truck driver who only knows the next stop The GPS navigation system plotting the whole route

The Critical Rule

Layer 3 stays the same the entire journey. Layer 2 changes at every single hop.

· Layer 3 (IP): Source IP and destination IP never change from your PC to Google.
· Layer 2 (MAC): Source MAC and destination MAC change at every router hop.

How They Work Together

1. Layer 3 decides: "The destination is in a different subnet. Send this to the router."
2. Layer 2 asks: "What's the router's MAC address?" (via ARP)
3. Layer 2 wraps the Layer 3 packet in a frame addressed to the router's MAC.
4. The router receives the frame, strips the Layer 2 frame, reads the Layer 3 packet.
5. The router creates a new Layer 2 frame for the next hop, with its own MAC as source and the next router's MAC as destination.
6. Repeat until the packet reaches its destination.

Real-World Troubleshooting

· "WiFi is connected but no internet" → Layer 2 works (you're talking to the router), Layer 3 is broken (router can't reach the internet).
· "Can't reach the printer but internet works" → Layer 3 works (internet is fine), but Layer 2 might be broken (wrong subnet, VLAN issue, or ARP problem).
· "Everything is slow" → Could be Layer 1 (bad cable), Layer 2 (switch overload), Layer 3 (routing loop), or Layer 4 (TCP retransmissions).

---

5. IP Addresses (Complete Guide)

What Is an IP Address?

An IP address is a logical address assigned to a device on a network. It has two parts:

· Network portion: Identifies the "neighborhood" (subnet).
· Host portion: Identifies the specific device within that neighborhood.

IPv4 Address Format

An IPv4 address is 32 bits, written as 4 numbers (octets) separated by dots. Each octet ranges from 0 to 255.

Example: 192.168.1.10

In binary: 11000000.10101000.00000001.00001010

IPv4 Address Classes (Historical)

Class Range Default Netmask Use
A 1.0.0.0 – 126.255.255.255 /8 Huge networks (rare today)
B 128.0.0.0 – 191.255.255.255 /16 Medium networks
C 192.0.0.0 – 223.255.255.255 /24 Small networks
D 224.0.0.0 – 239.255.255.255 — Multicast
E 240.0.0.0 – 255.255.255.255 — Experimental

Note: Modern networks use CIDR (Classless Inter-Domain Routing), which ignores these classes and lets you use any netmask size.

Private vs Public IP Addresses

Private IPs (used inside your home/office, not routable on the internet):

· 10.0.0.0 – 10.255.255.255 (10.0.0.0/8)
· 172.16.0.0 – 172.31.255.255 (172.16.0.0/12)
· 192.168.0.0 – 192.168.255.255 (192.168.0.0/16)

Public IPs: Everything else. Assigned by ISPs. Routable on the internet.

Why private IPs exist: IPv4 only has ~4.3 billion addresses. With billions of devices, we ran out. Private IPs + NAT (see Section 9) let millions of devices share a single public IP.

Special IP Addresses

Address Meaning
127.0.0.1 Loopback (your own device — "localhost")
0.0.0.0 "Any address" or "unknown" (used in routing)
255.255.255.255 Limited broadcast (everyone on the local network)
169.254.x.x APIPA (self-assigned when DHCP fails — a bad sign!)
192.168.1.0 Network address (first IP in a /24 subnet — not assignable)
192.168.1.255 Broadcast address (last IP in a /24 subnet — not assignable)

IPv6 (The Future)

IPv4 has ~4.3 billion addresses — exhausted in 2011. IPv6 has 128 bits = 340 undecillion addresses (3.4 × 10³⁸). Format: 2001:0db8:85a3:0000:0000:8a2e:0370:7334. It's slowly being adopted worldwide.

---

6. Subnetting & Netmasks (Comprehensive)

The Core Concept

A subnet is a group of IP addresses that share the same network portion. A netmask defines where the network portion ends and the host portion begins.

The Netmask Explained Simply

A netmask is a 32-bit number where:

· 1s = Network bits (locked, cannot change)
· 0s = Host bits (free, can change)

Example: 255.255.255.0 in binary:

```
11111111.11111111.11111111.00000000
```

The first 24 bits are locked (network). The last 8 bits are free (hosts).

CIDR Notation (The Slash)

/24 means "the first 24 bits are the network portion." It's shorthand for 255.255.255.0.

Common CIDR values:

CIDR Netmask Total IPs Usable IPs Block Size
/8 255.0.0.0 16,777,216 16,777,214 Huge
/16 255.255.0.0 65,536 65,534 Large
/24 255.255.255.0 256 254 Standard (home WiFi)
/25 255.255.255.128 128 126 Half a /24
/26 255.255.255.192 64 62 Quarter
/27 255.255.255.224 32 30 Small
/28 255.255.255.240 16 14 Tiny
/29 255.255.255.248 8 6 Very tiny
/30 255.255.255.252 4 2 Point-to-point links
/31 255.255.255.254 2 0* Special (RFC 3021)
/32 255.255.255.255 1 1 Single host

The "Minus 2" Rule: Every subnet loses 2 addresses:

· First IP = Network address (identifies the subnet itself — not assignable)
· Last IP = Broadcast address (sends to everyone in the subnet — not assignable)

So a /24 has 256 total but only 254 usable addresses.

Exception: /31 and /32 are special cases used for point-to-point links and single hosts, where the minus-2 rule doesn't apply the same way.

The Magic Number Trick (Block Size)

To find your subnet size, look at the last number in the netmask that isn't 255:

· 255.255.255.240 → 256 - 240 = 16 → Block size = 16 IPs
· 255.255.255.224 → 256 - 224 = 32 → Block size = 32 IPs
· 255.255.255.248 → 256 - 248 = 8 → Block size = 8 IPs
· 255.255.255.252 → 256 - 252 = 4 → Block size = 4 IPs

How Subnets Are Created (The Block List)

A /28 (16 IPs per block) splits 192.168.1.0/24 into these blocks:

· Block 1: 192.168.1.0 – 192.168.1.15
· Block 2: 192.168.1.16 – 192.168.1.31
· Block 3: 192.168.1.32 – 192.168.1.47
· Block 4: 192.168.1.48 – 192.168.1.63
· ...continuing every 16...
· Block 16: 192.168.1.240 – 192.168.1.255

Pattern: Each block starts at a multiple of the block size (0, 16, 32, 48, ...).

For each block:

· First IP = Network address (not usable)
· Last IP = Broadcast address (not usable)
· Middle IPs = Usable by devices

Example for Block 2 (192.168.1.16/28):

· Network: 192.168.1.16
· Usable: 192.168.1.17 – 192.168.1.30
· Broadcast: 192.168.1.31

How Your PC Uses the Netmask (The AND Operation)

When your PC wants to send data to an IP:

1. Take your IP AND your netmask → Result = your network address
2. Take destination IP AND your netmask → Result = destination network address
3. Compare the two results:
   · Same → Destination is in your subnet → Send directly via Layer 2 (MAC/ARP)
   · Different → Destination is in another subnet → Send to Default Gateway (router) for Layer 3 routing

Example: Your IP 192.168.1.10/24:

· Your network: 192.168.1.0
· Destination 192.168.1.20 → 192.168.1.0 → Same → Direct L2 delivery
· Destination 8.8.8.8 → 8.8.8.0 → Different → Send to router

Critical warning: If your netmask is wrong (e.g., /16 instead of /24), your PC might think a remote IP is local, and it will never send traffic to the router for that IP. Internet breaks instantly. Wrong netmask = #1 beginner misconfiguration.

Why Subnetting Exists

1. Reduce broadcast traffic: If 1,000 devices are in one giant subnet, every broadcast floods the whole network. Subnets contain broadcasts.
2. Security: Separate HR, Finance, and Guests into different subnets with firewall rules between them.
3. Organization: Easy to manage (10.0.1.x = servers, 10.0.2.x = workstations, 10.0.3.x = printers).
4. IP conservation: CIDR lets you allocate exactly the size you need (no waste).
5. Route summarization: One route can represent many subnets, shrinking global routing tables.

---

7. ARP (The Bridge Between L2 and L3)

The Problem

Layer 3 knows the destination IP. But Layer 2 needs a MAC address to deliver the frame. How does the PC get the MAC address for an IP it wants to reach?

Answer: ARP (Address Resolution Protocol).

How ARP Works

1. PC-A wants to send to 192.168.1.20. It has the IP but not the MAC.
2. PC-A broadcasts an ARP request to everyone on the local network: "Who has 192.168.1.20? Tell me your MAC!"
3. The device with that IP replies directly to PC-A: "That's me! My MAC is AA:BB:CC:11:22:33."
4. PC-A saves this in its ARP Cache (temporary memory) so it doesn't need to ask again for a few minutes.
5. PC-A can now build a Layer 2 frame with the correct destination MAC.

ARP and the Router (The Critical Part)

When PC-A wants to send to Google (different subnet):

· PC-A does NOT ask for Google's MAC. It knows Google is remote.
· PC-A asks: "Who has the router's IP (192.168.1.1)?"
· Router replies: "My MAC is 11:22:33:44:55:66."
· PC-A wraps the packet in a frame addressed to the router's MAC.
· The router receives it, strips the frame, reads the Layer 3 packet, and creates a new Layer 2 frame for the next hop (its own ARP request to find the next router's MAC).
· Repeat at every hop.

Key ARP Facts

· ARP only works within a subnet. It cannot cross a router.
· ARP is Layer 2.5 — it bridges L2 and L3 (some say it's L2, some say L3; it's conceptually in between).
· ARP cache can be viewed with arp -a (Windows/Mac/Linux).
· Gratuitous ARP: A device announces its own IP-MAC mapping without being asked (used when an IP changes, or when a duplicate IP is detected).

---

8. Hardware: Hubs, Switches, Routers

Hub (Layer 1 — Obsolete)

· What it does: Repeats electrical signals to all ports. Every device hears every transmission.
· Problem: Chaos — collisions everywhere. Slow. Insecure (everyone sees everyone's data).
· Status: Dead. Don't use.

Switch (Layer 2)

· What it does: Forwards frames only to the port where the destination MAC lives. Learns which MAC is on which port (MAC address table).
· Key features:
  · Full duplex: Send and receive simultaneously.
  · VLAN support: Can create multiple logical networks on one physical switch.
  · Spanning Tree Protocol (STP): Prevents loops.
· Layer 3 Switch: A switch that can also do IP routing (Layer 3) between VLANs. Faster than a traditional router for internal traffic.

Router (Layer 3)

· What it does: Connects different subnets/networks. Reads destination IP, checks routing table, forwards packets.
· Key features:
  · Routing table: Map of which network is reachable via which interface/next-hop.
  · NAT: Translates private IPs to a public IP (see Section 9).
  · Firewall: Many routers include basic firewalls.
· Port types:
  · LAN ports (RJ45): Connect to local devices (often internally bridged on home routers — all one subnet).
  · WAN port (RJ45): Connects to your ISP (one subnet).
  · SFP ports: Fiber connections (enterprise).
  · Console port: For management.

Home Router vs Enterprise Router

Feature Home Router Enterprise Router
LAN ports All one subnet (built-in switch) Separate, isolated physical ports
Multiple subnets Only via Guest Network (VLANs) Yes — many physical ports + VLANs
Routing protocols Static only OSPF, BGP, RIP, etc.
Management Web GUI CLI + GUI + APIs
Cost $50–$300 $500–$50,000+

Firewall (Layer 4, sometimes Layer 7)

· What it does: Filters traffic based on ports, IPs, and protocol. A next-gen firewall (NGFW) also inspects application data (Layer 7).
· Where it lives: Can be a separate device, built into a router, or software on a PC (Windows Firewall, iptables).

---

9. The Services That Make It Work (DHCP, NAT, DNS)

DHCP (Dynamic Host Configuration Protocol)

What it does: Automatically assigns IP addresses, netmasks, default gateways, and DNS servers to devices when they join a network.

How it works (DORA process):

1. Discover: Client broadcasts: "Is there a DHCP server?"
2. Offer: DHCP server replies: "I can give you 192.168.1.10."
3. Request: Client: "Yes, I'll take it."
4. Acknowledge: Server: "It's yours. Gateway is 192.168.1.1, DNS is 8.8.8.8."

Without DHCP: You'd have to manually type IPs for every device (static IPs). That's fine for servers but miserable for phones and laptops.

DHCP failure clue: If your PC gets a 169.254.x.x address (APIPA), DHCP failed.

NAT (Network Address Translation)

What it does: Translates private IPs to a public IP (and back) so devices on a private network can access the internet through one public IP.

How it works:

1. Your PC (192.168.1.10) sends a request to Google.
2. Router replaces the source IP with its public IP (e.g., 203.0.113.5) and assigns a port number to track the session.
3. Google replies to 203.0.113.5.
4. Router checks its NAT table, sees the port matches your PC's session, and forwards the reply to 192.168.1.10.

Types of NAT:

· SNAT (Source NAT): Rewrites source IP (used for outbound traffic).
· DNAT (Destination NAT): Rewrites destination IP (used for port forwarding).
· PAT (Port Address Translation): Many devices share one public IP using different port numbers (what home routers do).

Why NAT matters: It conserves IPv4 addresses and adds a layer of security (external devices can't directly reach internal devices unless you set up port forwarding).

DNS (Domain Name System)

What it does: Translates domain names (google.com) into IP addresses (142.250.190.46).

How it works:

1. You type google.com in your browser.
2. Browser asks your DNS server (configured by DHCP, e.g., 8.8.8.8 or your ISP's DNS).
3. DNS server looks up the IP and replies.
4. Browser connects to that IP.

Without DNS: You'd have to type IP addresses instead of names. Imagine memorizing 142.250.190.46 instead of google.com.

DNS failure clue: "This site can't be reached" but ping 8.8.8.8 works → DNS problem.

Common DNS servers: Google (8.8.8.8, 8.8.4.4), Cloudflare (1.1.1.1), OpenDNS (208.67.222.222).

---

10. The Complete End-to-End Journey (Typing "google.com")

Here's what happens from the moment you press Enter to the moment you see the page:

Step 1: Application Layer (L7)

· Chrome constructs an HTTP GET request: GET / HTTP/1.1 Host: google.com

Step 2: DNS Resolution (L7)

· Chrome needs Google's IP. It asks the DNS resolver (via UDP port 53).
· DNS returns 142.250.190.46.

Step 3: Presentation & Session (L6/L5)

· HTTPS encrypts the request via TLS (Layer 6).
· A session is established with Google's server (Layer 5).

Step 4: Transport Layer (L4)

· TCP 3-way handshake (SYN → SYN-ACK → ACK) to 142.250.190.46:443.
· Data is chopped into segments, numbered, and wrapped with TCP headers (source port, destination port 443).

Step 5: Network Layer (L3)

· Each segment is wrapped in an IP packet:
  · Source IP: 192.168.1.10
  · Destination IP: 142.250.190.46
· PC checks: "Is 142.250.190.46 in my subnet (192.168.1.0/24)? No."
· PC decides: "Send to my default gateway (192.168.1.1)."

Step 6: ARP (Bridging L2 and L3)

· PC needs the router's MAC. It sends an ARP request: "Who has 192.168.1.1?"
· Router replies: "My MAC is AA:BB:CC:DD:EE:FF."

Step 7: Data Link Layer (L2)

· PC wraps the IP packet in an Ethernet frame:
  · Source MAC: PC's MAC
  · Destination MAC: Router's MAC
· Sends the frame out the Ethernet/WiFi interface.

Step 8: Physical Layer (L1)

· The frame is converted into electrical signals (cable) or radio waves (WiFi) and transmitted.

Step 9: Router Processing

· Router receives the frame, strips the Layer 2 frame, reads the Layer 3 packet.
· Checks its routing table: "Destination 142.250.190.46 → send out WAN port."
· Router does a new ARP request for the next hop (ISP router).
· Creates a new Layer 2 frame (Source: Router's WAN MAC, Destination: ISP router's MAC).
· Forwards the packet.

Step 10: Repeat Across the Internet

· This process repeats across 10–15+ routers.
· At each hop:
  · Layer 3 (IP): Source and destination IPs stay the same.
  · Layer 2 (MAC): Source and destination MACs change every hop.

Step 11: Arrival at Google

· Google's server receives the packet, strips all headers.
· Processes the HTTP request, generates a response (HTML, CSS, JS).

Step 12: The Return Journey

· Google sends the response back the same way (TCP, IP, Ethernet).
· Your router receives it, uses NAT to forward it to your PC (192.168.1.10).
· Your PC reassembles the segments (TCP), decrypts (TLS), and Chrome renders the page.

Timeline

· DNS lookup: ~10–50 ms
· TCP handshake: ~50–100 ms (1 round trip)
· TLS handshake: ~100–200 ms (2 round trips)
· HTTP request/response: ~100–500 ms
· Total: ~200–1000 ms (0.2–1 second)

---

11. Troubleshooting Using the OSI Model

The OSI model is a troubleshooting checklist. Always start at Layer 1 and work up.

Layer 1 (Physical) — "Is it plugged in?"

· Is the cable connected? Is the link light on?
· Is WiFi enabled? Are you in range?
· Is the router powered on?
· Tools: Visual inspection, cable tester.

Layer 2 (Data Link) — "Can I reach my local network?"

· Are you getting a link? Is the switch port active?
· Is there a MAC address conflict?
· Is the VLAN configured correctly?
· Tools: arp -a, switch MAC address table, ip link (Linux).

Layer 3 (Network) — "Can I reach other networks?"

· Do you have a valid IP? (Not 169.254.x.x)
· Is the netmask correct?
· Is the default gateway reachable? (ping 192.168.1.1)
· Can you ping 8.8.8.8? (Tests internet routing)
· Tools: ipconfig / ifconfig, ping, traceroute / tracert.

Layer 4 (Transport) — "Is the port open?"

· Is the firewall blocking the port?
· Is the service running on the expected port?
· Tools: telnet <ip> <port>, netstat, nmap.

Layer 5–7 (Session/Presentation/Application) — "Is the app working?"

· Is the DNS resolving? (nslookup google.com)
· Is the SSL certificate valid?
· Is the application configured correctly?
· Tools: Browser dev tools, curl -v, nslookup, openssl s_client.

The Golden Rule

"Can't ping 8.8.8.8 but can ping 192.168.1.1" → Layer 3 issue (routing/internet problem).
"Can ping 8.8.8.8 but can't browse" → Layer 7 issue (DNS or app problem).
"WiFi connected but no internet" → Layer 2 works, Layer 3 broken.

---

12. Common Beginner Mistakes

1. Confusing MAC and IP addresses. MAC = permanent hardware ID (L2). IP = configurable logical address (L3).
2. Thinking a router is required for every subnet. One router can handle hundreds of subnets.
3. Forgetting the "minus 2" rule. Every subnet loses 2 addresses (network + broadcast).
4. Wrong netmask. If your netmask is /16 instead of /24, your PC thinks remote IPs are local and never sends them to the router. Internet breaks.
5. Thinking all home router LAN ports are separate subnets. They're usually one subnet (internally bridged switch).
6. Forgetting that Layer 2 MACs change at every hop. Only Layer 3 IPs stay the same end-to-end.
7. Thinking ARP works across the internet. ARP only works within a local subnet.
8. Confusing TCP and UDP. TCP = reliable, ordered, slower. UDP = fast, unreliable, unordered.
9. Ignoring Layer 1. Always check the cable first. It's the most common physical failure.
10. Thinking 192.168.1.0 and 192.168.1.255 are usable. They're reserved (network and broadcast).
11. Assuming DHCP always works. If you get 169.254.x.x, DHCP failed. Check the DHCP server.
12. Thinking NAT is security. NAT provides some obscurity but is not a firewall. Use a real firewall.

---

13. Quick Reference Cheat Sheet

OSI Model

Layer Name Data Device Address
7 Application Data — —
6 Presentation Data — —
5 Session Data — —
4 Transport Segment Firewall Port
3 Network Packet Router IP
2 Data Link Frame Switch MAC
1 Physical Bits Hub/Cable —

CIDR Cheat Sheet

CIDR Netmask Total IPs Usable IPs
/24 255.255.255.0 256 254
/25 255.255.255.128 128 126
/26 255.255.255.192 64 62
/27 255.255.255.224 32 30
/28 255.255.255.240 16 14
/29 255.255.255.248 8 6
/30 255.255.255.252 4 2

Key Protocols by Layer

· L7: HTTP, HTTPS, FTP, SMTP, DNS, SSH
· L6: SSL/TLS, JPEG, MP3
· L5: NetBIOS, RPC, SIP
· L4: TCP, UDP
· L3: IP, ICMP, OSPF, BGP
· L2: Ethernet, WiFi, ARP
· L1: Cat5e/Cat6, Fiber, RJ45

Essential Commands

Command What It Does
ipconfig / ifconfig Show IP config
ping <ip> Test connectivity (L3)
tracert / traceroute Show path to destination
nslookup <domain> Test DNS (L7)
arp -a Show ARP cache (L2)
netstat -an Show open ports (L4)
telnet <ip> <port> Test if a port is open (L4)

---

14. Glossary

Term Definition
ARP Address Resolution Protocol — maps IPs to MACs
Broadcast Sending data to all devices in a subnet
CIDR Classless Inter-Domain Routing — flexible subnetting
DHCP Automatically assigns IP addresses
DNS Translates domain names to IP addresses
Default Gateway The router IP your PC sends remote traffic to
Frame Layer 2 data unit (contains MAC addresses)
Hub Layer 1 device that repeats signals to all ports
IP Address Logical address (Layer 3)
LAN Local Area Network (your home/office network)
MAC Address Physical hardware address (Layer 2)
NAT Translates private IPs to public IPs
Netmask Defines network vs host portions of an IP
Packet Layer 3 data unit (contains IP addresses)
Port Number identifying an application (Layer 4)
Router Layer 3 device that connects different networks
Segment Layer 4 data unit (TCP)
Subnet A group of IPs sharing the same network portion
Switch Layer 2 device that forwards frames by MAC
TCP Reliable, connection-oriented transport protocol
UDP Fast, connectionless transport protocol
VLAN Virtual LAN — logical separation on one switch
WAN Wide Area Network (the internet)

---

Final Words

You've now covered more than most beginners learn in their first month of networking. The key takeaways:

1. OSI model = troubleshooting vocabulary. Use it to isolate problems layer by layer.
2. Layer 2 vs Layer 3 = the foundation. MAC addresses are local, IP addresses are global.
3. Netmasks are dividers. They define subnet size. Learn the block-size trick.
4. One router handles many subnets. Every subnet needs a gateway IP, not a separate router.
5. ARP bridges L2 and L3. It's how a PC finds the MAC address for an IP.
6. DHCP, NAT, and DNS are the three services that make home networking work.

What to learn next (in order):

1. VLANs — How one switch carries multiple subnets.
2. Routing protocols — How routers share routes (OSPF, BGP).
3. Firewalls & ACLs — How traffic is filtered.
4. VPNs — How encrypted tunnels work.
5. Wireless (802.11) — How WiFi actually works.
6. IPv6 — The future of addressing.

You've got a solid foundation. Keep asking questions, keep labbing (try Cisco Packet Tracer or GNS3 for free network simulation), and you'll be dangerous in no time. 🚀

---

End of guide. Bookmark this — it's your reference for months to come.
