# Subnetting

The Complete Subnetting Reference Guide

Built from everything we've covered. Use this as your lookup document.

---

Part 1: The Absolute Basics

What is an IP address?

An IPv4 address is a 32-bit number written as 4 numbers separated by dots.

Example: 192.168.1.50

Each number is called an octet because it's 8 bits.

```
192  .  168  .   1   .   50
8bits   8bits   8bits   8bits   = 32 bits total
```

Each octet can be 0 to 255.

What is a subnet?

A subnet is a group of devices that can talk to each other directly without going through a router.

What is a subnet mask?

A subnet mask is a rule that tells a device:

"Which part of the IP is the neighborhood (network), and which part is the house (host)?"

The mask answers one question: "Is this destination local or remote?"

· Local → send directly
· Remote → send to the gateway (router)

What is a gateway?

The gateway is the router's IP address on your network. It's the door to the outside world.

· Usually the first usable IP (like 192.168.1.1) — but it's a convention, not a rule.
· Your device sends all non-local traffic to the gateway.

What is CIDR?

CIDR (Classless Inter-Domain Routing) is just a shortcut for the subnet mask.

/24 means the same thing as 255.255.255.0.

The number after the slash = how many bits are locked as the network part.

---

Part 2: Binary (The Engine)

8-bit values

Each octet has 8 bits. Each bit is worth:

```
128   64   32   16   8   4   2   1
```

If the bit is 1, add it. If 0, ignore it.

Examples

Binary Math Decimal
00000001 1 1
00000101 4+1 5
00001010 8+2 10
11000000 128+64 192
11111111 128+64+32+16+8+4+2+1 255
10101010 128+32+8+2 170
11001000 128+64+8 200

Powers of 2 (memorize these)

Power Value
2¹ 2
2² 4
2³ 8
2⁴ 16
2⁵ 32
2⁶ 64
2⁷ 128
2⁸ 256
2⁹ 512
2¹⁰ 1,024
2¹⁶ 65,536

---

Part 3: The 256 Rule (The Core of Everything)

The last octet has 256 possible values (0 to 255).

When you subnet, you slice those 256 numbers into equal blocks.

Slash Block size 256 ÷ block = number of blocks
/24 256 1
/25 128 2
/26 64 4
/27 32 8
/28 16 16
/29 8 32
/30 4 64

Every time the slash goes up by 1, the block size is cut in half.

Every time the slash goes down by 1, the block size doubles.

---

Part 4: Mask ↔ Block Size ↔ CIDR (The Conversion Table)

The formula: Mask last octet = 256 − block size

CIDR Block size Mask last octet Full Mask # of blocks
/24 256 0 255.255.255.0 1
/25 128 128 255.255.255.128 2
/26 64 192 255.255.255.192 4
/27 32 224 255.255.255.224 8
/28 16 240 255.255.255.240 16
/29 8 248 255.255.255.248 32
/30 4 252 255.255.255.252 64
/31 2 254 255.255.255.254 128
/32 1 255 255.255.255.255 256

How to read any mask:

· 255.255.255.0 → one big block of 256
· 255.255.255.192 → 4 blocks of 64
· 255.255.255.240 → 16 blocks of 16
· 255.255.255.248 → 32 blocks of 8

The bigger the mask number, the smaller the block.

---

Part 5: The 5-Step Subnet Calculation Method

Given any IP and mask, find everything.

Step 1: Get the block size

From the mask (or slash), look up the block size.

Step 2: List the blocks (streets)

Starting from 0, add the block size each time.

Step 3: Find which block the IP falls in

Look at the last octet (for /24–/32).

Step 4: Read the answers

· Network address = start of the block (reserved — not a device)
· Broadcast address = end of the block (reserved — not a device)
· Usable range = everything in between

Step 5: Count

· Total addresses = block size
· Usable hosts = block size − 2 (one for network, one for broadcast)

Worked example

IP: 192.168.1.100  Mask: 255.255.255.192

1. Mask 192 → block size 64
2. Blocks: 0–63, 64–127, 128–191, 192–255
3. 100 is in 64–127
4. Network: 192.168.1.64 · Broadcast: 192.168.1.127 · Usable: .65 – .126
5. Total 64 · Usable 62

---

Part 6: /24 to /32 (Fourth Octet Only)

