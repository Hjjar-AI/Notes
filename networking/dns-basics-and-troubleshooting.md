# DNS basics and troubleshooting

- [How a lookup works](#how-a-lookup-works)
- [Record types](#record-types)
- [Query tools](#query-tools)
- [Local overrides](#local-overrides)
- [Caches and TTL](#caches-and-ttl)
- [Common failures](#common-failures)
- [Moving a site safely](#moving-a-site-safely)

DNS turns names into addresses and other data. Many "network is down" reports are DNS failures, so separate the two early. See the [network troubleshooting toolkit](network-troubleshooting-toolkit.md) for the surrounding method.

## How a lookup works

1. The application asks the operating system's **stub resolver**.
2. The system checks local sources first: its cache, then the `hosts` file.
3. It forwards the question to a configured **recursive resolver** (your router, your ISP or a public service).
4. The recursive resolver asks the **root servers**, then the top-level domain servers, then the domain's **authoritative** servers, and caches the answer for its **TTL**.

Changing a record at the authoritative server does not change what clients see until each cache expires.

## Record types

| Type | Holds | Example use |
| --- | --- | --- |
| `A` | IPv4 address | `example.com → 192.0.2.10` |
| `AAAA` | IPv6 address | See [6RD and IPv6](routing-and-addressing/6rd-and-ipv6.md) |
| `CNAME` | Alias to another name | `www → example.com`. Not allowed at the zone apex alongside other records. |
| `MX` | Mail server and priority | Email delivery |
| `TXT` | Free text | SPF, domain verification, DKIM |
| `NS` | Authoritative name servers | Delegation |
| `PTR` | Name for an IP (reverse lookup) | Mail reputation, logs |
| `SRV` | Host and port for a service | Some chat and directory services |
| `CAA` | Which CAs may issue certificates | Certificate control |

## Query tools

```bash
dig example.com                     # full answer
dig +short A example.com            # just the addresses
dig AAAA example.com
dig MX example.com
dig TXT example.com
dig NS example.com
dig -x 192.0.2.10                   # reverse lookup
dig example.com @1.1.1.1            # ask a specific resolver
dig +trace example.com              # follow delegation from the root
```

Windows:

```powershell
nslookup example.com
nslookup -type=MX example.com 1.1.1.1
Resolve-DnsName example.com -Type TXT
```

Compare your configured resolver with a public one. If they disagree, the difference is in caching, filtering or split DNS rather than in the authoritative data.

On systems that use systemd-resolved:

```bash
resolvectl status                   # resolvers per interface
resolvectl query example.com
sudo resolvectl flush-caches
```

## Local overrides

The `hosts` file maps names to addresses before any DNS query is made.

Private names that a whole network must use belong in a resolver, not in individual `hosts` files. See [local DNS and intranet hosting](local-dns-and-intranet-hosting/README.md) for the naming rules (`.internal`, `home.arpa`), the records, and the single mistake that breaks them: a public resolver in the second DHCP field.

| System | File |
| --- | --- |
| Linux and macOS | `/etc/hosts` |
| Windows | `C:\Windows\System32\drivers\etc\hosts` |
| Android | See [Android hosts file](local-dns-and-intranet-hosting/android-hosts-file.md) |

```text
192.0.2.10   app.test
```

Use it for development and for testing a new [virtual host](virtual-hosts.md). Remember it exists: a forgotten entry causes confusing "works on this machine only" problems. Use the `.test` or `.example` top-level names for local names, because they are reserved and never resolve publicly. Avoid `.local`, which is used by multicast DNS.

## Caches and TTL

| Layer | How to flush |
| --- | --- |
| Windows | `ipconfig /flushdns` |
| systemd-resolved | `sudo resolvectl flush-caches` |
| Browser | Browser internals page for DNS, or restart the browser |
| Router or recursive resolver | Restart the service or wait for the TTL |

Before a planned change, lower the record's TTL (for example to 300 seconds) at least one old TTL period in advance. After the change is confirmed, raise it again.

## Common failures

| Symptom | Cause | Next step |
| --- | --- | --- |
| `NXDOMAIN` | Name does not exist, or typo | Check the record at the authoritative server |
| `SERVFAIL` | Resolver could not get a valid answer, often a DNSSEC or authoritative server fault | `dig +trace`, try another resolver |
| Timeout | Resolver unreachable or port 53 blocked | `dig @1.1.1.1 example.com`; firewall rules |
| Old address returned | Cached until TTL ends | Flush local caches; wait |
| Different answers on LAN and outside | Split-horizon DNS or router override | Compare resolvers |
| Works with IP, fails with name only for one app | App has its own resolver or DNS-over-HTTPS | Check the app's network settings |
| Mail rejected or marked as spam | Missing or wrong `MX`, SPF `TXT`, or `PTR` | Query each record |
| `ERR_NAME_NOT_RESOLVED` after restoring the network | Stale negative cache | Flush caches |

A router's DNS settings are often controlled from its web interface; see [LAN setup and DHCP](home-routers/lan-setup-and-dhcp.md). Routers that provision devices through remote management are described in [CWMP and TR-069](home-routers/cwmp-and-tr-069.md).

## Moving a site safely

1. Lower the TTL several hours or days ahead.
2. Bring the new server up and test it directly: `curl --resolve example.com:443:NEW_IP https://example.com/`.
3. Confirm the certificate covers the name. See [Self-signed certificates](../backend/security/self-signed-certificates.md) for local testing and [Nginx HTTPS configuration](../operations/nginx/nginx-essentials.md#https).
4. Change the record.
5. Watch both servers' logs until traffic has moved, then retire the old one.

[Networking index](README.md)
