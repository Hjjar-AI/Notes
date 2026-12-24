# nginx configuration reference for this deployment

[Django and SPA deployment on a workstation](README.md)


The launcher's config is deliberately minimal — it does the four things required (TLS, static, proxy, cleanup) and nothing else. Everything below is optional. This document covers what you *can* configure, ranked by usefulness for your specific case (small team, LAN + port-forward, self-signed cert, SQLite).

The recommendation tags:

- **[Recommended]** — real benefit, low cost, no downside at your scale.
- **[Optional]** — benefit only if you hit a specific problem, or have a specific requirement.
- **[Skip]** — overkill for a LAN deployment of this size. Know it exists; don't apply it.

---

## 1. TLS hardening

### 1.1 What you already have

```nginx
ssl_certificate     "<cert>.pem";
ssl_certificate_key "<cert>.key";
ssl_protocols TLSv1.2 TLSv1.3;
ssl_session_cache shared:SSL:10m;
ssl_session_timeout 1h;
ssl_prefer_server_ciphers off;
```

This is a reasonable baseline. `TLSv1.2 TLSv1.3` disables the older, broken versions. Session caching avoids re-handshaking on every request. `ssl_prefer_server_ciphers off` is correct for modern nginx — the default cipher list is already good.

### 1.2 Cipher suite (optional)

If you want to be explicit:

```nginx
ssl_ciphers 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305';
```

**[Skip]** unless you have a compliance requirement. nginx's defaults exclude broken ciphers, and hand-maintaining a cipher list is a source of bugs.

### 1.3 OCSP stapling (skip for self-signed)

```nginx
ssl_stapling on;
ssl_stapling_verify on;
```

**[Skip]** — OCSP stapling requires the cert to have an OCSP responder URL, which self-signed certs don't. Only relevant for real CAs. Let's Encrypt certs can use it, but it's not required.

### 1.4 HSTS

```nginx
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
```

**[Skip]** until you have a real cert. HSTS tells browsers "never connect to this host over HTTP again." With a self-signed cert, this means users who click "proceed anyway" then cannot ever fall back to HTTP if the exception is cleared. It also bakes in a year-long commitment. Wait until you have a real cert, then add it.

### 1.5 Session ticket disabling

```nginx
ssl_session_tickets off;
```

**[Optional]** — session tickets are encrypted session state that clients store. Without rotation, they're a minor forward-secrecy risk. Disabling them forces full handshakes for clients that would otherwise resume; on a LAN, the handshake cost is negligible. Add it if you care about forward secrecy.

---

## 2. Security headers

### 2.1 What Django already sets

