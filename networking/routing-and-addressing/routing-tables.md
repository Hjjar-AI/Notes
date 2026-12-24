# Routing Tables

A routing table is the core decision engine of any IP host or router: every outbound packet is matched against its entries to select the best path. The table you shared—three entries with /32, /24, and default prefixes—is small but rich enough to illustrate almost every important concept in IP routing: longest prefix match, metric tie-breaking, default routing, host routes, interface pinning, and operational verification. This guide builds from those three rows outward into a comprehensive reference. It covers the theory behind route selection, a line-by-line analysis of your table, how to verify and troubleshoot it in Linux, how to make changes safely, and which advanced mechanisms (policy routing, route summarization, monitoring) matter in production.

---

1. Foundational Concepts

1.1 What a Routing Table Actually Is

A routing table is a data structure that maps destination prefixes to next-hop information. Each entry answers three questions:

1. Does this packet’s destination fall inside my prefix? (matching)
2. If multiple entries match, which one is most specific? (longest prefix match)
3. If specificity ties, which route has the better preference? (metric, administrative distance, policy)

Every entry minimally contains a destination and a gateway, but may carry additional attributes such as a metric or administrative distance. The table is not a static list of “all possible destinations”; it is a pruned decision structure—the system installs only the routes it considers usable, and it removes routes when their next hop becomes unreachable or their preference is superseded.

1.2 CIDR, Prefix Length, and Why /32, /24, and default Behave Differently

Classless Inter-Domain Routing (CIDR) replaced classful addressing with variable-length subnet masking (VLSM), allowing prefixes of any length. In CIDR notation, the number after the slash is the prefix length—the number of leading bits that identify the network.

· /32 means all 32 bits are fixed: a single host route. Only one exact IP address matches.
· /24 means the first 24 bits are fixed and the last 8 bits are free: a subnet of 256 addresses (254 usable in traditional point-to-point subnets).
· default is 0.0.0.0/0: zero fixed bits, so every destination matches. It is the least specific possible route and therefore the last resort.

The longer the prefix, the more specific the match. This is the single most important rule in IPv4 forwarding.

1.3 Longest Prefix Match: The First and Most Important Tie-Breaker

RFC 1812 formalizes the classic IPv4 route-selection algorithm as a sequence: basic match → longest match → best metric → policy. In practice, modern operating systems implement the spirit of this sequence, though the exact policy step varies.

Longest prefix match is absolute: it is applied before metric, administrative distance, or any policy rule. A /32 host route will always beat a /24 subnet route for the exact address it covers, even if the /24 route has a far lower metric. A /24 route will always beat the default route for addresses inside that subnet.

This ordering is why your table can contain a host route for 82.137.201.125 and a default route simultaneously without conflict: traffic to 82.137.201.125 takes the host route; everything else that does not fall inside 192.168.1.0/24 takes the default.

1.4 Metric: The Tie-Breaker Within the Same Specificity

When two or more routes have the same prefix length, the route with the lower metric wins. Metric is a cost value; different routing protocols define it differently (hop count, bandwidth, delay, composite cost), but within a single routing domain lower is always better.

Critical nuance: metric is only comparable within the same routing protocol or route source. A metric of 1 from one protocol and a metric of 1 from another protocol are not necessarily equivalent. That is why administrative distance exists.

1.5 Administrative Distance: The Tie-Breaker Between Route Sources

Administrative distance (AD) ranks the trustworthiness of the route source—connected interface, static route, OSPF, EIGRP, RIP, and so on. Lower AD is preferred. AD is used only when routes of the same prefix length come from different sources and therefore have metrics that are not directly comparable.

In a Linux host, AD is not exposed as a single universal number in the same way as Cisco IOS, but the same principle appears through route protocol preference (proto), route type, and policy-routing rules. In a Cisco router, the AD table is explicit. In both cases, the ordering is: longest prefix first, then source preference, then metric.

---

2. Line-by-Line Analysis of Your Routing Table

Your table is reproduced below with the most likely interpretation of each field:

# Dest IP Mask Prefix Gateway Metric Device Use
1 82.137.201.125 32 82.137.201.125/32 82.137.201.125 1 poe4 0
2 192.168.1.0 24 192.168.1.0/24 192.168.1.1 1 enet0 765235
3 default 0 0.0.0.0/0 Node5 2 poe4 562440

Route 1 — Host Route to 82.137.201.125/32

· Prefix: /32 — a single host. This is the most specific possible IPv4 route.
· Gateway: the same as the destination. This is unusual on ordinary Ethernet but is completely normal in three scenarios:
  · Point-to-point links (PPP, PPPoE, IPoE, tunnels) where the peer address is on-link and no intermediate router is needed.
  · Host routes for a WAN peer or gateway that must be reached directly before a broader route can use it as a next hop.
  · Local interface address routing on some embedded or appliance-style networking stacks.
