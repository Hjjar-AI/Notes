# 6RD and IPv6

6RD (IPv6 Rapid Deployment) — A Comprehensive Reference Guide

This guide is a complete technical reference for 6RD, covering its purpose, mechanics, configuration, address calculation, security model, troubleshooting, and comparisons with other transition technologies.

---

1. What Is 6RD?

6RD (IPv6 Rapid Deployment) is a stateless tunneling mechanism that allows an Internet Service Provider (ISP) to deliver production-quality IPv6 service to customers over its existing IPv4 access network. It is defined in RFC 5969 (August 2010).

The core idea is simple: embed a customer's IPv4 address into an IPv6 prefix so that the customer's router can automatically generate a usable IPv6 prefix for its LAN, and tunnel all IPv6 traffic to an ISP-operated Border Relay (BR) which connects to the native IPv6 internet.

6RD builds upon the earlier 6to4 mechanism but replaces the public anycast relay with an ISP-controlled BR and replaces the fixed 2002::/16 prefix with the ISP's own IPv6 prefix, giving the ISP full control over routing, security, and service quality.

---

2. The Four Mandatory 6RD Parameters (RFC 5969)

For any given 6RD domain (a single deployment scope managed by one ISP), every CE (Customer Edge router) and every BR must be configured with exactly the same four values:

Parameter RFC 5969 Name What It Means
IPv4MaskLen IPv4MaskLen The number of high-order bits that are identical across all CE IPv4 addresses in the domain. These bits are stripped from the IPv4 address before embedding.
6rd IPv6 Prefix 6rdPrefix The IPv6 prefix allocated by the ISP for this 6RD domain.
Prefix Length 6rdPrefixLen The length (in bits) of the 6rdPrefix.
Border Relay IPv4 6rdBRIPv4Address The public IPv4 address of the ISP's Border Relay.

Critical rule: All four values must be identical for every CE and BR within the same 6RD domain. If any value differs, the calculated prefixes will not match and routing will fail.

---

3. How the Delegated Prefix Is Calculated

The 6rd Prefix Delegation shown on your router's status page is not assigned by the ISP — it is computed locally from the four parameters above and the CE's own IPv4 address.

3.1 The Formula

The delegated prefix length is:

```
Delegated Prefix Length = 6rdPrefixLen + (32 − IPv4MaskLen)
```

The delegated prefix itself is constructed by:

1. Taking the 6rdPrefix (e.g., /32).
2. Taking the CE's IPv4 address.
3. Removing the high-order IPv4MaskLen bits from that IPv4 address.
4. Appending the remaining IPv4 bits (in order) to the 6rdPrefix.

3.2 Worked Example

Given:

· CE IPv4 address: 192.0.1.100
· 6rdPrefix: 2001:DB8::/32
· 6rdPrefixLen: 32
· IPv4MaskLen: 16

Calculation:

1. The first 16 bits of the IPv4 address (192.0) are stripped.
2. The remaining 16 bits (1.100) are embedded.
3. Delegated prefix length = 32 + (32 − 16) = /48.
4. The delegated prefix becomes something like 2001:DB8:0164::/48 (the exact hexadecimal encoding follows the standard IPv4-to-hex embedding rules).

3.3 Another Example (RFC 5969 Style)

If the 6rdPrefix is /32 and the ISP's customers are all within 10.0.0.0/8 (IPv4MaskLen = 8), then 24 IPv4 bits are used, and each CE receives a /56 delegated prefix (32 + 24 = 56).

Design constraint: The delegated prefix should be /64 or shorter to allow Stateless Address Autoconfiguration (SLAAC) on the LAN. This means 6rdPrefixLen + (32 − IPv4MaskLen) ≤ 64 is a practical requirement in most deployments.

---

4. Automatic Provisioning: DHCPv4 Option 212

Rather than requiring manual configuration, 6RD parameters are typically delivered via DHCPv4 Option 212. The option payload contains:

Field Size Description
IPv4MaskLen 1 byte The shared high-order IPv4 bit count (e.g., 0, 8, 16)
6rdPrefixLen 1 byte The prefix length (e.g., 32)
6rdPrefix 16 bytes The IPv6 prefix (e.g., 2001:db8::)
6rdBRIPv4Address 4 × N bytes One or more BR IPv4 addresses

On Cisco and many CPE routers, you can select “Automatically from DHCP” to obtain all four parameters without manual entry. If automatic provisioning fails, the values must be obtained from the ISP and entered manually.

---

5. Your Router's Configuration Fields Explained

Mapping the fields from your screenshot to the concepts above:

