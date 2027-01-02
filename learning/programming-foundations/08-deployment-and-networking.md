# Guide 8: Deployment and Networking

[Programming foundations](README.md) · [Learning and research](../README.md)

Deployment means making your app run reliably somewhere other than your coding session. This guide explains the network first, then gives a recipe for each situation.

## Contents

1. The big picture
2. IP addresses
3. Ports and listening
4. Names and DNS
5. Routers, port forwarding and CGNAT
6. Choose your situation
7. The recipes
8. HTTPS
9. Nginx essentials
10. Updating and rolling back
11. Docker basics
12. Troubleshooting
13. Exercises and checklist

---

## 1. The big picture

Every request travels along a chain. A problem is always one broken link.

```text
Client -> DNS -> Internet -> Router -> Server firewall -> Nginx -> App -> Database
```

On a local network, the DNS and internet links usually disappear.

## 2. IP addresses

| Kind | Looks like | Reachable from |
|---|---|---|
| Loopback | `127.0.0.1` | Only the same machine |
| Private | `10.x.x.x`, `172.16.x.x` to `172.31.x.x`, `192.168.x.x` | Your own network |
| Shared (CGNAT, also used by Tailscale) | `100.64.x.x` to `100.127.x.x` | Inside that provider or private network |
| Public | Most other addresses | The internet |

- **Static** means it stays the same. **Dynamic** means it can change.
- Your server has a local address and your router has a public one. "I have a static IP" usually means the public one.
- **IPv6** is the newer, much longer address style, such as `2001:db8::1`. If you publish a DNS record for it, make sure your server really answers on it.

```bash
ip addr                 # addresses of this machine
ip route                # the line "default via ..." is your router
curl https://ifconfig.me    # the public address others see
```

## 3. Ports and listening

An address is the building, a port is the door.

| Port | Usual use |
|---|---|
| 22 | SSH |
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |
| 5432 | PostgreSQL |
| 5000 | Flask development |
| 5173 | Vite development |
| 8000 | Django development, Gunicorn |

A program chooses where to listen:

- `127.0.0.1:8000` accepts only the same machine. Good for an app behind Nginx.
- `0.0.0.0:8000` accepts every IPv4 network the machine is on.

```bash
sudo ss -tlnp
```

Open to the world: 80 and 443. Keep databases and app ports private.

## 4. Names and DNS

DNS turns a name into an address.

| Record | Points to |
|---|---|
| A | An IPv4 address |
| AAAA | An IPv6 address |
| CNAME | Another name |
| TXT | Text, often used to prove ownership |

**TTL** is how long others may cache the answer. Changes can take a while to be seen.

```bash
getent hosts example.com
sudo apt install dnsutils
dig +short example.com
```

## 5. Routers, port forwarding and CGNAT

Your router shares one public address among many devices. This is called **NAT**. Traffic going out works by itself. Traffic coming in needs a rule.

**To publish a server at home:**

1. Reserve a fixed local IP for the server (often called DHCP reservation).
2. Forward external TCP 80 to the server's port 80.
3. Forward external TCP 443 to the server's port 443.
4. Open those ports in the server firewall.
5. Test from mobile data, not from your own Wi-Fi. Some routers can't reach their own public address from inside.

**CGNAT:** if the WAN address in your router differs from what `ifconfig.me` shows, there is another NAT in front of you. Port forwarding on your router won't be enough. Ask your provider for a public address, use a tunnel or rent a server.

## 6. Choose your situation

Answer in order:

1. Only devices on the same Wi-Fi or LAN? Use **recipe A**.
2. Only you and people you trust, from anywhere? Use **recipe B**.
3. Public, with a rented server (VPS)? Use **recipe C**.
4. Public, at home, static public IP and a domain? **Recipe C** plus port forwarding.
5. Public, at home, dynamic IP? Use **recipe D**.
6. Public, static IP, no domain? Use **recipe E**.
7. Public, but no way to open ports? Use **recipe F**.

## 7. The recipes

### A. Local network only

1. Reserve a local IP, for example `192.168.1.50`.
2. Run the app behind Nginx on port 80.
3. Add the address to Django `ALLOWED_HOSTS`.
4. Allow port 80: `sudo ufw allow 80/tcp`.
5. Open `http://192.168.1.50` from another device.
6. In Android, allow plain HTTP for that address only, and declare and request the local network permission if you target Android 17 or higher (see [guide 12](12-android-basics.md)).

