# Firewall basics with ufw

`ufw` (Uncomplicated Firewall) is a front end for the kernel's packet filter on Ubuntu and Debian. It is enough for most servers and workstations: deny unsolicited inbound traffic, then open only the ports a service needs.

- [Before you enable it](#before-you-enable-it)
- [Safe first-time setup](#safe-first-time-setup)
- [Everyday rules](#everyday-rules)
- [Inspect and remove rules](#inspect-and-remove-rules)
- [Containers bypass ufw](#containers-bypass-ufw)
- [Verify from outside](#verify-from-outside)

## Before you enable it

1. List what is listening: `sudo ss -tulpn`. Decide which of those should be reachable from other machines.
2. If you connect over SSH, **allow SSH before enabling** the firewall, or you will lock yourself out. If the machine has no console, test with a second open session before closing the first.
3. Know your SSH port. If you changed it from 22, allow that port instead.

Install if missing: `sudo apt install ufw`.

## Safe first-time setup

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH            # or: sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
```

`OpenSSH` is an application profile that ships with the SSH server package. List profiles with `sudo ufw app list`. If the profile is missing, use the port form.

To slow down password-guessing against SSH, use `sudo ufw limit OpenSSH`, which rate-limits new connections. Key-only authentication, covered in [SSH on Ubuntu](SSH%20on%20Ubuntu.md), is the stronger control.

## Everyday rules

| Goal | Command |
| --- | --- |
| Allow a TCP port | `sudo ufw allow 8080/tcp` |
| Allow a range | `sudo ufw allow 6000:6010/tcp` |
| Allow only from one address | `sudo ufw allow from 192.0.2.10 to any port 5432 proto tcp` |
| Allow a whole local network to a port | `sudo ufw allow from 192.168.1.0/24 to any port 445 proto tcp` |
| Deny a port explicitly | `sudo ufw deny 23/tcp` |
| Block an address | `sudo ufw deny from 203.0.113.5` |
| Turn logging on | `sudo ufw logging on` |
| Disable (rules kept) | `sudo ufw disable` |
| Reset everything | `sudo ufw reset` |

`192.0.2.0/24` and `203.0.113.0/24` are reserved documentation ranges; replace them with your real addresses.

Databases such as PostgreSQL should normally listen only on `127.0.0.1` or be reachable from specific addresses, not from the whole network. A firewall rule is the second layer; the service's own `listen_addresses` or bind setting is the first. See [PostgreSQL 18 on Ubuntu](../../Backend/Databases/PostgreSQL%2018%20on%20Ubuntu%20-%20Setup%20and%20Operations.md).

## Inspect and remove rules

```bash
sudo ufw status numbered
sudo ufw delete 3                 # by number from the list above
sudo ufw delete allow 8080/tcp    # by rule text
```

Numbers shift after each deletion, so list again before deleting the next rule.

## Containers bypass ufw

Docker publishes ports by writing its own packet-filter rules ahead of the ones `ufw` manages. A container started with `-p 8080:80` can be reachable from outside even if `ufw` has no rule for 8080.

- Bind published ports to localhost when only a local reverse proxy needs them: `-p 127.0.0.1:8080:80`.
- Do not publish database ports at all unless needed. Containers on the same Compose network reach each other by service name.
- Test from another machine, not just from the host. See [Docker and Compose essentials](../../Operations/docker-and-compose-essentials.md).

## Verify from outside

Run from a different computer on the network:

```bash
nc -vz 192.0.2.20 443            # TCP reachability test
nmap -Pn -p 22,80,443 192.0.2.20 # if nmap is installed, scan only hosts you own
```

Scan only systems you own or are authorized to test. If a port still answers when you expected it blocked, check the router's [port forwarding](../../Networking/Home%20Routers/Router%20Port%20Forwarding.md) and [DMZ](../../Networking/Home%20Routers/DMZ%20Host.md) settings as well as the host firewall.

Related: [network troubleshooting toolkit](../../Networking/network-troubleshooting-toolkit.md), [Self-signed certificates](../../Backend/Security/Self-Signed%20Certificates.md). [Linux index](README.md)
