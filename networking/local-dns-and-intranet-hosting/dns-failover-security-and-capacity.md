# DNS failover, security and capacity

Make the intranet survive the host being switched off, keep the resolver off the internet, and size the network for a room full of people.

[Local DNS and intranet hosting](README.md)

- [Why a public second resolver breaks private names](#why-a-public-second-resolver-breaks-private-names)
- [Available choices for a second resolver](#available-choices-for-a-second-resolver)
- [Keep two servers consistent](#keep-two-servers-consistent)
- [Do not run an open resolver](#do-not-run-an-open-resolver)
- [Router isolation](#router-isolation)
- [Capacity planning](#capacity-planning)
- [Operational runbook](#operational-runbook)

## Why a public second resolver breaks private names

Clients treat the DNS list as *equivalent servers*, not as a primary with a standby. The protocol has no failover priority: a client may ask both at once and take the first answer, or shift to whichever looked faster.

That matters because `NXDOMAIN` is an authoritative negative answer. When a client asks `8.8.8.8` for `portal.internal`:

1. The public resolver has no such zone and answers `NXDOMAIN`.
2. The client believes it, because the answer is valid, not a timeout.
3. Your server is never asked.
4. The failure is cached for the record's negative TTL, so refreshing does not help.

Some clients add stickiness on top: Windows keeps using a resolver that answered and, after demoting another, waits before retrying it. The practical result is users locked out of the intranet for minutes after a brief hiccup on the local server.

| Second DNS field | Host on | Host off | Verdict |
| --- | --- | --- | --- |
| Blank (or the same address repeated) | Everything works | Total DNS outage until the host returns | Fine when the host stays on |
| A second local resolver that knows the zone | Works | Works; internet continues | **Best** |
| A public resolver | Intermittent `NXDOMAIN` failures | Internet continues, intranet name fails | Only with a documented IP fallback |

If a router form insists on two entries, repeat the local address or enter the second local resolver. Never fill it with `8.8.8.8`.

## Available choices for a second resolver

| Device | Setup | Limits |
| --- | --- | --- |
| Second PC or laptop | Same `dnsmasq` or Technitium configuration, reserved address | Power draw, and it must also stay awake |
| Raspberry Pi or mini PC | A 3–5 W always-on resolver, same configuration | Needs a spare device and an SD card that tolerates writes |
| Old Android phone in Termux | `dnsmasq` inside Termux, static reservation in the router | Unrooted Android cannot bind port 53, so it needs a rooted device or a DNS app that provides the service. Battery swelling risk if permanently charging |
| Router with static DNS entries | Add the one or two names there | Slot limits, no logging, often no subdomain support |
| Public resolver | Internet keeps working when your host is off | The intranet name fails. Accept it only with an IP-address fallback |

Keep the second resolver's configuration in the same file layout as the first so the two can be compared with `diff`. A resolver that answers from a stale copy of the zone is a new class of bug: one user sees the old intranet server and another sees the new one.

If the site is only for people in one building and the host is a desktop, the cheapest reliable answer is often "the host stays on during working hours, and there is no second resolver". Write that down, along with the fallback IP address, instead of leaving it implicit.

## Keep two servers consistent

- Same zone records, same order, same TTLs.
- One place for the source of truth if you can afford it: a single `intranet.conf` copied to both, or BIND primary/secondary with zone transfer.
- After a change, query both: `dig @192.0.2.10 portal.internal +short` and `dig @192.0.2.11 portal.internal +short`.
- Record which server is which in the runbook. Two identical machines with no labels is how a "temporary" change becomes permanent.

## Do not run an open resolver

An open resolver answers recursive queries from anywhere. Bots find one within hours and use it to flood a victim with DNS responses, with your upload bandwidth as the amplifier.

Checks:

1. **From outside the network**, ask your own public address: `dig @YOUR.PUBLIC.IP example.com`. A timeout is correct. An answer means it is open.
2. **Router NAT table:** no entry forwarding 53 to the resolver, and the DMZ host is empty.
3. **Bind to the LAN address only** (`listen-address` in `dnsmasq`, local end points in Technitium).
4. **Firewall rules scoped** to the LAN subnet.
5. **Recursion restricted** to the LAN if the software offers the setting; Technitium and Unbound both can.

Other habits:

- Change any default console password before the console is reachable from the network (Technitium opens on `5380`).
- Keep the resolver and the web server updated; see [unattended upgrades](../../systems/linux/unattended-upgrades-operations.md) for the automated path and its pitfalls.
- Query logs contain the browsing history of everyone on the network. If you enable `log-queries`, say so, keep the retention short, and rotate the file. See [logging and monitoring](../../operations/server-administration/logging-and-monitoring-basics.md).

## Router isolation

Client isolation (also called AP isolation, wireless isolation or guest network isolation) blocks devices on the same wireless network from reaching each other. On such a network the router itself can reach your server while no phone can, which looks exactly like a firewall fault.

- Disable isolation on the SSID that staff use.
- Leave it **on** for a guest SSID, and do not publish intranet services there.
- On mesh systems, check per-SSID settings and any "guest network" toggle that spans the whole mesh.
- Some access points also isolate wired from wireless clients; test one of each.

## Capacity planning

For a few hundred occasional users, serving static pages is not a problem. The bottlenecks are the wireless air, the DHCP pool, and the host's own link.

| Resource | Load from 100 occasional users | Watch out for |
| --- | --- | --- |
| CPU and RAM | Well under 5 % of one core for static pages | A dynamic application is a different question; measure it |
| Host network link | A few Mbit/s of bursts | **Wire the host.** A wireless host sends every packet over the air twice |
| Wireless air time | 100 associations is a lot for one 2.4 GHz access point | Keep pages small, prefer 5 GHz, add access points rather than power |
| DHCP pool | One lease per device, not per person | Size the pool above head count; phones plus laptops double it |
| Lease time | 1–2 hours on a busy shared network | A 3-day lease strands addresses after visitors leave |
| Disk | Logs, and any uploads | Cap the journal and the query log |

Practical sizing for a `/24` (`192.0.2.0/24`, 254 usable addresses):

- Reserve `192.0.2.2`–`192.0.2.49` for infrastructure: router, resolver(s), printers, access points.
- Give DHCP a pool of 150–180 addresses, for example `192.0.2.50`–`192.0.2.229`.
- Keep the resolver's reservation inside the static zone, not at the edge of the pool, so a pool change cannot collide with it.
- Leave the top of the range free for temporary static devices.

Web-side habits that buy the most: compress text, cache static assets, keep images small, and do not autoplay video. A 500 KB page opened by 50 people at once is 25 MB over the air; a 5 MB page is 250 MB.

## Operational runbook

Write these down and keep them with the machine. A runbook that only exists in someone's memory is how a network ends up unusable after that person leaves.

**Daily or weekly**

```bash
systemctl status dnsmasq --no-pager
systemctl status caddy nginx --no-pager
dig @192.0.2.10 portal.internal +short
curl -sI http://portal.internal/ | head -n 1
df -h / /var
```

Also check the router's DHCP client list at peak time: a pool that is nearly full is the next outage.

**When the only resolver must go down**

1. Note that everyone loses DNS, not only the intranet. Say so before you do it.
2. Either switch the router's DNS setting back to the ISP's servers (intranet name stops working, internet continues), or accept the outage.
3. Do the work, restore the resolver, then switch the router's DNS back.
4. Tell users to reconnect Wi-Fi if a device is still stuck on the old resolver.

With a second local resolver, none of this is needed: shut the primary down and the second answers both kinds of query.

**Backups**

Keep a copy of the resolver configuration, the web server configuration, the site files, and the DHCP reservation table. Configuration only: do not back up query logs full of browsing history. A one-page restore note is worth more than a perfect backup nobody can apply.

Sources and checks: distilled in January 2027 from an external draft guide, corrected against RFC 2132 (DHCP option 6), documented client resolver behaviour, and resolver hardening guidance. Source-only review: the capacity figures are the draft's engineering estimates and are not measurements taken here; test with your own access points before promising a number of simultaneous users.