In /24 and above, only the last octet changes. The first three octets are always the same (255.255.255.x).

Full reference table

CIDR Mask Block Blocks in last octet
/24 255.255.255.0 256 0–255
/25 255.255.255.128 128 0–127, 128–255
/26 255.255.255.192 64 0–63, 64–127, 128–191, 192–255
/27 255.255.255.224 32 0–31, 32–63, 64–95, 96–127, 128–159, 160–191, 192–223, 224–255
/28 255.255.255.240 16 0–15, 16–31, 32–47, ...
/29 255.255.255.248 8 0–7, 8–15, 16–23, ...
/30 255.255.255.252 4 0–3, 4–7, 8–11, ...
/31 255.255.255.254 2 0–1, 2–3, 4–5, ... (special: 0 usable — point-to-point)
/32 255.255.255.255 1 single IP (host route)

---

Part 7: /16 to /23 (Third Octet Changes)

When the slash goes below /24, you run out of room in the last octet. So the third octet starts to change.

Key idea: /23 = two /24s glued together.
/22 = four /24s glued together.
/21 = eight /24s glued together.

The block sizes in the third octet

CIDR Block in 3rd octet Mask # of /24s
/24 1 (no change) 255.255.255.0 1
/23 2 255.255.254.0 2
/22 4 255.255.252.0 4
/21 8 255.255.248.0 8
/20 16 255.255.240.0 16
/19 32 255.255.224.0 32
/18 64 255.255.192.0 64
/17 128 255.255.128.0 128
/16 256 (no change) 255.255.0.0 256

Worked example: 192.168.5.10/22

1. /22 → block size in 3rd octet = 4
2. 3rd octet blocks: 0–3, 4–7, 8–11, ...
3. 3rd octet = 5 → falls in 4–7
4. Network: 192.168.4.0 · Broadcast: 192.168.7.255 · Usable: 192.168.4.1 – 192.168.7.254

Worked example: 192.168.1.100/23

1. /23 → block size in 3rd octet = 2
2. Blocks: 0–1, 2–3, 4–5, ...
3. 3rd octet = 1 → falls in 0–1
4. Network: 192.168.0.0 · Broadcast: 192.168.1.255 · Usable: 192.168.0.1 – 192.168.1.254

---

Part 8: /8 to /15 (Second Octet Changes)

Below /16, the second octet starts changing.

CIDR Block in 2nd octet Mask
/16 1 (no change) 255.255.0.0
/15 2 255.254.0.0
/14 4 255.252.0.0
/13 8 255.248.0.0
/12 16 255.240.0.0
/11 32 255.224.0.0
/10 64 255.192.0.0
/9 128 255.128.0.0
/8 256 (no change) 255.0.0.0

Formula for any octet

Block size in an octet = 256 − (mask value in that octet)

And:

Total addresses = 2^(32 − CIDR)

---

Part 9: The Universal Formula

For any CIDR:

```
Host bits = 32 − CIDR
Total addresses = 2^(host bits)
Usable hosts = total − 2
```

Examples

CIDR Host bits Total Usable
/30 2 4 2
/28 4 16 14
/26 6 64 62
/24 8 256 254
/23 9 512 510
/22 10 1,024 1,022
/20 12 4,096 4,094
/16 16 65,536 65,534
/12 20 1,048,576 1,048,574
/8 24 16,777,216 16,777,214

---

Part 10: Private IP Ranges

These are reserved for private networks (home, office). They are not routed on the public internet.

Range CIDR # of addresses
10.0.0.0 – 10.255.255.255 10.0.0.0/8 16,777,216
172.16.0.0 – 172.31.255.255 172.16.0.0/12 1,048,576
192.168.0.0 – 192.168.255.255 192.168.0.0/16 65,536

Your home network is almost certainly 192.168.0.0/16 (usually 192.168.1.0/24 or 192.168.0.0/24).

Special addresses

Address Meaning
127.0.0.1 Loopback (your own device)
0.0.0.0 "This network" / default route
255.255.255.255 Local broadcast
169.254.x.x Link-local (self-assigned when DHCP fails)

---

Part 11: VLSM (Variable Length Subnet Masking)

VLSM = using different-sized subnets on the same network.

Why?

