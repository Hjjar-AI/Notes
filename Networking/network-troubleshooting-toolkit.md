# Network troubleshooting toolkit

Work from the bottom of the stack upward. Each step either proves a layer works or tells you where to stop. Do not skip ahead to editing configuration until you know which layer fails.

- [The method](#the-method)
- [Step by step](#step-by-step)
- [Tool reference](#tool-reference)
- [Symptom to cause](#symptom-to-cause)
- [Capturing traffic](#capturing-traffic)

## The method

| Step | Question | A pass looks like |
| --- | --- | --- |
| 1. Link | Is the interface up and connected? | Cable or Wi-Fi associated, interface `UP` |
| 2. Address | Do I have the right IP, mask and gateway? | An address in the expected subnet |
| 3. Gateway | Can I reach the router? | Replies from the gateway address |
| 4. Internet by IP | Can I reach a public address? | Replies from `1.1.1.1` or another reachable address |
| 5. DNS | Does a name resolve? | `dig` or `nslookup` returns an address |
| 6. Port | Does the service accept a connection? | TCP connect succeeds |
| 7. Protocol | Does TLS or HTTP work? | `curl -v` completes a request |

If step 4 passes and step 5 fails, the problem is DNS, not connectivity. See [DNS basics and troubleshooting](dns-basics-and-troubleshooting.md).

## Step by step

### Linux

```bash
ip -br link                       # 1: interface state
ip -br addr                       # 2: addresses
ip route                          # 2-3: default gateway
ping -c 3 "$(ip route | awk '/default/ {print $3; exit}')"   # 3: gateway
ping -c 3 1.1.1.1                 # 4: Internet by IP
dig example.com +short            # 5: DNS
nc -vz example.com 443            # 6: TCP port
curl -v https://example.com -o /dev/null    # 7: TLS and HTTP
```

### Windows

```powershell
Get-NetAdapter
ipconfig /all
ping 192.168.1.1                   # use your gateway from ipconfig
ping 1.1.1.1
Resolve-DnsName example.com
Test-NetConnection example.com -Port 443
curl.exe -v https://example.com -o NUL
```

Some networks block ICMP, so a failed `ping` is not proof of a broken path. Use a TCP test as well.

## Tool reference

| Tool | Use | Example |
| --- | --- | --- |
| `ip` | Interfaces, addresses, routes | `ip -br addr` |
| `ping` | Reachability and latency | `ping -c 4 host` |
| `traceroute` / `tracert` | Where along the path packets stop | `traceroute -n example.com` |
| `mtr` | Continuous trace with loss per hop | `mtr -rwz -c 20 example.com` |
| `dig` / `nslookup` | DNS queries | `dig A example.com @1.1.1.1` |
| `ss` | Listening and established sockets | `sudo ss -tulpn` |
| `nc` (netcat) | Test a TCP or UDP port | `nc -vz host 5432` |
| `curl` | HTTP requests with headers and timing | `curl -I https://example.com` |
| `openssl s_client` | Inspect a TLS certificate | `openssl s_client -connect host:443 -servername host` |
| `tcpdump` | Packet capture | `sudo tcpdump -i eth0 port 443` |
| `arp -a` / `ip neigh` | Local neighbours | `ip neigh` |

Useful `curl` forms:

```bash
curl -I https://example.com                         # headers only
curl -sS -o /dev/null -w "%{http_code} %{time_total}s\n" https://example.com
curl --resolve example.com:443:192.0.2.10 https://example.com   # test a server before DNS points at it
curl -k https://192.0.2.10/        # skip certificate checks: diagnostic use only
```

`--resolve` is helpful when testing a new [virtual host](Virtual%20Hosts.md) before changing DNS. `-k` hides certificate problems, so never use it in production scripts.

## Symptom to cause

| Symptom | Likely cause | Check |
| --- | --- | --- |
| No address, or `169.254.x.x` | DHCP did not answer | Cable, Wi-Fi, DHCP server; see [LAN setup and DHCP](Home%20Routers/LAN%20Setup%20and%20DHCP.md) |
| Gateway pings, Internet by IP fails | ISP, WAN or modem issue | Router WAN status, ISP line |
| IP works, names fail | DNS server or resolver settings | `dig @1.1.1.1 example.com` versus your configured resolver |
| Name resolves to the wrong address | Stale cache or `hosts` entry | Flush cache; check `/etc/hosts` or the Windows `hosts` file |
| Connection refused | Nothing is listening, or a firewall actively rejects | `ss -tulpn` on the server |
| Connection times out | Packets are dropped: firewall, routing or NAT | Server firewall ([ufw](../Systems/Linux/firewall-basics-with-ufw.md)), router [port forwarding](Home%20Routers/Router%20Port%20Forwarding.md) |
| Works by IP, TLS error by name | Certificate does not match the name | `openssl s_client`, check the SAN |
| Works on one device, not another | VLAN, filter or ACL | [VLANs](Routing%20and%20Addressing/VLANs%20and%20PVIDs.md), [access control lists](Home%20Routers/Access%20Control%20Lists.md) |
| Intermittent slowness | Loss or congestion on a hop | `mtr` for 50 or more cycles |
| Two subnets cannot talk | Missing route or wrong mask | `ip route`; see [Subnetting](Routing%20and%20Addressing/Subnetting.md) and [Routing tables](Routing%20and%20Addressing/Routing%20Tables.md) |

## Capturing traffic

Capture only on networks you own or are authorized to inspect. Packet captures can contain passwords and private data, so store and share them carefully.

```bash
sudo tcpdump -i any -nn port 53                 # DNS queries
sudo tcpdump -i eth0 -nn host 192.0.2.10 and port 443
sudo tcpdump -i eth0 -w capture.pcap -c 500     # save 500 packets for Wireshark
```

`-nn` stops name and port resolution so output is faster and unambiguous. Open `capture.pcap` in Wireshark for filtering and protocol decoding.

Related: [Networking fundamentals](Routing%20and%20Addressing/Networking%20Fundamentals.md), [Device diagnostics and network connections for Android](../Android/Device%20Diagnostics%20and%20Network%20Connections.md). [Networking index](README.md)
