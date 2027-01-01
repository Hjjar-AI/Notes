# Local domain names, records and client settings

Decide the name before installing anything: renaming later means touching the zone, the web server configuration and every bookmark.

[Local DNS and intranet hosting](README.md)

- [Choose the name](#choose-the-name)
- [Plan the zone](#plan-the-zone)
- [What DHCP hands to clients](#what-dhcp-hands-to-clients)
- [How clients behave](#how-clients-behave)
- [Check a client](#check-a-client)
- [Troubleshooting table](#troubleshooting-table)

## Choose the name

| Name ending | Verdict | Why |
| --- | --- | --- |
| `.internal` | **Best default** | Reserved by the ICANN board on 29 July 2024 for private use; it will never be delegated in the public root, so a future top-level domain cannot collide with it. |
| `home.arpa` | **Best for home networks** | Reserved by [RFC 8375](https://datatracker.ietf.org/doc/html/rfc8375); resolvers are expected not to leak these queries. Longer to type. |
| A domain you own, with a private subdomain | **Best when you already have one** | `intranet.example.com` resolves publicly to a private address, or only inside over a VPN. You control the delegation and can get a real TLS certificate. |
| `.lan` | Tolerated | Widely used and undelegated today, but not reserved. A future delegation would break every client at once. |
| `.local` | Avoid | [RFC 6762](https://datatracker.ietf.org/doc/html/rfc6762) gives it to multicast DNS. Apple devices, and Linux with Avahi, may answer from the local link instead of asking your server. |
| `.test`, `.example`, `.invalid` | For labs only | Reserved for documentation and testing. Fine for a rehearsal, misleading on a live network. |
| `.dev`, `.app`, `.page` | Never | Hard-coded into the browsers' HSTS preload list: plain HTTP is upgraded to HTTPS and a certificate warning cannot be clicked through. |
| Any unregistered public ending | Never | Split-horizon confusion, and someone may register it later. |

Use one label under the reserved ending, for example `portal.internal`, and put extra services under it as `files.portal.internal`. Avoid single-word names (`portal`) on their own: browsers often treat them as a search query.

## Plan the zone

Keep the zone short and let the DNS server own it. A typical small network needs four records.

| Record | Purpose | Example |
| --- | --- | --- |
| `A` at the zone root | The name people type | `portal.internal → 192.0.2.10` |
| `A` for `www` (or a `CNAME`) | Makes the obvious variant work | `www.portal.internal → 192.0.2.10` |
| `A` per service subdomain | Separate apps by name rather than by port | `files.portal.internal → 192.0.2.10` |
| `PTR` (optional) | Reverse lookup, so logs and tools show names | `192.0.2.10 → portal.internal` |

Rules:

- One `A` record per host. Do not mix `CNAME` with other records at the same name; a `CNAME` cannot coexist with an `A` at the zone root.
- Keep the TTL low (60–300 seconds) while you are still changing things, then raise it.
- The zone exists only on your server. Nothing is delegated, so there is no propagation delay and no registrar involved.
- If two DNS servers serve the zone for redundancy, give them the same records. Two servers with different answers is worse than one server.

## What DHCP hands to clients

| Setting | Value | Effect if wrong |
| --- | --- | --- |
| DNS server (DHCP option 6) | The local resolver's reserved address. Leave the second field blank or repeat the same address. | A public second resolver breaks private names. |
| Search domain (option 15) | `internal` (optional) | Without it, typing `portal` alone fails. With it, `portal` resolves as `portal.internal`. |
| IP reservation for the server | MAC address bound to a fixed address | A new lease breaks every client's DNS pointer. |
| Lease time | 1–2 hours on a busy shared network | A 3-day lease holds addresses after visitors leave, and the pool runs dry. |
| Address pool | Large enough for devices, not visitors | Pool exhaustion looks like "cannot connect to this network". |

After changing the router's DNS setting, a device keeps its old resolver until it reconnects or half its lease expires. Tell people to switch Wi-Fi off and on, or use a lease time of an hour so it corrects itself.

## How clients behave

**Several resolvers are a race, not a queue.** Clients do not treat the second DNS address as a standby. Android, iOS, macOS and `systemd-resolved` send queries to whichever server they consider fastest, sometimes to both. The protocol has no notion of "primary" and "secondary"; see [the failover matrix](dns-failover-security-and-capacity.md#why-a-public-second-resolver-breaks-private-names).

**Typing a bare name.** On first visit, a browser may search the web for `portal.internal` instead of opening it. Tell people to type `http://portal.internal` once, with the scheme. After that the browser remembers it as a URL.

**Encrypted DNS bypasses your server.** Android's Private DNS, iOS with a third-party resolver, and browser DNS-over-HTTPS send queries straight to a public resolver over port 853 or 443. Your zone then never sees them. Options:

- Ask users to set Private DNS to Automatic while on this network.
- Give out the IP address as a documented fallback (`http://192.0.2.10`).
- If the network is yours to control, block outbound 853 and known DoH endpoints at the router. This is a policy decision: it also removes a privacy feature, so say so first.

**`hosts` files do not scale.** An entry works on one machine and creates "works only on this laptop" problems. Use them for testing a new name before it exists in the zone, then remove the entry. See [DNS basics: local overrides](../dns-basics-and-troubleshooting.md#local-overrides).

## Check a client

Run these on a client device, not on the server.

| Platform | Which resolver am I using? | Does the name resolve? | Flush the cache |
| --- | --- | --- | --- |
| Linux (systemd-resolved) | `resolvectl status` | `resolvectl query portal.internal` | `sudo resolvectl flush-caches` |
| Linux (no resolved) | `cat /etc/resolv.conf` | `dig portal.internal` | restart the resolver service |
| Windows | `ipconfig /all` | `nslookup portal.internal` | `ipconfig /flushdns` |
| macOS | `scutil --dns` | `dig portal.internal` | `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` |
| Android / iOS | Wi-Fi settings → network details | open `http://portal.internal` | toggle Airplane mode, or reconnect Wi-Fi |

Ask the server directly to separate "the zone is wrong" from "the client is not using the server":

```bash
dig @192.0.2.10 portal.internal +short
```

If that answers correctly but the client fails, the fault is in DHCP, the client's resolver, or an encrypted-DNS bypass.

## Troubleshooting table

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Name opens on the server, times out elsewhere | Server firewall, or Windows network profile set to Public | Allow 53 and 80 from the subnet only; set the profile to Private. See [DNS server setup](dns-server-setup.md#windows-with-technitium). |
| Some phones work, others do not | They connected before the DHCP change | Reconnect Wi-Fi; shorten the lease. |
| `NXDOMAIN` from your own server | Record missing, wrong zone, or a typo with a trailing dot | `dig @192.0.2.10 name.internal` and inspect the zone. |
| `HTTP` works, `HTTPS` gives a certificate error | Browser upgraded the scheme, or a `.dev`/`.app` name | Use `.internal`, and see [TLS on a LAN](intranet-web-hosting.md#tls-on-a-lan). |
| Works over Ethernet, not over Wi-Fi | Router client isolation, or a guest network | Disable AP isolation for that SSID. See [isolation](dns-failover-security-and-capacity.md#router-isolation). |
| Everyone loses the internet after a reboot of the host | The host was the only resolver and is off | [Run a second resolver](dns-failover-security-and-capacity.md#available-choices-for-a-second-resolver). |

Sources and checks: distilled in January 2027 from an external draft guide and corrected against RFC 8375, RFC 6762, the ICANN resolution reserving `.internal`, and browser HSTS preload behaviour. Source-only review: no client devices were tested here; the diagnostic commands are the documented ones for each platform.