Router Field Corresponding 6RD Concept Notes
6RD Enable Master switch Turns the 6RD tunnel on or off.
6rd IPv6 Prefix 6rdPrefix / 6rdPrefixLen The ISP-provided IPv6 prefix and its length (displayed as prefix / length).
IPv4 Mask Length IPv4MaskLen Must match the ISP's value exactly. A wrong value here will produce a completely wrong delegated prefix.
6RD Border Relay IPv4Addr 6rdBRIPv4Address The ISP's BR address. All tunneled traffic is sent here.
6rd Prefix Delegation Computed result Read-only result of the algorithm described in Section 3. This is the prefix your router uses for its LAN.
Use PVC Optional DSL/ATM binding Relevant only for certain DSL deployments where the tunnel must be bound to a specific Permanent Virtual Circuit. Leave blank for standard Ethernet/Wi-Fi broadband.

---

6. Deployment Architecture and Data Flow

```
[LAN devices] ---IPv6---> [6RD CE Router] ---IPv6-in-IPv4 (Protocol 41)---> [ISP BR] ---Native IPv6---> [IPv6 Internet]
```

1. LAN side: The CE advertises the computed delegated prefix to LAN devices via Router Advertisement (RA). Devices configure IPv6 addresses as if on a native IPv6 network.
2. WAN encapsulation: The CE encapsulates each outbound IPv6 packet inside an IPv4 packet. The IPv4 destination is the BR address; the IPv4 source is the CE's own IPv4 address. The IPv4 protocol field is set to 41 (IPv6-in-IPv4).
3. BR decapsulation: The BR receives the protocol-41 packet, strips the IPv4 header, and forwards the IPv6 packet onto the native IPv6 internet.
4. Return path: Inbound IPv6 packets destined for the CE arrive at the BR. Because the CE's IPv6 prefix algorithmically encodes its IPv4 address, the BR can reverse the calculation to determine the correct IPv4 destination and re-encapsulate the packet.

This is a stateless operation: the BR does not maintain per-tunnel state, which allows it to scale easily and be deployed with anycast for redundancy.

---

7. Security Considerations

7.1 Compared to 6to4

6RD shares the same encapsulation as 6to4 (protocol 41), but because 6RD is deployed within a single ISP domain, it operates in a much more constrained environment than 6to4. The primary security difference is:

· 6to4 uses a public anycast relay and accepts traffic from any 6to4 host on the internet, creating spoofing and reflection risks.
· 6RD uses an ISP-managed BR and is intended only for the ISP's own customers. The BR can enforce anti-spoofing checks and protocol-41 filtering at the network edge.

7.2 The One Remaining Concern: Confidentiality

6RD, like 6to4, provides no encryption. The tunnel is a pure encapsulation mechanism, not a VPN. If confidentiality is required, IPsec should be run in the IPv6 domain (end-to-end or nearly end-to-end), not in the IPv4 underlay.

7.3 Operational Security Controls

· Filter protocol 41 at the network edge: Allow protocol-41 traffic only to and from the ISP's BR address. Block all other protocol-41 traffic.
· Anti-spoofing on the BR: The BR should validate that the embedded IPv4 address in the CE's IPv6 prefix matches the actual IPv4 source address of the tunnel packet.
· Do not expose 6RD to untrusted networks: Because 6RD is an ISP-domain mechanism, a CE should only establish a tunnel with its ISP's BR, not with arbitrary endpoints.

---

8. Troubleshooting Checklist

When 6RD is configured but IPv6 connectivity is not working, work through these steps in order.

① Verify parameter consistency

Confirm that 6rdPrefix, IPv4MaskLen, and BR IPv4 exactly match the values provided by the ISP (or delivered via DHCP Option 212). A single-bit error in IPv4MaskLen will produce a completely wrong delegated prefix.

② Test BR reachability over IPv4

From the CE, ping the BR's IPv4 address using IPv4. If the BR is not reachable, the tunnel cannot function.

③ Verify the computed delegated prefix

Check the router's status page for the 6rd Prefix Delegation. Use the formula in Section 3 to independently calculate what the prefix should be. If the router's result differs, the most likely cause is an incorrect IPv4MaskLen.

④ Confirm protocol 41 is not being dropped

6RD uses IPv4 protocol number 41, not TCP or UDP. Many firewalls and ISP access devices drop non-TCP/UDP protocols by default. Ensure that:

· Outbound protocol-41 traffic from the CE to the BR is permitted.
· Inbound protocol-41 traffic from the BR to the CE is permitted.

