# LAN Setup and DHCP

Here is a comprehensive reference guide based on the router configuration page you provided. It explains every setting, what the options mean, and how they interact in a typical network.

---

Router LAN, DHCP, DNS & IPv6 Configuration: A Complete Reference Guide

This guide covers the LAN-side configuration of a typical home or small-office router. It is organized by the sections shown on your router’s page: Router Local IP, DHCP, DHCP Table, DNS, Radvd, and DHCPv6.

---

1. Router Local IP

This section defines the router’s own identity on your local network. Every device on your LAN uses this information to reach the router, and the router uses it as the foundation for DHCP and routing.

IP Address

This is the router’s LAN IP address. It serves as the default gateway for all devices on your network. A typical value is 192.168.1.1 or 192.168.0.1. If you change this address, you must use the new address to access the router’s admin panel. The DHCP pool (see below) must reside within the same subnet as this address.

IP Subnet Mask

The subnet mask defines the size of your local network (the “subnet”). The most common home value is 255.255.255.0, which corresponds to a /24 network. In a /24 network with router IP 192.168.1.1:

· Usable host addresses: 192.168.1.1 to 192.168.1.254 (the .0 is the network address and .255 is the broadcast address).
· You have 254 usable addresses for devices.

A larger mask like 255.255.0.0 (/16) would allow many more devices but is rarely needed at home.

Dynamic Route

Dynamic routing allows the router to automatically learn routes to other networks by exchanging information with other routers using a routing protocol such as RIP or OSPF. This is an advanced feature. For a standard home network with a single router, dynamic routing is unnecessary and should generally be left disabled. It becomes relevant only when you have multiple routers or subnets and want them to share route information automatically.

Direction

This setting controls how the router handles dynamic routing updates when a dynamic routing protocol is active. The options typically are:

· Both: The router both sends its own routing table and accepts updates from other routers. Recommended if you are actually using dynamic routing and want full participation.
· Out Only: The router advertises its routes but does not accept updates from others.
· In Only: The router accepts updates from others but does not advertise its own routes.
· None: Disables the exchange of routing information entirely.

If you are not using dynamic routing, this setting has no practical effect and can remain at its default.

Multicast

Multicast is a method of sending one stream of data to multiple specific recipients simultaneously, rather than sending a separate copy to each device (unicast) or to every device on the network (broadcast). Multicast is used by technologies like IPTV, streaming media, and some local discovery protocols.

When Multicast is enabled, the router is allowed to forward multicast traffic between its interfaces. When disabled, multicast packets are not routed. For most home users, leaving multicast enabled is harmless. If you use IPTV or other multicast-based services and experience issues, ensure this is enabled.

IGMP Snoop (IGMP Snooping – IPv4)

IGMP (Internet Group Management Protocol) is the protocol hosts and routers use to manage IPv4 multicast group membership. Without snooping, a network switch or bridge floods all multicast traffic to every port, which wastes bandwidth.

IGMP Snooping solves this by letting the router or switch “listen in” on IGMP messages exchanged between hosts and multicast routers. It builds a table that maps multicast groups to the specific ports where interested devices are connected. Multicast traffic is then forwarded only to those ports, not to every port.

· Disabled: All multicast traffic is flooded to all LAN ports.
· Enabled: Multicast traffic is forwarded only to ports with subscribed devices. This is the recommended setting if you use multicast applications like IPTV, as it significantly reduces unnecessary traffic.

MLD Snoop (MLD Snooping – IPv6)

MLD (Multicast Listener Discovery) is the IPv6 equivalent of IGMP. It performs the same function for IPv6 multicast: managing group membership and enabling intelligent forwarding.

MLD Snooping works exactly like IGMP snooping but for IPv6 multicast groups. It listens to MLD messages and restricts IPv6 multicast flooding to only the ports that need it.

· Disabled: IPv6 multicast is flooded to all ports.
· Enabled: IPv6 multicast is forwarded only to interested ports.

IGMP and MLD snooping operate independently. Enabling IGMP snooping does not affect IPv6 multicast handling, and vice versa.

---

2. DHCP

DHCP (Dynamic Host Configuration Protocol) is the service that automatically assigns IP addresses and related network settings (subnet mask, default gateway, DNS servers) to devices on your LAN. Without DHCP, every device would need to be manually configured with a static IP address.

DHCP Mode

Your router offers three modes:

· Disabled: The router does not act as a DHCP server. Devices must be configured with static IP addresses, or another DHCP server on the network must handle addressing. This is used in advanced setups where a dedicated server manages DHCP.
· Enabled: The router acts as the DHCP server and automatically assigns IP addresses from a defined pool. This is the standard setting for almost all home networks.
· Relay: The router does not assign addresses itself. Instead, it forwards DHCP requests from clients to a remote DHCP server located on a different network segment. This is used in larger, centrally managed networks where a single DHCP server serves multiple subnets. A DHCP relay is required only when the client and the DHCP server are on different network segments.

---

DHCP Server Settings

These settings apply only when DHCP is set to Enabled.