· Device: poe4 — this route is pinned to the poe4 interface.
· Use counter: 0 — no packets have matched this route since the counter was last reset (or since the route was installed). A zero counter is not inherently an error; it may simply mean no traffic to that exact host has been generated yet.
· Metric: 1 — low metric, but irrelevant here because no competing /32 route exists.

Operational implication: traffic to exactly 82.137.201.125 will never take the default route. If the host route exists to force traffic out poe4 to a specific peer, it will do so even if the default route changes.

Route 2 — Subnet Route to 192.168.1.0/24

· Prefix: /24 — covers 192.168.1.0 through 192.168.1.255.
· Gateway: 192.168.1.1 — the next-hop router for that subnet.
· Device: enet0 — traffic to this subnet is pinned to enet0.
· Use counter: 765235 — this route has matched hundreds of thousands of packets. It is the active LAN route and is clearly carrying the bulk of local traffic.
· Metric: 1 — the preferred route for this prefix (assuming no competing route with a lower metric exists).

Operational implication: any destination in 192.168.1.0/24 is routed via 192.168.1.1 on enet0. Because /24 is longer than default, this route takes precedence over the default for that subnet.

Route 3 — Default Route 0.0.0.0/0

· Prefix: 0.0.0.0/0 — matches every IPv4 destination not covered by a more specific route.
· Gateway: Node5 — a hostname or symbolic gateway name. The system must resolve this to an IP address at route-installation time or at forwarding time, depending on the stack.
· Device: poe4 — default traffic is pinned to poe4.
· Use counter: 562440 — the default route is heavily used, as expected for general internet-bound or off-subnet traffic.
· Metric: 2 — higher than the LAN route’s metric of 1. This metric does not compete with the /24 route for 192.168.1.0/24 traffic because prefix length takes precedence; it would only matter if another default route existed with a lower metric.

Operational implication: all traffic that is neither 82.137.201.125 nor inside 192.168.1.0/24 is sent to Node5 via poe4.

What the Table Tells You About Traffic Flow

· LAN traffic (192.168.1.0/24) → enet0 via 192.168.1.1. This is the high-volume path.
· Off-subnet / internet traffic → poe4 via Node5. This is the default path.
· The specific host 82.137.201.125 → poe4 directly. This is a pinned exception, likely for a WAN peer or a service that must not follow the default path.
· No overlapping routes with equal prefix lengths exist in this table. That means longest prefix match alone resolves every destination; metric and administrative distance are not currently contested for any prefix.

---

3. How the System Selects a Route for a Given Packet

The forwarding decision proceeds in this order:

1. Extract the destination IP from the packet header.
2. Find all routing-table entries whose prefix contains the destination.
3. Select the entry with the longest prefix length (most specific match). This step alone often produces a single winner.
4. If multiple entries share the same longest prefix length, apply the system’s preference rules:
   · Lower metric within the same route source.
   · Lower administrative distance (or equivalent protocol preference) between different sources.
   · Policy rules if policy-based routing is configured.
5. Resolve the next hop: if the gateway is not on a directly connected subnet, recursively look up the gateway’s address in the table.
6. Forward the packet out the indicated device toward the resolved next hop.

Step 5 is where recursive routing matters. Suppose the default gateway Node5 resolves to an IP that is not directly connected on poe4. The system must first find a route to that gateway IP before it can send the packet. If no such route exists, the default route is effectively unusable even though it appears in the table.

---

4. Operational Verification in Linux

The table format strongly resembles the output of Linux iproute2 or an embedded networking stack inspired by it. The following commands are the practical toolkit.

4.1 Inspect the Main Routing Table

```bash
ip route show
# or, equivalently:
ip route list
```

To see the table with metrics and protocol information:

```bash
ip -details route show
```

To inspect a specific prefix:

```bash
ip route show 192.168.1.0/24
ip route show 82.137.201.125/32
ip route show default
```

4.2 Ask the Kernel Which Route It Would Use

The single most useful diagnostic command is ip route get. It performs the exact lookup the kernel would perform for a destination and prints the selected route, including the resolved gateway and device.

```bash
ip route get 192.168.1.50
ip route get 82.137.201.125
ip route get 8.8.8.8
```

For a destination inside the LAN, the output should show 192.168.1.1 as the gateway and enet0 as the device. For the host route, it should show 82.137.201.125 as both destination and gateway on poe4. For an arbitrary internet address, it should show Node5 (resolved to an IP) via poe4.

4.3 Inspect All Routing Tables, Not Just main

