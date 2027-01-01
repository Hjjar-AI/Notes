# Intranet web hosting

Serve pages to the local network from one machine, under the names you created in [the naming guide](local-domain-names-and-client-config.md). This guide covers static sites and reverse-proxied applications, TLS choices that actually work on a LAN, and the firewall rules that keep the site internal.

[Local DNS and intranet hosting](README.md)

- [One address, several sites](#one-address-several-sites)
- [Caddy](#caddy)
- [Nginx](#nginx)
- [Serving an application](#serving-an-application)
- [TLS on a LAN](#tls-on-a-lan)
- [Firewall and reachability](#firewall-and-reachability)
- [Caching and page weight](#caching-and-page-weight)
- [Troubleshooting](#troubleshooting)

## One address, several sites

The web server decides which site to serve from the `Host` header, so several names can share one address and port 80. That is a virtual host; the DNS records all point at the same machine. See [Virtual hosts](../virtual-hosts.md) for the concept and the addon for older setups.

Two names that must not share a port need separate ports (`:8080`) or separate addresses. Keep it simple: one name per application, all on 80/443.

## Caddy

Caddy needs no configuration for a static site and one file for everything else. It also handles HTTPS automatically when a name is publicly resolvable.

```bash
sudo apt install -y caddy
```

`/etc/caddy/Caddyfile`:

```caddyfile
http://portal.internal {
	root * /var/www/portal
	file_server
	encode gzip zstd
	log {
		output file /var/log/caddy/portal.log
	}
}

http://files.portal.internal {
	root * /srv/files
	file_server browse
}
```

```bash
sudo caddy validate --config /etc/caddy/Caddyfile
sudo systemctl reload caddy
```

| Line | Purpose |
| --- | --- |
| `http://` prefix | Keeps the site on plain HTTP. Without a scheme Caddy tries to obtain a certificate for the name |
| `root *` | Document root |
| `file_server` | Serves the files; add `browse` for a directory listing |
| `encode gzip zstd` | Compresses text responses |

On Windows, download the binary, write a `Caddyfile` next to it, and run it as a service. A service manager is the difference between "works until I log out" and "works after a reboot":

```powershell
sc.exe create Caddy binPath= "C:\WebServer\caddy.exe run --config C:\WebServer\Caddyfile" start= auto
sc.exe start Caddy
```

`caddy run` stays in the foreground by design, which is why a service wrapper is the right way to keep it. Run it in a terminal only while testing.

## Nginx

```bash
sudo apt install -y nginx
```

`/etc/nginx/sites-available/portal.conf`:

```nginx
server {
    listen 80;
    server_name portal.internal www.portal.internal;

    root /var/www/portal;
    index index.html;

    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml;
    gzip_min_length 1024;

    add_header X-Content-Type-Options nosniff always;
    add_header Referrer-Policy strict-origin-when-cross-origin always;

    location / {
        try_files $uri $uri/ =404;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/portal.conf /etc/nginx/sites-enabled/portal.conf
sudo nginx -t
sudo systemctl reload nginx
```

Do not replace `sites-enabled/default` on a host that also serves something else: the first `server` block with `default_server` answers every request whose `Host` does not match. Two `default_server` directives on the same port stop Nginx from starting, and `nginx -t` reports it.

## Serving an application

A dynamic application should not run as root on port 80. Bind it to `127.0.0.1:8000` and proxy to it:

```nginx
location / {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

Keep the application under `systemd` so it restarts after a reboot or a crash; see [systemd services and timers](../../systems/linux/systemd-services-and-timers.md) and the [service template](../../tools/templates/myapp.service). Reverse-proxy details, including WebSocket upgrade headers, are in [Nginx reverse proxy](../../operations/nginx/nginx-reverse-proxy-practical-guide.md).

Set the application's allowed host list to the intranet name. A Django app with `ALLOWED_HOSTS` still empty, or a Vue build pointing at `localhost`, will fail behind a proxy in ways that look like DNS faults.

## TLS on a LAN

Browsers warn on plain HTTP forms and refuse secure cookies over HTTP, so HTTPS is worth solving. The problem: a public certificate authority cannot issue a certificate for `portal.internal`, because it cannot validate a name that does not exist publicly.

| Approach | How it works | Trust on each device | Honest assessment |
| --- | --- | --- | --- |
| **Internal certificate authority** | Run a small CA (`step-ca`, `mkcert` for a lab), issue a certificate for the name, install the CA root on client devices | Root certificate must be installed once per device | Best result: no warnings, works offline. Costs one manual step per device |
| **Caddy internal CA** | `tls internal` in the Caddyfile makes Caddy its own CA | Install Caddy's root certificate | Quick, same trust problem, tied to Caddy |
| **Self-signed certificate** | One certificate, signed by itself | Users click through a warning | Acceptable for a lab, not for staff who must be sure they are on the right site |
| **Real domain + DNS-01** | Use a domain you own, issue with ACME DNS validation, resolve the name privately | Nothing to install | Clean, but requires owning a domain and a DNS provider that supports the challenge |
| **Plain HTTP, internal only** | No certificate | Nothing | Fine for a read-only notice board on a trusted network. Not fine for logins |

If you choose the internal CA route:

1. Create the root and keep the private key offline, not on the web server.
2. Issue a certificate with a subject alternative name that matches exactly what people type. `portal.internal` and `www.portal.internal` are different names.
3. Install the root certificate on client devices; document how, per platform.
4. Do not enable HSTS for an internal name. It is remembered per host and, if you later go back to HTTP or lose the CA, users are locked out until they clear browser state.
5. Redirect HTTP to HTTPS only after the certificate works on a test device.

Certificate details and Nginx TLS settings are in [Nginx essentials](../../operations/nginx/nginx-essentials.md#https) and [self-signed certificates](../../backend/security/self-signed-certificates.md).

## Firewall and reachability

On Linux with `ufw`, scope by source subnet; do not open the port to everyone:

```bash
sudo ufw allow from 192.0.2.0/24 to any port 53 proto udp
sudo ufw allow from 192.0.2.0/24 to any port 53 proto tcp
sudo ufw allow from 192.0.2.0/24 to any port 80 proto tcp
sudo ufw allow from 192.0.2.0/24 to any port 443 proto tcp
sudo ufw status verbose
```

Also:

- **Never forward 80 or 443** from the internet for an intranet site. If remote access is needed, put a VPN in front of it; see [SSH on Ubuntu](../../systems/linux/ssh-on-ubuntu.md) and the [firewall basics](../../systems/linux/firewall-basics-with-ufw.md).
- **Check the router's client isolation.** A port that answers from the server and times out from a phone usually means the wireless network isolates clients. See [router isolation](dns-failover-security-and-capacity.md#router-isolation).
- **Test from the network, not the host:** `curl -I http://portal.internal/` from a laptop, and from a phone over Wi-Fi.

## Caching and page weight

An intranet is often served over old wireless hardware shared by everyone. Page weight matters more than server power.

```nginx
# Hashed asset names can be cached for a long time
location ~* \.(css|js|woff2|png|jpg|svg)$ {
    expires 7d;
    add_header Cache-Control "public, max-age=604800, immutable";
}

# The HTML entry point should be revalidated so updates appear
location = /index.html {
    add_header Cache-Control "no-cache";
}
```

- Keep a page under a few hundred kilobytes: compress images, avoid autoplaying video, prefer system fonts or one subsetted web font.
- Avoid unbounded directory listings on slow disks.
- Serve from a wired host; a wireless host doubles every packet's air time.

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Browser shows the default "It works" page | No `server_name` matched, or a default server caught the request | Add the name to `server_name`; check `nginx -t`; remove the stale `default_server`. |
| `403 Forbidden` | The web server user cannot read the directory, or a parent directory lacks the execute bit | Check ownership and `chmod` on every parent directory, not just the file. |
| `404` for everything | `root` points at the parent of the site, or `try_files` is wrong | `ls` the path exactly as written in the configuration. |
| Connection refused | Service not running, or bound to `127.0.0.1` only | `systemctl status`, `ss -lntp \| grep :80`. |
| Works by IP, not by name | DNS, not the web server | `curl -H "Host: portal.internal" http://192.0.2.10/` separates the two. |
| Certificate warning on every device | Self-signed or untrusted CA | Install the CA root, or use plain HTTP deliberately. |
| Page loads slowly for everyone at once | Wireless contention or a heavy page | Compress, cache, wire the host. |
| Site appears after a reboot only sometimes | The web server is not enabled | `systemctl enable --now`, or fix the Windows service start mode. |

Sources and checks: distilled in January 2027 from an external draft guide, extended with Nginx caching and header practice and Caddy's documented behaviour (a site without a scheme attempts automatic HTTPS). Source-only review: no web server was configured or timed here; configuration blocks are syntax-checked, not executed.