Starting IP Address

This is the first address in the DHCP pool that the router can assign to devices. It should be within the same subnet as the router’s LAN IP. For example, if the router is 192.168.1.1 and the subnet mask is 255.255.255.0, a common starting address is 192.168.1.100. Addresses below this (e.g., .2 through .99) are then effectively reserved for devices with static IPs or manual configurations.

IP Pool Count

This defines how many addresses are available in the DHCP pool, starting from the Starting IP Address. For example, with a start of 192.168.1.100 and a count of 100, the pool covers 192.168.1.100 through 192.168.1.199. The pool size should be large enough to accommodate all devices that will connect simultaneously, with some headroom for guests.

Lease Time

A lease is the period for which a DHCP client is allowed to use an assigned IP address. The unit is seconds.

· Default behavior: A value of 0 typically means the router uses its built-in default, which on your page is stated as 259200 seconds (3 days) .
· How renewal works: The client will attempt to renew the lease when half of the lease duration has elapsed. If it cannot renew, it may try again later or eventually let the lease expire.
· Choosing a lease time:
  · Home networks (stable devices): Longer leases (e.g., 1–7 days or even the default 3 days) reduce DHCP traffic and are suitable for a fixed set of devices that are usually online.
  · Networks with many transient devices (guest Wi-Fi, public hotspots): Shorter leases (e.g., 1–8 hours) help quickly reclaim addresses from devices that have left, preventing pool exhaustion.
  · A common balanced recommendation for a home network is 24 hours (86400 seconds) , while others suggest 48 hours (172800 seconds) so that renewal happens roughly once a day.

Physical Ports

This setting allows you to select which LAN Ethernet ports the DHCP server applies to. Your router lists ports 1, 2, 3, 4. If all ports are selected (the typical case), any device plugged into any LAN port can obtain an IP address via DHCP. You might deselect a port if you want devices on that port to use only static addressing or to be isolated from the DHCP service.

---

3. DHCP Table

The DHCP table (also called the client list or lease table) shows the devices that the router knows about and the IP addresses associated with them.

Columns Explained

· Hostname: The device’s reported name (e.g., Redmi-12, Galaxy-A10s). A blank hostname means the device did not send a hostname when requesting an address. This is common and usually not a problem.
· IP Address: The LAN IP address assigned to or associated with the device.
· MAC Address: The device’s hardware address. Many modern phones and laptops use randomized (private) MAC addresses for privacy, which is why some MAC addresses may look unusual or appear to change.
· Status:
  · Static: The IP address is reserved for that specific MAC address. The device will always receive the same IP, and the entry typically does not expire. This is also called a DHCP reservation or static DHCP assignment.
  · Auto: The IP address was dynamically assigned by DHCP from the pool. It has a lease and can change later if the lease expires and the device reconnects.
· Expire Time:
  · For Static entries: Usually N/A (not applicable), because there is no lease expiry.
  · For Auto entries: Shows the remaining time on the current lease (e.g., 2days, 23:32:19). When this time runs out, the device must renew or may receive a different address.

Static vs. Auto: Which to Use?

· Use a Static reservation for devices that need a predictable, unchanging IP address—for example, a network printer, a server, a NAS, or a device you access remotely. A DHCP reservation is often preferred over manually configuring a static IP on the device itself, because it centralizes management and avoids IP conflicts.
· Use Auto (dynamic) for general client devices like phones, tablets, and laptops. This is the default and requires no manual tracking.

Note on duplicate MAC addresses: If you see the same MAC address listed under two different IPs (as in your table with 66:F6:4A:FE:14:37 appearing twice), this can happen due to MAC randomization, a stale lease that hasn’t been cleaned up, or a device that reconnected before its old lease expired.

---

4. DNS

DNS (Domain Name System) translates human-readable domain names (e.g., example.com) into IP addresses that computers use to route traffic.

DNS Relay

When DNS Relay is enabled, the router acts as a DNS proxy for your LAN devices:

· The router assigns its own LAN IP address to DHCP clients as their DNS server.
· When a client needs to resolve a name, it asks the router. The router then forwards the query to the upstream DNS servers (configured below or learned from the ISP) and returns the answer to the client.
· Advantage: You can change the upstream DNS servers in one place (the router) without reconfiguring every device.

When DNS Relay is disabled, DHCP clients receive the actual upstream DNS server IP addresses (e.g., your ISP’s DNS servers, or the public DNS servers you entered) and query them directly, bypassing the router for DNS resolution.

Both approaches work. DNS Relay is convenient for centralized management. Some users prefer to disable it and let clients use public DNS directly for potentially lower latency or to avoid router-side DNS handling limitations.

Primary DNS Server

The main DNS server the router (or your clients) will use for resolution. Common public choices include:

· Cloudflare: 1.1.1.1 (and 1.0.0.1)
· Google: 8.8.8.8 (and 8.8.4.4)
· Quad9: 9.9.9.9

If this field is blank, the router will typically use the DNS servers automatically provided by your ISP via the WAN connection.

Secondary DNS Server

