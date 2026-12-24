---
title: Nginx Reverse Proxy - Practical Guide
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Nginx Reverse Proxy - Practical Guide

## Contents

- [1. What Exactly Is a Reverse Proxy (and Why Do I Care)?](#note-section-1)
- [2. Getting Nginx Up and Running](#note-section-2)
- [3. Your First Reverse Proxy – The “Hello World”](#note-section-3)
- [4. Important Headers – Why They’re Your Friends](#note-section-4)
- [5. Load Balancing – Sharing the Work](#note-section-5)
- [6. Making It Faster – Performance Tweaks](#note-section-6)
- [7. HTTPS / SSL – The Lock Icon](#note-section-7)
- [8. Caching – Remembering Answers](#note-section-8)
- [9. WebSockets – Real‑Time Magic](#note-section-9)
- [10. Keeping Things Safe – Security Tips](#note-section-10)
- [11. API Gateway – Routing to Many Services](#note-section-11)
- [12. Troubleshooting – When Things Go Wrong](#note-section-12)
- [13. Best Practices – A Handy Checklist](#note-section-13)
- [14. Wrapping Up](#note-section-14)


<a id="note-section-1"></a>

## 1. What Exactly Is a Reverse Proxy (and Why Do I Care)?

Imagine you run a popular café. Customers come to the front door, but you don’t want them wandering into the kitchen. Instead, you have a friendly host at the entrance who takes their order, shouts it to the kitchen staff, and then brings out the finished coffee.  

That host is your **reverse proxy**. The customers never talk directly to the kitchen (your backend servers). The host handles all the communication, and can even:  

- **Split orders** among several kitchen stations (load balancing)  
- **Check IDs** before letting people in (security)  
- **Remember regulars’ favourites** (caching)  
- **Speak in different languages** (SSL/TLS encryption)  

Nginx is the world’s most popular “host” for web traffic – it’s fast, reliable, and can do all these tricks.

---

<a id="note-section-2"></a>

## 2. Getting Nginx Up and Running

### Installing Nginx
On Ubuntu/Debian:
```bash
sudo apt update
sudo apt install nginx -y
```
On CentOS/RHEL:
```bash
sudo yum install nginx -y
```
After install, start it:
```bash
sudo systemctl start nginx
sudo systemctl enable nginx   # starts automatically on boot
```

### Where Are the Config Files?
Think of `/etc/nginx/` as the control room:  
- `nginx.conf` – the main manual  
- `sites-available/` – draft configurations  
- `sites-enabled/` – active configurations (linked from the drafts)  

To create your own proxy, remove the default site:
```bash
sudo unlink /etc/nginx/sites-enabled/default
```
Then create your own file, say `/etc/nginx/sites-available/myapp`.

---

<a id="note-section-3"></a>

## 3. Your First Reverse Proxy – The “Hello World”

Open that file and write:
```nginx
server {
    listen 80;                     # listen for HTTP requests
    server_name myapp.example.com; # your domain

    location / {
        proxy_pass http://localhost:3000;          # send traffic to your app
        proxy_set_header Host $host;               # tell the app which domain was requested
        proxy_set_header X-Real-IP $remote_addr;   # tell the app who the real client is
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```
What this does: any visitor to `myapp.example.com` is quietly handed off to your app running on port 3000. The app receives all the important info (client IP, original protocol) so it can behave correctly.

Activate it:
```bash
sudo ln -s /etc/nginx/sites-available/myapp /etc/nginx/sites-enabled/
sudo nginx -t            # check for typos
sudo systemctl reload nginx
```

**One little gotcha:** If you put a trailing slash in `proxy_pass`, the path gets rewritten. For example, `location /old/ { proxy_pass http://backend/new/; }` will change `/old/thing` to `/new/thing`. Without the slash, it passes the full original path. Keep this in mind!

---

<a id="note-section-4"></a>

## 4. Important Headers – Why They’re Your Friends

Your backend app often needs to know who’s really knocking. Nginx can pass this info using **headers**:

- `Host` – the domain name the client used (so your app can serve multiple sites)
- `X-Real-IP` – the actual client IP (not Nginx’s IP)
- `X-Forwarded-For` – a list of all proxies the request went through
- `X-Forwarded-Proto` – `http` or `https` – tells your app if the connection was encrypted

**Crucial tip:** If Nginx handles HTTPS but talks to your app over plain HTTP, set `X-Forwarded-Proto https` explicitly. Otherwise your app might think the request is HTTP and keep redirecting to HTTPS, causing an endless loop. Don’t let that happen!

---

<a id="note-section-5"></a>

## 5. Load Balancing – Sharing the Work

If you have multiple servers, Nginx can spread the load. Define a team of servers:

```nginx
upstream backend {
    server 10.0.0.101:8080;
    server 10.0.0.102:8080;
    server 10.0.0.103:8080;
}

server {
    location / {
        proxy_pass http://backend;
        # ... headers as before ...
    }
}
```

Now Nginx will divide requests among the three servers. You can choose different strategies:

- **Round‑robin** (default) – takes turns
- **Least connections** – sends to the server with the fewest active users
- **IP hash** – always sends the same user to the same server (useful if your app stores session data locally)

If a server fails, Nginx will stop sending it traffic for a while – you can set `max_fails=3` and `fail_timeout=30s` to control this.

---

<a id="note-section-6"></a>

## 6. Making It Faster – Performance Tweaks

### Worker Processes
Nginx can run several “workers”. Set `worker_processes auto;` and it will use one per CPU core – a good start.

### Keepalive – The Hidden Gem
Without keepalive, Nginx opens a new TCP connection to your backend for every single request. That’s slow. With keepalive, it reuses idle connections, and performance can jump **3–5 times**! Add this to your `upstream` block:
```nginx
upstream backend {
    server ...;
    keepalive 32;   # keep 32 idle connections open per worker
}
```
And in your `location`:
```nginx
proxy_http_version 1.1;
proxy_set_header Connection "";
```

### Buffering
Nginx can hold the response from your backend and slowly feed it to the client (especially helpful for slow internet connections). Turn buffering on with `proxy_buffering on;` and set buffer sizes that fit your typical response. For real‑time streams (like chat or video), turn it off so data flows instantly.

### Compression
Enable Gzip to shrink text responses (HTML, CSS, JSON). It saves bandwidth and speeds up loading:
```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript;
gzip_comp_level 6;
```

---

<a id="note-section-7"></a>

## 7. HTTPS / SSL – The Lock Icon

You want your site to be secure. Nginx can handle the SSL encryption so your backend doesn’t have to.

### Basic HTTPS Setup
```nginx
server {
    listen 443 ssl http2;
    server_name example.com;
    
    ssl_certificate /etc/nginx/ssl/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/privkey.pem;
    
    location / {
        proxy_pass http://backend;
        proxy_set_header X-Forwarded-Proto https;   # tell backend it's secure
    }
}

# Redirect all HTTP to HTTPS
server {
    listen 80;
    server_name example.com;
    return 301 https://$server_name$request_uri;
}
```

### Strong Security Settings
Use modern TLS versions (1.2 and 1.3), strong ciphers, and enable HSTS to tell browsers to always use HTTPS. This is the standard industry practice.

---

<a id="note-section-8"></a>

## 8. Caching – Remembering Answers

If your backend produces the same responses often, Nginx can store them and serve them directly. This reduces load and speeds up response time.

Set up a cache storage area:
```nginx
proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=my_cache:10m max_size=1g inactive=60m;
```
Then in your `location`:
```nginx
proxy_cache my_cache;
proxy_cache_valid 200 302 10m;   # cache successful responses for 10 minutes
proxy_cache_valid 404 1m;        # cache 404s for 1 minute
```
You can also tell Nginx to serve stale content if the backend is temporarily down – great for availability.

---

<a id="note-section-9"></a>

## 9. WebSockets – Real‑Time Magic

WebSockets keep a persistent connection for live updates (chat, gaming, stock tickers). Nginx needs special handling to allow the connection to “upgrade”. Just add:
```nginx
proxy_http_version 1.1;
proxy_set_header Upgrade $http_upgrade;
proxy_set_header Connection "upgrade";
proxy_read_timeout 60s;   # keep the connection alive
```

---

<a id="note-section-10"></a>

## 10. Keeping Things Safe – Security Tips

### Security Headers
Add these response headers to protect against common attacks:
```nginx
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Content-Security-Policy "default-src 'self'" always;
```

### Rate Limiting
Stop a single IP from hammering your API. Define a limit zone and apply it:
```nginx
limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
```
Then in your location:
```nginx
limit_req zone=api_limit burst=20 nodelay;
```
This allows 10 requests per second, with a burst of 20, without delaying legitimate traffic.

### Request Size Limits
Prevent huge uploads from eating memory:
```nginx
client_max_body_size 10M;
```

### Hide Your Version
`server_tokens off;` removes the Nginx version from error pages – a small but good practice.

### Fail2Ban
You can also set up Fail2Ban to automatically block IPs that show too many 401/403 errors – it reads your Nginx logs and bans offenders.

---

<a id="note-section-11"></a>

## 11. API Gateway – Routing to Many Services

If you have multiple microservices, Nginx can direct traffic by URL path. For example:
```nginx
location /users/  { proxy_pass http://user-service:8080/; }
location /orders/ { proxy_pass http://order-service:8080/; }
location /products/ { proxy_pass http://product-service:8080/; }
```
This is a lightweight API gateway – simple and fast.

---

<a id="note-section-12"></a>

## 12. Troubleshooting – When Things Go Wrong

- **Always test your config** with `sudo nginx -t` before reloading – it catches typos.
- **Check the error log** at `/var/log/nginx/error.log` – it’s your best friend.
- **502 Bad Gateway**: your backend isn’t running or Nginx can’t reach it. Check the address and port.
- **504 Gateway Timeout**: your backend is too slow. Increase `proxy_read_timeout` or optimise your app.
- **Infinite redirects**: almost always the `X-Forwarded-Proto` header is wrong – set it to `https` explicitly.
- **403 Forbidden**: Nginx user doesn’t have permission to read the file or directory.

Use `curl` to test connectivity, `ss -tlnp` to see what ports are listening, and `tail -f` to watch logs live.

---

<a id="note-section-13"></a>

## 13. Best Practices – A Handy Checklist

- [ ] Validate config with `nginx -t` before every reload.
- [ ] Enable upstream keepalive – it’s a huge performance win.
- [ ] Always forward `Host`, `X-Real-IP`, `X-Forwarded-For`, and `X-Forwarded-Proto`.
- [ ] Terminate SSL at Nginx – backends can stay simple HTTP.
- [ ] Cache aggressively when responses are cacheable.
- [ ] Implement rate limiting and security headers.
- [ ] Tune timeouts to match your app’s behaviour.
- [ ] Monitor logs regularly – they tell you the whole story.
- [ ] Keep Nginx updated to the latest stable version.
- [ ] Remove unnecessary modules if you compile from source.

---

<a id="note-section-14"></a>

## 14. Wrapping Up

Nginx is like a Swiss Army knife for web traffic – it routes, balances, caches, secures, and speeds up your applications. By now you should have a solid understanding of how to set it up, tune it, and keep it safe. The best way to learn is to try it – spin up a small test environment, play with the settings, and watch what happens. You’ll soon become the café host that everyone trusts to keep the coffee flowing. Happy proxying!

March 11, 2026
