---
title: Local DNS and intranet hosting - Index
---

# Local DNS and intranet hosting

Serve a website to a local network under a readable name such as `portal.internal` instead of an IP address, and keep normal internet access working for everyone on the network.

[Networking index](../README.md)

## What the setup is made of

Three parts must agree:

| Part | Job | Listens on |
| --- | --- | --- |
| Local DNS server | Answers your own names and forwards everything else upstream | UDP/TCP 53 |
| Web server | Sends the pages over HTTP or HTTPS | TCP 80 and/or 443 |
| Router DHCP | Hands every client the DNS server address, so nobody configures 100 devices by hand | UDP 67/68 |

```text
client ──(1) DHCP: "your DNS is 192.0.2.10"── router
   │
   ├──(2) DNS "portal.internal?" ──> 192.0.2.10:53   -> answer 192.0.2.10
   │                                   └─ other names -> forward to upstream
   └──(3) HTTP GET Host: portal.internal -> 192.0.2.10:80 -> page
```

A device only uses your name server if the network tells it to. Changing the router's DHCP DNS setting is the step that makes the whole thing work for other people's phones.

## Guides

| Guide | Use it when |
| --- | --- |
| [Domain names, records and client settings](local-domain-names-and-client-config.md) | You are choosing the name, planning the zone, or a device still ignores your server. |
| [DNS server setup](dns-server-setup.md) | You are building the resolver: `dnsmasq` on Linux, Technitium on Windows, and what to check afterwards. |
| [Intranet web hosting](intranet-web-hosting.md) | You have name resolution and need to serve pages, with or without TLS, from Caddy or Nginx. |
| [Failover, security and capacity](dns-failover-security-and-capacity.md) | You need the site to survive shutting the host down, or you are sizing the network and locking it down. |
| [Android hosts file](android-hosts-file.md) | You need a name override on one phone or tablet, without touching the network's DNS. |

Start with the name, then the resolver, then the web server. Each guide assumes the previous step works.

## Rules that prevent most failures

- **Never put a public resolver in the second DNS field.** Clients may ask it first, get `NXDOMAIN` for your private name, and cache that failure. See [the failover matrix](dns-failover-security-and-capacity.md#why-a-public-second-resolver-breaks-private-names).
- **Never forward port 53, 80 or 443 from the internet to this host.** An open resolver on a home connection gets abused for amplification attacks within hours. See [open resolvers](dns-failover-security-and-capacity.md#do-not-run-an-open-resolver).
- **Reserve the host address in DHCP.** If the server's own IP changes, every client's DNS pointer breaks.
- **Prefer `.internal` or `.home.arpa`** over `.local` (multicast DNS conflict) and never use `.dev` or `.app` (browsers force HTTPS). See [choosing the name](local-domain-names-and-client-config.md#choose-the-name).
- **Wire the server to the router.** A wireless host makes every request cross the air twice and halves the throughput for everyone.
- **Test from a phone**, not only from the server. A firewall or a router client-isolation setting is invisible on the server itself.

Sources and checks: distilled in January 2027 from an external draft guide, rewritten and corrected against the `dnsmasq` manual, RFC 8375, the ICANN `.internal` resolution of 29 July 2024 and current Technitium documentation. Source-only review: no DNS or web server was built or measured for this guide, so treat the commands as untested here and confirm on your own network.