Django's `SecurityMiddleware` sets these on every response:

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY` (or your configured value)
- `Referrer-Policy` (from `SECURE_REFERRER_POLICY`)

nginx **does not need to duplicate them** for proxied responses — Django's headers pass through.

### 2.2 For static files served directly by nginx

nginx's `add_header` directive does *not* inherit from outer scopes if a `location` block has its own `add_header`. So static files served by nginx don't get Django's headers. To add them:

```nginx
location /static/ {
    alias "<path>/staticfiles/";
    add_header X-Content-Type-Options nosniff always;
    add_header Cache-Control "public, max-age=2592000, immutable" always;
    # ...
}
```

**[Recommended]** — add `X-Content-Type-Options: nosniff` to `/static/`, `/assets/`, and `/media/`. It prevents browsers from guessing content types, which matters for user-uploaded files. Cost: one line per location block.

### 2.3 Content-Security-Policy

```nginx
add_header Content-Security-Policy "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'" always;
```

**[Skip]** — Django apps often need `unsafe-inline` for CSS (from third-party widgets) and CSP is easy to get wrong. A wrong CSP breaks the app silently in ways that are hard to debug. If you want CSP, add it via a Django middleware where you can test it against your actual pages.

### 2.4 Cross-Origin-Opener-Policy

Already set by Django in your setup (`Cross-Origin-Opener-Policy: same-origin` shows in the earlier curl output).

---

## 3. HTTP/2 and HTTP/3

### 3.1 HTTP/2

Your config is already using HTTP/2 — the earlier `curl -kI` output showed `HTTP/2 200`. It's enabled automatically by `listen 5443 ssl;` on modern nginx versions. All browsers use it when the server supports it. No action needed.

### 3.2 HTTP/3 (QUIC)

```nginx
listen 5443 quic reuseport;
listen 5443 ssl;
http3 on;
```

**[Skip]** — HTTP/3 requires a UDP listener on the same port. Your router forwards only TCP. Enabling HTTP/3 without UDP forwarding causes clients to attempt QUIC, fail, and fall back to HTTP/2 — a small delay on every first connection. Skip unless you forward UDP as well.

---

## 4. Compression

### 4.1 What you already have

```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript text/xml application/xml image/svg+xml;
gzip_min_length 1024;
```

This covers the common text-based MIME types.

### 4.2 `gzip_vary`

```nginx
gzip_vary on;
```

**[Recommended]** — adds `Vary: Accept-Encoding` to compressed responses. This tells caches (browser, proxy, CDN) to store separate copies for compressed and uncompressed clients. Without it, a shared cache can serve the wrong version. Cost: one line. Also benefits the browser's own cache correctness across network conditions.

### 4.3 `gzip_proxied`

```nginx
gzip_proxied any;
```

**[Recommended]** — by default nginx does not compress responses that came from an upstream (like gunicorn) unless the client sent a `Via` header. Since all your dynamic responses come from gunicorn, this directive is what makes nginx compress HTML and JSON. Without it, only nginx-served static files are compressed. Cost: one line, real benefit on every dynamic response.

### 4.4 `gzip_comp_level`

```nginx
gzip_comp_level 5;
```

Default is 1 (fastest). Level 5 gives a meaningfully smaller output for about 2× the CPU. On a small deployment, either is fine. Level 9 is not worth it — the extra CPU costs more than the bytes saved.

### 4.5 Brotli (skip)

Brotli (`ngx_brotli`) compresses text ~15% smaller than gzip at the same CPU. It's a separate nginx module that must be compiled in or installed from a package. On a LAN with reasonable bandwidth, the win is negligible.

**[Skip]** unless bandwidth is your bottleneck.

---

## 5. Caching

### 5.1 Cache-Control per content type

Already in your config:

```nginx
location /assets/ {
    expires 30d;
    add_header Cache-Control "public, immutable";
}
```

This is aggressive because Vite's build output includes content hashes in filenames — a new build produces new filenames, so caching the old ones forever is safe. `immutable` tells browsers not to revalidate even on reload.

### 5.2 Static (collectstatic output)

`/static/` in your config uses the same aggressive caching. Django admin assets are also content-hashed in modern Django, so this is safe. If you later add non-hashed static assets (e.g. `favicon.ico`), consider a less aggressive policy for those.

### 5.3 HTML

The SPA's `index.html` must NOT be cached aggressively — it references the current build's hashed asset filenames. If a browser caches `index.html` and you deploy a new build, the browser loads the old HTML which references old asset filenames, and the app appears broken.

Your config routes `/` to Django, which does not set `Cache-Control` for `index.html`. Django's default is no caching headers, which browsers interpret as "don't cache." That's correct behavior.

To be explicit:

```nginx
location = / {
    proxy_pass http://app_backend;
    add_header Cache-Control "no-cache, must-revalidate" always;
}
```

**[Optional]** — the default behavior is already correct, but explicit is safer if you ever add caching middleware.

### 5.4 API responses

Do not cache. Django sets no cache headers on API responses, and nginx has no `expires`/`Cache-Control` directives for the `location /` block. Correct as-is.

### 5.5 Proxy cache (skip)

nginx has a full reverse-proxy caching subsystem (`proxy_cache_path`, `proxy_cache`, etc.). For a SQLite-backed app on a LAN where most responses are personalized and invalidated by writes, this adds complexity (cache invalidation is the second-hardest problem in computer science) with little benefit.

**[Skip]** unless you have a specific, measured bottleneck.

---

## 6. Proxy behavior tuning

### 6.1 Buffering

By default nginx buffers responses from upstream. This means gunicorn can finish a response and free its worker, while nginx dribbles the bytes out to a slow client. This is one of the main reasons to put nginx in front of gunicorn.

The defaults are correct. Don't touch them unless you have a specific reason.

### 6.2 Timeouts

Your config sets `proxy_read_timeout 120s;`. Relevant others:

```nginx
proxy_connect_timeout 5s;
proxy_send_timeout   120s;
send_timeout         120s;
```

- `proxy_connect_timeout` — time nginx waits to connect to gunicorn. Since it's a unix socket, 5s is generous; 1s would be fine.
- `proxy_send_timeout` — time nginx waits for gunicorn to accept a request body. Default 60s. Increase for large uploads.
- `send_timeout` — time nginx waits for the client to accept the response. Default 60s.

**[Optional]** — the defaults are fine for a small deployment. Increase `proxy_send_timeout` if uploads of large files time out.

### 6.3 Slow clients

If you expose this to the internet, slow clients (mobile on bad connections) can tie up connections. nginx's buffering mitigates this, but only up to the size of the buffer. For truly large responses to slow clients, you'd tune `proxy_buffers` and `proxy_buffer_size`.

**[Skip]** — you're unlikely to hit this. Gunicorn is protected by nginx's buffering already.

### 6.4 Keepalive to upstream

```nginx
upstream app_backend {
    server unix:<socket>;
    keepalive 8;
}
```

Plus, in the `location /`:

```nginx
proxy_http_version 1.1;
proxy_set_header Connection "";
```

**[Optional]** — keepalive connections between nginx and gunicorn avoid re-establishing a TCP connection per request. On a unix socket, the setup cost is already negligible, so the benefit is small. Add it if you measure high request rates and want the last few percent.

### 6.5 Client body size

Your config has:

```nginx
client_max_body_size 50M;
```

This should match your application's `MAX_UPLOAD_SIZE`. If a user tries to upload a file larger than 50MB, nginx rejects it before it reaches gunicorn. Match the two settings or nginx will reject uploads that Django would accept.

---

## 7. Rate limiting and abuse prevention

nginx can rate-limit at the IP level before requests reach Django. This is independent of — and layers on top of — Django's own throttling.

### 7.1 Basic rate limit

```nginx
# In the http {} block:
limit_req_zone $binary_remote_addr zone=perip:10m rate=10r/s;