One department needs 100 IPs. Another needs 10. Giving both /25 (128 each) wastes addresses. VLSM lets you match subnet size to need.

The method

Always allocate largest to smallest.

Given 10.0.0.0/24, create:

· A: 100 devices
· B: 40 devices
· C: 10 devices

Group Need Smallest block CIDR Network Broadcast Usable
A 100 128 /25 10.0.0.0 10.0.0.127 .1 – .126
B 40 64 /26 10.0.0.128 10.0.0.191 .129 – .190
C 10 16 /28 10.0.0.192 10.0.0.207 .193 – .206

Next free: 10.0.0.208

The sizing cheat sheet

Need Smallest block CIDR Usable
1–2 4 /30 2
3–6 8 /29 6
7–14 16 /28 14
15–30 32 /27 30
31–62 64 /26 62
63–126 128 /25 126
127–254 256 /24 254
255–510 512 /23 510
511–1022 1024 /22 1,022

Rule: find the smallest "Usable" number that is ≥ your need.

---

Part 12: Route Summarization

Summarization = combining multiple subnets into one route.

Example

You have these four networks:

```
192.168.0.0/24
192.168.1.0/24
192.168.2.0/24
192.168.3.0/24
```

What's the summary?

Step 1: All four use the first 22 bits (they share 192.168.0.0 – 192.168.3.255).

Step 2: Check the third octet:

· 0 = 00000000
· 1 = 00000001
· 2 = 00000010
· 3 = 00000011

The first 6 bits are identical (000000). The last 2 bits change.

So the summary is 22 bits of network + 2 bits of "anything" = /22.

Summary: 192.168.0.0/22

Quick method

If you have 2 adjacent blocks, the summary is 1 smaller slash (e.g., two /24s = one /23).

· 2 /24s → /23
· 4 /24s → /22
· 8 /24s → /21
· 16 /24s → /20

But only if they're aligned (start on the right boundary).

---

Part 13: How Devices Use Subnetting

The phone's decision

1. My IP + mask → my subnet
2. Destination IP → is it in my subnet?
3. Yes → send directly (Layer 2)
4. No → send to gateway (Layer 3)

Example

Phone: 192.168.1.50/24 · Gateway: 192.168.1.1

· Destination 192.168.1.20 → same subnet → local
· Destination 8.8.8.8 → different → via gateway
· Destination 192.168.2.5 → different → via gateway

Who sets the subnet?

Who Role
Human Configures the router
Router Runs DHCP, hands out IP + mask + gateway
Phone/PC Accepts whatever it's given

DHCP

DHCP = Dynamic Host Configuration Protocol. It gives devices IP settings automatically.

The DHCP server (usually the router) provides:

· IP address
· Subnet mask
· Default gateway
· DNS server(s)

DNS

DNS = Domain Name System. Translates names (google.com) to IPs (142.250.80.46).

Static vs DHCP

Static DHCP
You type the IP manually Router assigns it
Good for servers, printers Good for phones, laptops
Must be inside the subnet Always inside the subnet

---

Part 14: Common Mistakes & Pitfalls

❌ Using network or broadcast as a device IP

.0 and the last address of each block are reserved. Don't assign them.

❌ Setting a gateway outside your subnet

If your IP is 192.168.1.50/24, your gateway must be 192.168.1.x. Not 192.168.2.1.

❌ Confusing total addresses with usable hosts

/24 = 256 total, 254 usable. Always subtract 2.

❌ Forgetting alignment

192.168.1.0/26 is valid. 192.168.1.10/26 is not a network address — the network is .0.

❌ Overlapping subnets

Your subnets must not overlap. VLSM works because each subnet occupies a distinct block.

❌ Thinking the mask is always 255.255.255.0

Below /24, the third octet changes. Below /16, the second octet changes.

❌ Confusing /23 with 256 × 256

/23 = 512 addresses (two /24s). 256 × 256 = 65,536 = /16.

---

Part 15: Quick-Reference Decision Tree

```
Given: IP + Mask (or CIDR)
         │
         ▼
    What's the block size?
    (mask = 256 − block, or use table)
         │
         ▼
    Which octet changes?
    /24–/32 → 4th octet
    /16–/23 → 3rd octet
    /8–/15  → 2nd octet
         │
         ▼
    List the blocks in that octet
         │
         ▼
    Where does my IP fall?
         │
         ▼
    Network = start of block
    Broadcast = end of block
    Usable = between them
```