A backup DNS server used if the primary server fails or is unreachable. It is good practice to set a secondary server from a different provider for redundancy.

---

5. Radvd (Router Advertisement Daemon)

Radvd is the Router Advertisement Daemon used for IPv6. It is a key component of SLAAC (Stateless Address Autoconfiguration), the primary method by which IPv6 devices automatically configure their own addresses.

Radvd Enable

· Disabled: The router does not send IPv6 Router Advertisement (RA) messages. IPv6 devices on the LAN will not be able to use SLAAC to automatically configure their addresses and default route.
· Enabled: The router periodically sends RA messages (and responds to Router Solicitations from devices). These messages contain:
  · Network prefix information (e.g., 2001:db8:1::/64), which hosts use to generate their own IPv6 address.
  · Default router information, so hosts know how to reach the internet.
  · Other flags that can instruct hosts to use DHCPv6 for additional configuration.

SLAAC allows a host to form a complete IPv6 address by combining the advertised prefix with an interface identifier derived from its MAC address (or a random value). Radvd is the service that makes this possible. Most home networks that use IPv6 rely on Radvd + SLAAC for basic address configuration. If your ISP does not provide IPv6, enabling Radvd has no effect.

---

6. DHCPv6

DHCPv6 is the IPv6 version of DHCP. It can provide IPv6 addresses, prefixes, and other configuration parameters (such as DNS server addresses) to IPv6 hosts. IPv6 supports multiple address-configuration methods, and DHCPv6 is one of them.

DHCPv6 Server

· Disabled: The router does not act as a DHCPv6 server. IPv6 hosts will rely solely on SLAAC (via Radvd) for address configuration and may not receive additional parameters like DNS servers through DHCPv6.
· Enabled: The router acts as a DHCPv6 server and can assign IPv6 addresses and/or provide configuration information to requesting clients.

DHCPv6 Modes (Stateful vs. Stateless)

DHCPv6 can operate in two main modes, often controlled by flags in the Router Advertisement:

· Stateless DHCPv6: Hosts use SLAAC to generate their own IPv6 addresses from the RA prefix, but they use DHCPv6 only to obtain other configuration parameters (e.g., DNS server addresses, domain names). This is common when you want SLAAC for addressing but centralized DNS configuration.
· Stateful DHCPv6: Hosts obtain both their IPv6 address and other parameters directly from the DHCPv6 server. This provides tighter central control and tracking of addresses, similar to DHCP in IPv4.

In many home networks, Radvd (SLAAC) alone is sufficient for basic IPv6 connectivity. DHCPv6 is enabled when the ISP or network design requires stateful addressing or when you want to deliver specific DNS or other options to IPv6 clients. If IPv6 is not used on your network, both Radvd and DHCPv6 can be left disabled.

---

Summary: Recommended Settings for a Typical Home Network

Setting Recommendation Notes
Router IP 192.168.1.1 (or similar) Keep default unless conflict.
Subnet Mask 255.255.255.0 (/24) Standard for home.
Dynamic Route Disabled Only needed for multi-router setups.
Direction Default/None Irrelevant if dynamic routing is off.
Multicast Enabled Safe for home; needed for IPTV.
IGMP Snoop Enabled (if using IPTV/multicast) Reduces multicast flooding.
MLD Snoop Enabled (if using IPv6 multicast) IPv6 equivalent of IGMP snooping.
DHCP Mode Enabled Standard for automatic addressing.
Starting IP 192.168.1.100 (example) Leaves lower addresses for static use.
Pool Count 50–100 Enough for typical device counts.
Lease Time 86400 (24 hours) or default Longer for stable home; shorter for guest-heavy networks.
Physical Ports All selected DHCP on all LAN ports.
DNS Relay Enabled (convenience) or Disabled (direct DNS) Both valid; relay centralizes DNS changes.
Primary/Secondary DNS Set reliable public DNS if ISP DNS is slow/unreliable e.g., 1.1.1.1 / 8.8.8.8.
Radvd Enabled if using IPv6 Needed for SLAAC.
DHCPv6 Enabled only if required by ISP/network design Often optional; SLAAC may suffice.

---

Key Interdependencies to Remember

· DHCP pool must be inside the router’s subnet. The Starting IP and Pool Count define a range that must fall within the network defined by the Router IP and Subnet Mask.
· IGMP Snooping and MLD Snooping are independent. One handles IPv4 multicast, the other IPv6 multicast. Enabling one does not affect the other.
· DHCP Relay is mutually exclusive with acting as a DHCP server. If you set DHCP to Relay, the router will not assign addresses from its own pool; it will forward requests to a remote server.
· Radvd and DHCPv6 can work together. Radvd (SLAAC) can provide addresses, while DHCPv6 can provide additional configuration (stateless mode) or both addresses and configuration (stateful mode).
· DNS Relay determines what DNS address clients receive. With relay enabled, clients get the router’s IP as their DNS server. With relay disabled, clients get the upstream DNS server IPs directly.

This guide should serve as a solid reference for understanding and configuring the LAN-side services on your router.