# In the server {} block or a location:
limit_req zone=perip burst=20 nodelay;
limit_req_status 429;
```

This allows 10 requests per second per IP, with a burst of 20.

**[Optional]** — Django already has throttling. nginx-level limits are useful when:
- You want to reject floods before they consume Django workers.
- Your Django throttling is bypassable (e.g. it uses a cache backend that doesn't survive restarts).

At your scale, Django's throttling is sufficient. Add this only if you observe or anticipate abuse.

### 7.2 Connection limit

```nginx
limit_conn_zone $binary_remote_addr zone=perip:10m;

# In server {} or location {}:
limit_conn perip 20;
```

**[Skip]** — not needed at your scale.

### 7.3 Behind a reverse proxy

If you deploy behind another reverse proxy (cloudflare, a load balancer, etc.), `$binary_remote_addr` will be the proxy's IP, and rate limiting becomes useless. Use `$http_x_forwarded_for` instead — but only if you trust the proxy. In your current setup, there is no upstream proxy.

---

## 8. Logging

### 8.1 Access log format

nginx's default `combined` format is reasonable. For more informative logs:

```nginx
log_format main_ext '$remote_addr - $remote_user [$time_local] '
                    '"$request" $status $body_bytes_sent '
                    '"$http_referer" "$http_user_agent" '
                    'rt=$request_time uct="$upstream_connect_time" '
                    'uht="$upstream_header_time" urt="$upstream_response_time"';

access_log "<runtime>/nginx-access.log" main_ext;
```

**[Optional]** — the extended format adds upstream timing, which is useful when diagnosing "is this slow in Django or in nginx?" Add it if you find yourself asking that question.

### 8.2 Conditional logging

Skip logging for health checks:

```nginx
map $request_uri $loggable {
    default 1;
    ~^/api/v1/health/ 0;
}

