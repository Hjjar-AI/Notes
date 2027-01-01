# DNS server setup

Build the resolver that answers your own names and forwards everything else. Two worked setups: `dnsmasq` on Linux and Technitium on Windows. Pick one host; do not run two resolvers on the same address by accident.

[Local DNS and intranet hosting](README.md)

- [Before you install](#before-you-install)
- [Linux with dnsmasq](#linux-with-dnsmasq)
- [Windows with Technitium](#windows-with-technitium)
- [Other options](#other-options)
- [Verify from another device](#verify-from-another-device)
- [Keep it private](#keep-it-private)

## Before you install

1. **Reserve the address.** Bind the server's MAC address to a fixed IP in the router's DHCP table. Every client will point at that address.
2. **Keep it awake.** Disable sleep and, on a laptop, closing-the-lid suspend. If the resolver sleeps, the whole network loses DNS.
3. **Use a cable.** An Ethernet connection is more reliable and leaves the wireless bandwidth for clients.
4. **Know what already owns port 53.** On a Linux desktop, `systemd-resolved` holds `127.0.0.53:53`, so `dnsmasq` fails to start with "address already in use".

```bash
sudo ss -lntup | grep ':53 '
```

## Linux with dnsmasq

`dnsmasq` is small, packaged everywhere, and a single file to configure.

### Free port 53

Pick **one** of these two approaches and write down which one you used.

**A. Let both run.** Tell `dnsmasq` to bind only specific interfaces, leaving the loopback stub alone:

```text
listen-address=127.0.0.1,192.0.2.10
bind-interfaces
```

**B. Turn the stub listener off** if the host should use `dnsmasq` for its own lookups too:

```bash
sudo tee /etc/systemd/resolved.conf.d/local-dns.conf > /dev/null <<'EOF'
[Resolve]
DNSStubListener=no
EOF
sudo systemctl restart systemd-resolved
```

With option B, `/etc/resolv.conf` still points at `127.0.0.53`, which is now dead: the host loses DNS until you repoint it. Point it at the real resolver that `systemd-resolved` uses upstream:

```bash
sudo ln -sf /run/systemd/resolve/resolv.conf /etc/resolv.conf
```

NetworkManager rewrites `/etc/resolv.conf` on network changes. If it keeps coming back, configure the connection's DNS in NetworkManager instead of editing the file. A drop-in in `/etc/systemd/resolved.conf.d/` survives package upgrades; editing `/etc/systemd/resolved.conf` also survives but is harder to review.

### Configuration

Put local settings in a new file so the packaged default stays untouched:

```bash
sudo tee /etc/dnsmasq.d/intranet.conf > /dev/null <<'EOF'
# Answer only on loopback and the LAN address, never on a public one.
listen-address=127.0.0.1,192.0.2.10
bind-interfaces

# Ignore /etc/resolv.conf and /etc/hosts; state the upstreams explicitly.
no-resolv
no-hosts
server=1.1.1.1
server=8.8.8.8

# Your own zone. Use your chosen name; see the naming guide.
local=/internal/
address=/portal.internal/192.0.2.10
address=/files.portal.internal/192.0.2.10

# Optional: also serve names from /etc/hosts, and host names from DHCP leases.
# addn-hosts=/etc/dnsmasq.d/hosts.extra

# Do not forward single-label or private reverse lookups upstream.
domain-needed
bogus-priv

# Cache size in entries. 2000 is generous for a small network.
cache-size=2000
log-queries
log-facility=/var/log/dnsmasq.log
EOF
```

| Directive | What it does | Leave it out and… |
| --- | --- | --- |
| `listen-address` + `bind-interfaces` | Binds only the listed addresses | `dnsmasq` tries the wildcard address and loses to `systemd-resolved` |
| `no-resolv` | Uses only `server=` lines | a broken `/etc/resolv.conf` can create a forwarding loop |
| `local=/internal/` | Declares the zone local | a mistyped name leaks to a public resolver, which answers `NXDOMAIN` |
| `address=/name/ip` | Wildcard answer for the name and all subdomains | you must add one record per subdomain |
| `domain-needed`, `bogus-priv` | Blocks pointless upstream queries | single-word names and reverse lookups leak |
| `log-queries` | Records what was asked | you cannot tell which client is misconfigured |

For an exact record instead of a wildcard, use a hosts file with `addn-hosts`, for example a line `192.0.2.10 portal.internal`. The `address=` form answers subdomains too, which is usually what you want for one host running several sites.

### Start and test

```bash
sudo dnsmasq --test
sudo systemctl enable --now dnsmasq
sudo systemctl status dnsmasq --no-pager
dig @192.0.2.10 portal.internal +short      # expect the host address
dig @192.0.2.10 example.com +short          # expect a public answer
```

`dnsmasq --test` reports syntax errors before you restart the service. Use it after every edit; a typo otherwise shows up as a network outage for everyone.

If `dnsmasq` starts but answers nothing, check the listening sockets and the log:

```bash
sudo ss -lntup | grep ':53 '
sudo tail -f /var/log/dnsmasq.log
```

### Optional: DHCP from dnsmasq

If the router's DHCP cannot be pointed at your server, `dnsmasq` can take over DHCP and hand out its own address as DNS. Only one DHCP server may exist on a network, so disable the router's DHCP first, and make sure the server's own lease cannot expire.

```text
dhcp-range=192.0.2.100,192.0.2.200,12h
dhcp-option=option:router,192.0.2.1
dhcp-option=option:dns-server,192.0.2.10
```

That is a bigger change than a DNS server. It is worth it only if the router has no DNS override, which most consumer routers do have.

## Windows with Technitium

Technitium DNS Server is free, open source, and runs as a Windows service with a web console. The same product runs on Linux, macOS and Raspberry Pi.

1. **Install** from the download page or, on Linux, with the vendor install script. The Windows installer registers the service.
2. **Open the console** at `http://localhost:5380`.
3. **Change the default password** immediately. The console auto-logs-in as `admin`/`admin` until you do, and the console is reachable from the network if you bind it that way.
4. **Set upstream resolution.** Either keep full recursion with root hints, or set **Settings → Forwarders** to `1.1.1.1` / `8.8.8.8` (or a DNS-over-HTTPS URL) and save.
5. **Create the zone:** **Zones → Add Zone**, name `internal`, type **Primary Zone**.
6. **Add records:** inside the zone, add an `A` record with name `portal` and the host's address, TTL 300. Add one per service.
7. **Restrict the listening endpoints.** In **Settings → General → DNS Server Local End Points**, bind `127.0.0.1:53` and the LAN address only. Do not bind a public or `0.0.0.0` endpoint.
8. **Open the firewall for the subnet only**, in an elevated PowerShell:

```powershell
New-NetFirewallRule -DisplayName "Intranet DNS UDP 53" -Direction Inbound -Protocol UDP -LocalPort 53 -Action Allow -Profile Private -RemoteAddress 192.0.2.0/24
New-NetFirewallRule -DisplayName "Intranet DNS TCP 53" -Direction Inbound -Protocol TCP -LocalPort 53 -Action Allow -Profile Private -RemoteAddress 192.0.2.0/24
New-NetFirewallRule -DisplayName "Intranet Web 80"  -Direction Inbound -Protocol TCP -LocalPort 80 -Action Allow -Profile Private -RemoteAddress 192.0.2.0/24
```

9. **Set the network profile to Private.** On a Public profile Windows blocks these rules regardless of the rules themselves. Check **Settings → Network & internet → (your network) → Network profile type**.
10. **Disable sleep and adapter power saving.** Power settings: sleep "Never" when plugged in. Device Manager → the network adapter → Power Management → clear "Allow the computer to turn off this device to save power".
11. **Test locally:** `nslookup portal.internal 192.0.2.10` on the console host.

On Windows, "works on the server, not from the phone" is almost always the network profile or a rule scoped to the wrong profile.

## Other options

| Option | Good for | Notes |
| --- | --- | --- |
| `dnsmasq` | Small networks, single file, DHCP in the same daemon | Cannot do DNSSEC validation |
| Unbound | Validating recursive resolver | More strict, no DHCP; pair with a separate DHCP server |
| BIND | Zones, secondary transfer (AXFR), credentials | Heaviest to learn; worth it if you need zone transfers |
| AdGuard Home / Pi-hole | Blocking adverts as well | Usable as the local resolver; per-client blocking is a bonus |
| Router static DNS entries | One or two names, no extra machine | Limited slots, no logging, no subdomains on many models |
| `hosts` files | A single test machine | Does not scale and silently rots |

If you need the second server to receive the zone automatically, use BIND with a hidden primary and `AXFR`, or synchronise the two configuration files with a small script. Copying files by hand is acceptable at this scale but write down that it is manual.

## Verify from another device

Do not stop at the server. From a laptop or phone on the same network:

```bash
dig portal.internal +short          # uses the DHCP-provided resolver
curl -I http://portal.internal/     # after the web server exists
```

| Result | Meaning |
| --- | --- |
| `dig` answers, `curl` fails | Name resolution is fine; the web server or its firewall is the problem. |
| `dig` times out | Client is not using your resolver, or UDP 53 is blocked. Try `dig @192.0.2.10`. |
| `dig @192.0.2.10` answers, plain `dig` fails | DHCP is still handing out the old resolver. Reconnect the client. |
| Everything works on Ethernet, not Wi-Fi | Router client isolation, or the client is on a guest SSID. |

## Keep it private

- **No port forwarding** for 53, 80 or 443. Check the router's NAT/port-forward table and its "DMZ" setting.
- **Bind to the LAN address**, not `0.0.0.0`, so a WAN interface cannot be reached even if a rule is wrong.
- **Scope firewall rules** to the LAN subnet rather than "any".
- **Turn recursion off for anything but the LAN.** A resolver that answers the internet is an amplifier; see [open resolvers](dns-failover-security-and-capacity.md#do-not-run-an-open-resolver).

Sources and checks: distilled in January 2027 from an external draft guide, corrected against the `dnsmasq` manual (`listen-address`, `bind-interfaces`, `local`, `address`, `domain-needed`, `bogus-priv`), the systemd-resolved `DNSStubListener` documentation, and Technitium's current documentation (console on port 5380, default `admin`/`admin` credentials, forwarders, primary zones). Source-only review: no server was installed or run here, so the configuration blocks are syntax-checked but not executed.