⑤ Test the tunnel interface itself

The CE and BR should support the IPv6 Subnet-Router anycast address for the delegated prefix. You can often ping this address to verify that the 6RD virtual interface is operational.

⑥ Check MTU and fragmentation

Tunneling adds overhead. Because 6RD is stateless, the tunnel endpoints cannot perform fragmentation; the standard recommendation is to ensure the underlying access network has an MTU larger than 1500 bytes, or to set the tunnel interface MTU to a safe value such as 1480 or 1280. Symptoms of an MTU problem include:

· Small packets (e.g., ping) succeed.
· Large packets (web pages, video, file transfers) hang or fail.

⑦ Check IPv4 lease stability

The 6RD delegated prefix is tied to the IPv4 address lease. If the IPv4 address changes, the IPv6 prefix changes, and LAN devices may lose connectivity until they renumber. ISPs should assign relatively long IPv4 lease times to minimize this disruption.

⑧ Review logs and counters

Many routers provide show 6rd or equivalent commands. Check:

· Tunnel packet counts (encapsulated/decapsulated).
· Delegated prefix value.
· BR address.
· Error counters for protocol-41 drops or MTU-exceeded events.

---

9. 6RD vs. Other IPv6 Transition Mechanisms

Feature 6RD 6to4 Teredo Native Dual-Stack
RFC RFC 5969 RFC 3056 RFC 4380 —
Encapsulation IPv6-in-IPv4 (Proto 41) IPv6-in-IPv4 (Proto 41) IPv6-in-UDP/IPv4 (port 3544) None
Relay ISP-operated BR Public anycast 192.88.99.1 Teredo server/relay ISP native
IPv6 prefix ISP's own prefix 2002::/16 2001::/32 ISP-assigned
NAT traversal No (designed for ISP-managed access) No Yes N/A
Statefulness Stateless Stateless Stateful Stateless
Security posture Good (single ISP domain, edge filtering possible) Poor (open relay, spoofing) Moderate (NAT traversal opens firewall pinholes) Best
Current status Limited ISP transition use Deprecated (RFC 7526) Deprecated Preferred

Key takeaway: 6RD is the ISP-controlled evolution of 6to4. It solves 6to4's relay-quality and security problems by keeping the BR inside the ISP's domain, but it remains a transition technology. Once native IPv6 is available, 6RD should be retired.

---

10. Advantages and Limitations of 6RD

Advantages

· ISP-controlled quality: The BR is managed by the ISP, ensuring reliable relay performance.
· Stateless BR: No per-tunnel state, enabling anycast redundancy and high scalability.
· Automatic provisioning: DHCP Option 212 allows zero-touch CE configuration.
· Algorithmic traceability: The ISP can always derive the IPv4 address associated with an IPv6 prefix, simplifying logging and abuse handling.
· Minimal changes to IPv4 operations: The WAN interface, PPPoE, DHCP, and ATM/PPP encapsulation remain unchanged.

Limitations

· Tied to IPv4 address stability: IPv4 lease changes cause IPv6 prefix changes and LAN renumbering.
· No encryption: Confidentiality requires IPsec in the IPv6 layer.
· MTU overhead: Encapsulation reduces effective MTU; fragmentation is not handled by the tunnel itself.
· Requires protocol-41 support: Firewalls and ISPs that block protocol 41 will prevent 6RD from working.
· Transitional by design: It is not a long-term substitute for native IPv6.

---

11. Quick Reference Summary

Question Answer
What does 6RD do? Delivers IPv6 over an IPv4 access network using stateless IPv6-in-IPv4 tunnels to an ISP BR.
What are the four required parameters? IPv4MaskLen, 6rdPrefix, 6rdPrefixLen, 6rdBRIPv4Address.
How is the delegated prefix calculated? 6rdPrefix + (CE IPv4 address with the top IPv4MaskLen bits removed). Length = 6rdPrefixLen + (32 − IPv4MaskLen).
What protocol number does 6RD use? IPv4 protocol 41 (IPv6-in-IPv4).
How is 6RD provisioned automatically? DHCPv4 Option 212 carries all four parameters.
What is the biggest security difference from 6to4? 6RD operates within a single ISP domain with an ISP-managed BR, rather than relying on a public anycast relay.
What is the biggest troubleshooting issue? Incorrect IPv4MaskLen (wrong prefix) or protocol-41 filtering by a firewall/ISP.
What is the recommended MTU? 1480 or lower, depending on the underlying access network.

---

This guide is intended as a standalone reference. For authoritative normative language, consult RFC 5969 directly.