access_log "<runtime>/nginx-access.log" combined if=$loggable;
```

**[Recommended]** if you monitor health checks frequently (e.g. from a load balancer). Otherwise, your log file grows with useless entries.

### 8.3 Log rotation

nginx writes to `~/.config/<app>/run/nginx-access.log` and `nginx-error.log`. Neither rotates. On a small deployment, these files grow slowly — a few MB per month of active use.

To rotate them, either:

1. Use `logrotate` with a user config (see below).
2. Add `access_log off;` for low-value endpoints to reduce volume.
3. Live with it — check the size every few months.

logrotate user config (place at `~/.config/logrotate.conf`):

```
~/.config/<app>/run/nginx-access.log {
    weekly
    rotate 8
    missingok
    notifempty
    compress
    copytruncate
}
```

And run manually or via a `systemd --user` timer:

```bash
logrotate -s ~/.config/<app>/run/logrotate.state ~/.config/logrotate.conf
```

**[Optional]** — worth doing only if you observe the log file growing past a few hundred MB.

---

## 9. Multiple sites / virtual hosts

If you eventually host a second app on the same machine, you have two options:

### 9.1 Separate ports

Add another `server {}` block on a different port. Both run under the same nginx. This is what you're effectively doing now if you compare against anything else.

### 9.2 SNI-based virtual hosts on the same port

Multiple certs, distinguished by hostname:

```nginx
server {
    listen 5443 ssl;
    server_name app1.example.com;
    ssl_certificate     /path/to/app1.pem;
    ssl_certificate_key /path/to/app1.key;
    # ...
}

server {
    listen 5443 ssl;
    server_name app2.example.com;
    ssl_certificate     /path/to/app2.pem;
    ssl_certificate_key /path/to/app2.key;
    # ...
}
```

**[Skip]** until you have a real hostname per app. With IP-only access, all requests have the same `Host` header (the IP) and nginx cannot route them differently.

---

## 10. HTTP → HTTPS redirect

Your current setup has no HTTP listener. If you want to redirect HTTP clients (e.g. someone typing the IP without `https://` in their browser), add:

```nginx
server {
    listen 80;
    server_name _;
    return 301 https://$host:5443$request_uri;
}
```

**[Skip]** unless you forward port 80 at the router. Without forwarding, no HTTP traffic reaches the server, so a listener on 80 does nothing.

If you do forward port 80 → some internal port, note that binding port 80 as a non-root user requires either:
- `CAP_NET_BIND_SERVICE` capability on the nginx binary (needs root to set once).
- A port ≥1024 and forwarding the external port 80 → internal high port.

The second option is simpler: forward external 80 → internal 8080, and add:

```nginx
server {
    listen 8080;
    server_name _;
    return 301 https://$host:5443$request_uri;
}
```

**[Optional]** — only if you actively want to catch plain-HTTP users.

---

## 11. Maintenance mode

Return a maintenance page without touching the app:

```nginx
server {
    listen 5443 ssl;
    # TLS config...

    location / {
        return 503;
    }

    error_page 503 /maintenance.html;
    location = /maintenance.html {
        root /path/to/static;
        internal;
    }
}
```

Or more surgically, disable specific paths:

```nginx
location /api/ {
    return 503 '{"error": "maintenance"}';
    add_header Content-Type application/json;
}
```

**[Optional]** — useful if you want a way to take the app down gracefully. Keep a copy of the maintenance config and swap files to enable/disable.

---

## 12. IP restrictions

Restrict access by source IP:

```nginx
location /admin/ {
    allow 192.168.1.0/24;
    allow 203.0.113.42;
    deny all;
    # ...
}
```

**[Optional]** — restricts `/admin/` to LAN or specific public IPs. Useful if you want admin access from home but not from arbitrary internet sources.

Careful: with `deny all`, users outside the allow-list get a 403 with no explanation. Test with a limited rule first.

---

## 13. Basic auth (staging / demo)

For a demo you want to protect from casual access without building a real login:

```bash
sudo htpasswd -c /etc/nginx/.htpasswd demo    # or use a user-owned path
```

```nginx
location / {
    auth_basic "Restricted";
    auth_basic_user_file /etc/nginx/.htpasswd;
    # ...
}
```

**[Optional]** — skip for production (the app has its own auth), but useful for staging or demos.

---

## 14. Real IP behind a proxy

If your deployment sits behind another reverse proxy (nginx → cloudflare → you), the `REMOTE_ADDR` nginx sees is the upstream proxy's IP, not the client's. Fix with:

```nginx
set_real_ip_from <trusted-proxy-cidr>;
real_ip_header X-Forwarded-For;
real_ip_recursive on;
```