Plain HTTP can be read by others on the same network. Accept that only on a network you trust, with no important passwords.

### B. Private access with Tailscale

1. Install Tailscale on the server and each device, following the official instructions.
2. On the server:

```bash
sudo tailscale up
tailscale ip -4          # the server's private Tailscale address
```

3. For HTTPS with a `ts.net` name:

```bash
sudo tailscale serve --bg 80
tailscale serve status
```

Follow any prompt to enable HTTPS for your network. In Django, add the name to `ALLOWED_HOSTS` and `https://name.your-tailnet.ts.net` to `CSRF_TRUSTED_ORIGINS`.

### C. Public server with a domain

1. Create an A record pointing your domain to the server's public IP.
2. Set `server_name app.example.com;` in Nginx.
3. Allow SSH first, then 80 and 443.
4. Get a certificate:

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d app.example.com
sudo certbot renew --dry-run
```

### D. Dynamic public IP

1. Register a name with a dynamic DNS service, such as DuckDNS.
2. Follow its instructions to run an updater on the server or in the router.
3. Forward ports 80 and 443.
4. Continue as in recipe C with that name.

Your app uses the name, so a changing IP no longer matters.

### E. Static public IP, no domain

Use a Let's Encrypt IP certificate. It lasts about six days, so automatic renewal is required, and you add the certificate lines to Nginx yourself. The commands are in `vibe-coder-handbook.md`, section 8. A cheap domain with recipe C is simpler to maintain.

### F. Tunnels

A tunnel program on your server connects **outward** to a company that receives visitors for you. No port forwarding is needed.

Quick test with a temporary random address (Cloudflare):

```bash
cloudflared tunnel --url http://localhost:80
```

This is for testing only. For a permanent Cloudflare Tunnel you need a domain on Cloudflare and a named tunnel.

Public address without your own domain (Tailscale):

```bash
sudo tailscale funnel --bg 80
tailscale funnel status
```

**A tunnel makes your app public.** Finish login, permissions and debug settings first. Turn it off when you are done testing.

## 8. HTTPS

HTTPS gives two things: encryption, and proof that you reached the right server. The proof is a **certificate** signed by an authority that devices already trust.

- Private addresses can't get public certificates.
- A self-signed certificate causes warnings and Android errors unless you install your own authority on each device.
- Never "fix" this in Android by accepting every certificate. That removes the protection.
- Certificates expire. Automate renewal and test it.

**Caddy** is a web server that gets and renews certificates for domains by itself. A whole configuration can be:

```text
app.example.com {
    handle /api/* {
        reverse_proxy 127.0.0.1:8000
    }
    handle {
        root * /var/www/myapp
        try_files {path} /index.html
        file_server
    }
}
```

Use Caddy **or** Nginx on ports 80 and 443, not both.

## 9. Nginx essentials

Nginx stands in front. It serves files, handles HTTPS and passes API requests to your app.

```nginx
server {
    listen 80 default_server;
    server_name _;

    root /var/www/myapp;
    client_max_body_size 10m;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 60s;
    }
}
```

| Line | Meaning |
|---|---|
| `listen` | Port to accept |
| `server_name` | Which host names this block answers |
| `root` | Folder with the Vue build |
| `try_files` | Serve the file, or fall back to `index.html` for Vue routes |
| `client_max_body_size` | Largest upload |
| `proxy_pass` | Where the app runs |

- `proxy_pass http://127.0.0.1:8000;` keeps the `/api/` part of the path. Adding a trailing `/` removes it.
- Always run `sudo nginx -t` before `sudo systemctl reload nginx`.
- Django's admin and static files need their own `location` blocks (see the handbook).

Use [guide 6](06-linux-basics.md) for the systemd service that keeps your app running.

## 10. Updating and rolling back

`/srv/myapp/deploy.sh`, for a Django app:

```bash
#!/usr/bin/env bash
set -euo pipefail
cd /srv/myapp

git rev-parse HEAD > .last-good
git pull --ff-only
.venv/bin/pip install -r requirements.txt

set -a
source .env
set +a

.venv/bin/python manage.py migrate --noinput
.venv/bin/python manage.py collectstatic --noinput
sudo systemctl restart myapp
sleep 3
curl -fsS http://127.0.0.1:8000/api/health/
echo "Deploy OK"
```

It expects a health URL ([guide 2](02-http-and-json.md), section 10) and `127.0.0.1` in `ALLOWED_HOSTS`.

**Before deploying:** back up the database.

**Rolling back the code:**

```bash
git switch --detach "$(cat .last-good)"
sudo systemctl restart myapp
```

A database migration is not undone by this. Plan migrations so the old code still works, or restore the backup (which loses data written since). Return to normal with `git switch main` after fixing.

## 11. Docker basics

Docker packages your app with what it needs, so it runs the same way on another machine. Learn the plain setup first. Add Docker when you understand what it replaces.

| Word | Meaning |
|---|---|
| Image | A packaged template |
| Container | A running copy of an image |
| Volume | Storage that survives the container |
| Port mapping | `host:container`, opens a door into the container |
| Compose | One file describing several containers |

```bash
sudo apt install docker.io docker-compose-v2
sudo docker run --rm hello-world
```

### Dockerfile for Flask

Put `gunicorn` in `requirements.txt`.

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:8000"]
```

For Django, change the last line to use `myproject.wsgi:application`. Inside a container, `0.0.0.0` is correct.

`.dockerignore`:

```text
.env
.git
.venv
node_modules
__pycache__
*.sqlite3
```

### Compose with PostgreSQL

`compose.yaml`:

```yaml
services:
  web:
    build: .
    env_file: .env
    ports:
      - "127.0.0.1:8000:8000"
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: postgres:17
    environment:
      POSTGRES_DB: app
      POSTGRES_USER: app
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app -d app"]
      interval: 5s
      timeout: 3s
      retries: 10
    restart: unless-stopped

volumes:
  pgdata:
```

- The app reaches the database at the host name `db`, not `localhost`.
- Your app must be written to use PostgreSQL and needs a driver such as `psycopg`.
- `DB_PASSWORD` goes in `.env`.
- `127.0.0.1:8000:8000` keeps the port private, for Nginx on the same machine. Writing just `8000:8000` publishes it to every network and can get past `ufw`.
- Newer PostgreSQL major versions may store data differently. Read the image notes before changing `17`, and back up first.

```bash
sudo docker compose up -d --build
sudo docker compose ps
sudo docker compose logs -f web
sudo docker compose exec db psql -U app -d app
sudo docker compose exec db pg_dump -U app app > backup.sql
sudo docker compose down          # stops, keeps volumes
```

**Warning:** `docker compose down -v` deletes the volumes, including your database.

### Building Vue with Docker

```dockerfile
FROM node:24-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
```

In this `nginx.conf`, set `root /usr/share/nginx/html;` and point `proxy_pass` at the API's service name, such as `http://web:8000`.

## 12. Troubleshooting

Walk the chain from the inside out.

```bash
sudo systemctl status myapp                   # 1. is the app running?
curl -i http://127.0.0.1:8000/api/health/     # 2. does it answer directly?
sudo nginx -t                                 # 3. is the config valid?
curl -i http://127.0.0.1/api/health/          # 4. through Nginx?
sudo ufw status                               # 5. firewall
curl -i http://192.168.1.50/api/health/       # 6. from another device
```

Then check DNS (`dig`), router rules and finally mobile data.

## 13. Exercises and checklist

1. Run `python3 -m http.server 8000` and open it from your phone on Wi-Fi.
2. Run it again with `--bind 127.0.0.1`. Why does the phone fail now?
3. Find your local address, router address and public address.
4. Put a "hello" page behind Nginx.

**Answer to 2:** it now listens only on the machine itself.

- [ ] I know which of recipes A to F I use
- [ ] The server has a reserved or static address
- [ ] Only needed ports are open
- [ ] HTTPS works and renews
- [ ] The app restarts after a reboot
- [ ] I have a deploy and a rollback method
- [ ] I have a backup taken before deploying

## Go deeper

- [Self-hosting a Flask web app](../../backend/flask/self-hosting-a-flask-web-app.md)
- [Nginx essentials](../../operations/nginx/nginx-essentials.md)
- [Nginx reverse proxy](../../operations/nginx/nginx-reverse-proxy-practical-guide.md)
- [DNS basics and troubleshooting](../../networking/dns-basics-and-troubleshooting.md)
- [Virtual hosts](../../networking/virtual-hosts.md)
- [Firewall basics with ufw](../../systems/linux/firewall-basics-with-ufw.md)
- [Hosting providers](../../operations/hosting-providers/README.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Port numbers, the `100.64.0.0/10` shared range and reverse-proxy behaviour were checked against RFC 6598 and the current Nginx and Tailscale documentation. Nothing was deployed here. Source-only review: nothing in it was executed end to end on the target stack.