Linux supports multiple routing tables. The table shown in your output may be the main table, but policy routing can install routes in other tables (local, default, custom numeric tables). Inspect them all:

```bash
ip route show table all
```

To see which table a specific route belongs to:

```bash
ip route show table main
ip route show table local
```

4.4 Monitor Routing-Table Changes in Real Time

Routing tables change. Interfaces go up and down, DHCP leases renew, VPN tunnels establish, and dynamic routing daemons add or remove routes. ip monitor route watches the kernel’s RTNETLINK socket and prints route additions, deletions, and changes as they happen.

```bash
ip monitor route
```

To include timestamps:

```bash
ip monitor -t route
```

To monitor all network events (links, addresses, routes, neighbors):

```bash
ip monitor all
```

For a persistent log, rtmon can be started at boot and write RTNETLINK messages to a binary file for later replay:

```bash
rtmon file /var/log/rtmon.log
```

4.5 Verify the Gateway Resolution for Node5

Because Node5 is a symbolic name, verify that it resolves to the intended IP and that the resolved IP is reachable:

```bash
getent hosts Node5
# or
ping -c 3 Node5
```

If Node5 resolves via DNS or /etc/hosts, a resolution failure or a changed IP can silently break the default route. If the route was installed with a symbolic gateway, some stacks resolve it once at installation; others resolve per lookup. Either way, verify the resolved address is the one you expect.

4.6 Check Neighbor and ARP State for the Next Hop

A route can exist but still fail if the next hop cannot be resolved at layer 2. Check the neighbor table:

```bash
ip neigh show dev enet0
ip neigh show dev poe4
```

For 192.168.1.1 on enet0, you should see a REACHABLE or STALE entry. For the poe4 next hop, a missing or FAILED neighbor entry will cause packets to be dropped even though the route is present.

---

5. Changing Routes Safely

5.1 Adding a Static Route with a Metric

The general syntax is:

```bash
sudo ip route add <prefix> via <gateway> dev <device> metric <number>
```

For example, to add a backup default route with a higher metric:

```bash
sudo ip route add default via 192.168.1.254 dev enet0 metric 100
```

If a default route already exists with metric 2, the new route with metric 100 will be installed but not preferred; it becomes a floating static route—used only if the primary default route is removed.

5.2 Replacing an Existing Route

ip route add fails if an identical prefix already exists. Use ip route replace to change it atomically:

```bash
sudo ip route replace default via 192.168.1.254 dev enet0 metric 100
```

5.3 Deleting a Route

```bash
sudo ip route del 82.137.201.125/32
sudo ip route del default
```

Deleting a route does not necessarily remove it permanently if a dynamic routing daemon or DHCP client re-installs it. For persistent configuration, edit the appropriate network configuration files or the routing daemon’s configuration.

5.4 Testing a Change Without Disrupting Traffic

Before committing a change, simulate the lookup with ip route get using the proposed gateway and device:

```bash
ip route get 203.0.113.10 via 192.168.1.254 dev enet0
```

This prints the resolved path without modifying the table.

---

6. Troubleshooting Scenarios

Scenario A: Traffic to 192.168.1.50 Goes Out the Wrong Interface

Symptom: ip route get 192.168.1.50 shows poe4 instead of enet0.

Likely cause: a more specific route (e.g., 192.168.1.50/32) exists on poe4, or the /24 route on enet0 has been removed or has a higher metric than an alternative /24 route.

Diagnosis:

```bash
ip route show table all | grep 192.168.1
ip route get 192.168.1.50
```

Fix: remove the conflicting more-specific route, or correct the metric on the competing /24 route.

Scenario B: Host Route to 82.137.201.125 Has a Zero Use Counter

Symptom: Use is 0 and you expect traffic to that host.

Possible causes:

· No application is actually sending traffic to that exact address.
· The route was just installed.
· The counter was reset.
· Traffic is being intercepted by a more specific policy rule or a firewall rule that drops it before the route is consulted.

Diagnosis: generate a test packet and re-check:

```bash
ping -c 1 82.137.201.125
ip route get 82.137.201.125
```

If the counter remains zero after confirmed traffic, inspect firewall and policy-routing rules.

Scenario C: Default Route Exists but Internet Traffic Fails

Symptom: ip route show default shows the route, but ping 8.8.8.8 fails.

Likely causes:

1. Node5 does not resolve or resolves to an unreachable address.
2. Recursive lookup fails: there is no route to reach Node5 itself.
3. Neighbor resolution fails on poe4.
4. Source-address selection picks an address that Node5 cannot route back to.

Diagnosis:

```bash
getent hosts Node5
ip route get 8.8.8.8
ip neigh show dev poe4
ping -c 3 Node5
traceroute -n 8.8.8.8
```