**[Skip]** — your nginx is the frontmost layer. Only relevant if you add another proxy later.

**Warning:** do not set this unless you control the trusted proxy. Without validation, any client can spoof `X-Forwarded-For` and bypass IP-based access controls.

---

## 15. Websocket support

If you add websockets to the app later (channels, notifications, etc.):

```nginx
location /ws/ {
    proxy_pass http://app_backend;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_read_timeout 3600s;
}
```

**[Skip]** until you actually add websockets. Your current app doesn't use them.

---

## 16. Error pages

Custom error pages:

```nginx
error_page 404 /404.html;
error_page 500 502 503 504 /50x.html;

location = /404.html {
    root /path/to/static;
    internal;
}
```

**[Skip]** — your Django app serves its own error pages. nginx-level error pages only appear when nginx itself fails to reach gunicorn (502/503/504).

If you want a nicer 502 page than nginx's default, add one. It's mostly cosmetic.

---

## 17. Putting it all together — recommended additions

For your specific case, the additions with the best cost/benefit are:

```nginx
http {
    # ... existing directives ...

    # --- Recommended additions ---

    # Correct caching behavior for compressed responses
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 5;

    # Log format that helps diagnose slowness
    log_format main_ext '$remote_addr [$time_local] '
                        '"$request" $status $body_bytes_sent '
                        'rt=$request_time slow=$upstream_response_time';
    access_log "<runtime>/nginx-access.log" main_ext;

    # ... existing server block ...

    server {
        # ... existing location blocks ...

        # Explicit no-cache for index.html (SPA shell)
        location = / {
            proxy_pass http://app_backend;
            proxy_set_header Host              $host;
            proxy_set_header X-Real-IP         $remote_addr;
            proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            add_header Cache-Control "no-cache, must-revalidate" always;
        }

        # nosniff for static locations
        location /assets/ {
            alias "<frontend>/dist/assets/";
            access_log off;
            add_header Cache-Control "public, max-age=2592000, immutable" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location /static/ {
            alias "<backend>/staticfiles/";
            access_log off;
            add_header Cache-Control "public, max-age=2592000, immutable" always;
            add_header X-Content-Type-Options nosniff always;
        }

        location /media/ {
            alias "<backend>/media/";
            access_log off;
            add_header Cache-Control "public, max-age=604800" always;
            add_header X-Content-Type-Options nosniff always;
        }

        # Optional: restrict /admin/ to known IPs
        # location /admin/ {
        #     allow 192.168.1.0/24;
        #     allow <public-ip>;
        #     deny all;
        #     proxy_pass http://app_backend;
        #     ... proxy headers ...
        # }
    }
}
```

You'd add these to the launcher's generated config. Since the launcher rewrites the config on every start, edit the heredoc block in the launcher script — not the generated file, which is overwritten.

---

## 18. Configuration testing

Before applying any config change, validate:

```bash
nginx -t -c ~/.config/<app>/nginx.conf -p ~/.config/<app>/run
```

Prints `syntax is ok` and `test is successful` on a valid config, or the file and line of the error.

For a running nginx, reload without dropping connections:

```bash
nginx -s reload -c ~/.config/<app>/nginx.conf -p ~/.config/<app>/run
```

Note: with `daemon off;` in the config, `nginx -s reload` may not work as expected — the launcher runs nginx in the foreground under its own process tree. In practice, the cleanest approach is to Ctrl-C the launcher and restart it. The config is regenerated on start, so changes to the launcher script take effect immediately.

---

## 19. When to add complexity

The template above is close to the maximum worth having on a LAN deployment. Beyond that, the questions to ask before adding more are:

1. **Does the addition solve a problem I'm actually observing?** Not "could solve a problem I might have someday."
2. **Can I measure the benefit?** If you can't observe the before/after, it's decoration.
3. **What does the addition break if I get it wrong?** Configurations that make the app unreachable (CSP, HSTS, rate limiting with too-tight thresholds) are worse than configurations that just leave performance on the table.

The specific reason to keep the config small for this project: **every directive is a thing you have to remember exists six months from now.** A minimal config that works is more maintainable than a maximal config that mostly works.

The recommended set in §17 is deliberately short — 6 additions across 4 categories. Everything else in this document is documented so that if you need it later, you know it exists and roughly what it does.