---

Part 16: Full Practice Set

A. /24–/32

1. 192.168.10.75/26 → Network, Broadcast, Usable?
2. 192.168.10.200/27 → Network, Broadcast, Usable?
3. 10.1.1.45/28 → Network, Broadcast, Usable?
4. 172.16.0.130/25 → Network, Broadcast, Usable?
5. 192.168.1.250/30 → Network, Broadcast, Usable?

<details>
<summary>Answers</summary>

1. Block 64. 75 in 64–127. Network 192.168.10.64, Broadcast .127, Usable .65–.126
2. Block 32. 200 in 192–223. Network 192.168.10.192, Broadcast .223, Usable .193–.222
3. Block 16. 45 in 32–47. Network 10.1.1.32, Broadcast .47, Usable .33–.46
4. Block 128. 130 in 128–255. Network 172.16.0.128, Broadcast .255, Usable .129–.254
5. Block 4. 250 in 248–251. Network 192.168.1.248, Broadcast .251, Usable .249–.250

</details>

B. /16–/23

6. 192.168.5.10/22 → Network, Broadcast?
7. 172.16.20.5/20 → Network, Broadcast?
8. 10.0.3.100/23 → Network, Broadcast?

<details>
<summary>Answers</summary>

6. Block 4 in 3rd octet. 5 in 4–7. Network 192.168.4.0, Broadcast 192.168.7.255
7. Block 16 in 3rd octet. 20 in 16–31. Network 172.16.16.0, Broadcast 172.16.31.255
8. Block 2 in 3rd octet. 3 in 2–3. Network 10.0.2.0, Broadcast 10.0.3.255

</details>

C. VLSM design

9. From 192.168.100.0/24, design three subnets: 50, 25, 10 devices.

<details>
<summary>Answer</summary>

· 50 → /26 (64) → 192.168.100.0 – .63
· 25 → /27 (32) → 192.168.100.64 – .95
· 10 → /28 (16) → 192.168.100.96 – .111

</details>

D. Summarization

10. Summarize: 10.1.4.0/24, 10.1.5.0/24, 10.1.6.0/24, 10.1.7.0/24

<details>
<summary>Answer</summary>

All four span 10.1.4.0 – 10.1.7.255. Summary: 10.1.4.0/22

</details>

---

Part 17: Key Numbers to Memorize

Block sizes

256, 128, 64, 32, 16, 8, 4, 2, 1

Masks

0, 128, 192, 224, 240, 248, 252, 254, 255

CIDR → addresses

CIDR Total
/30 4
/29 8
/28 16
/27 32
/26 64
/25 128
/24 256
/23 512
/22 1,024
/21 2,048
/20 4,096
/16 65,536

The two formulas

```
Total addresses = 2^(32 − CIDR)
Usable hosts    = total − 2
```

The two relationships

```
Mask last octet = 256 − block size
Bigger slash → smaller subnet
```

---

Part 18: Glossary

Term Meaning
IP Internet Protocol — an address identifying a device
Octet One of the 4 numbers in an IPv4 address (0–255)
Subnet mask Rule defining which bits are network vs host
CIDR Shortcut notation (/24) for the mask
Block size Number of addresses in a subnet
Network address First address of a subnet (reserved)
Broadcast address Last address of a subnet (reserved)
Usable range Addresses between network and broadcast
Gateway Router IP — the path to other networks
DHCP Automatic IP assignment protocol
DNS Name-to-IP translation service
VLSM Using different-sized subnets in one network
Summarization Combining subnets into one route
Private IP Reserved range, not internet-routable
Public IP Globally unique, internet-routable

---

Final Notes

The whole system reduces to:

1. A mask cuts 256 numbers into blocks.
2. You find which block an IP is in.
3. Start = network. End = broadcast. Middle = usable.
4. Below /24, the cutting moves to the third octet.
5. Below /16, it moves to the second octet.
6. Total = 2^(32−CIDR). Usable = total − 2.

Everything else is just practice. You already did /28 correctly — the rest is repetition and knowing which octet to look at.

Keep this document. Come back to the table in Part 4 whenever you need a quick lookup.