Scenario D: Duplicate or Overlapping Routes

When two routes cover the same prefix, the active route depends on prefix length first, then metric, then administrative distance. If you see duplicate entries for the same prefix, one is likely a stale route from a previous configuration or a different routing table.

Diagnosis:

```bash
ip route show table all | sort
```

Fix: remove the stale route, or adjust the metric so the intended route wins. If the duplicates come from different routing protocols, use administrative distance or protocol preference to control which one is installed.

---

7. Advanced Topics Worth Understanding

7.1 Policy-Based Routing (PBR)

Linux can maintain multiple routing tables and choose among them using rules. The ip rule command defines the order in which tables are consulted. By default, the kernel consults the local table, then the main table, then the default table. Policy routing lets you send traffic from a specific source, to a specific destination, or with a specific mark through a separate table.

Example: create a rule that sends traffic from 192.168.1.0/24 to a secondary table:

```bash
ip rule add from 192.168.1.0/24 table 100
ip route add default via 10.0.0.1 dev poe4 table 100
```

Inspect rules with:

```bash
ip rule show
```

Policy routing is powerful but dangerous: a rule can override longest-prefix-match semantics if it directs the lookup to a table with a less-specific route. Always verify with ip route get after adding rules.

7.2 Route Summarization and Supernetting

CIDR allows contiguous prefixes to be aggregated into a supernet, reducing table size. For example, 192.168.0.0/24 through 192.168.3.0/24 can be summarized as 192.168.0.0/22. Summarization is essential in large networks and in BGP, but it must be done carefully: a summary route will blackhole traffic for any sub-prefix that is not actually reachable.

Your table does not use summarization, but if you add more subnets in the 192.168.0.0/16 space, consider whether a summary route would simplify the table without creating reachability gaps.

7.3 Floating Static Routes and Backup Paths

A floating static route is a static route with a higher metric than the primary route. It remains in the table but is not preferred until the primary route disappears. This is a simple, protocol-independent way to provide backup connectivity.

Example:

```bash
# Primary default via Node5, metric 2
ip route add default via 192.168.1.1 dev enet0 metric 2

# Backup default via a secondary gateway, metric 100
ip route add default via 10.0.0.1 dev poe4 metric 100
```

If the primary route is removed, the backup becomes active automatically. If both remain, the lower-metric primary wins.

7.4 Route Monitoring and Alerting

ip monitor route is useful for interactive troubleshooting, but production systems need persistent logging and alerting. rtmon can capture RTNETLINK messages to a binary file, and tools such as netlink-aware monitoring daemons can trigger alerts when critical routes disappear.

A simple pattern is to run ip monitor route under a process supervisor and pipe its output to a log or alerting pipeline:

```bash
ip monitor route | while read -r line; do
  echo "$(date -Is) $line" >> /var/log/route-changes.log
done
```

7.5 IPv6 Considerations

Your table is IPv4-only, but the same concepts apply to IPv6 with two important differences:

1. IPv6 has no broadcast and no ARP; neighbor discovery uses ICMPv6.
2. IPv6 prefix lengths are typically /64 for LANs, and host routes are still /128.
3. The default route is ::/0, not 0.0.0.0/0.

Inspect IPv6 routes with:

```bash
ip -6 route show
ip -6 route get 2001:db8::1
```

---

8. Summary: Interpreting and Acting on Your Table

Your three entries implement a clean, layered forwarding policy:

· Most specific: 82.137.201.125/32 → direct via poe4. This is an exception path that bypasses the default.
· Subnet-specific: 192.168.1.0/24 → via 192.168.1.1 on enet0. This is the high-volume LAN path and wins over the default for its entire range.
· Least specific: 0.0.0.0/0 → via Node5 on poe4. This is the catch-all default and carries the second-highest traffic volume.

The table is internally consistent: no two entries have the same prefix length, so longest prefix match alone resolves every lookup; metric and administrative distance are not currently contested. The main operational risks are:

1. Node5 resolution failure or recursive lookup failure breaking the default route.
2. Neighbor resolution failure on poe4 or enet0 breaking the next hop even when the route exists.
3. Stale or duplicate routes added by dynamic daemons or manual changes, which can alter the active path without an obvious table change.
4. Policy rules that redirect lookups to other tables and override the expected longest-prefix behavior.

Verify with ip route get, monitor with ip monitor route, and always test changes on the specific destinations that matter before committing them. If you want, I can also translate this table into platform-specific commands (Cisco IOS, Juniper, Windows route print, or a Linux systemd-networkd configuration) or walk through a specific troubleshooting scenario with the exact commands to run.
