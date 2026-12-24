# Nginx essentials

Short notes condensed from saved copies of the nginx.org and F5 documentation. For full detail, read the [official nginx documentation](https://nginx.org/en/docs/). Start with the [practical reverse proxy guide](nginx-reverse-proxy-practical-guide.md).

## Install from the official nginx.org repository (Ubuntu)

The distribution package (`sudo apt install nginx`) is the simple option. For nginx.org packages, follow these steps. Check the current signing key fingerprint on nginx.org first.

Install the prerequisites:

    sudo apt install curl gnupg2 ca-certificates lsb-release ubuntu-keyring

Import an official nginx signing key so apt could verify the packages authenticity. Fetch the key:

    curl https://nginx.org/keys/nginx_signing.key | gpg --dearmor \
        | sudo tee /usr/share/keyrings/nginx-archive-keyring.gpg >/dev/null

Verify that the downloaded file contains the proper key:

    gpg --dry-run --quiet --no-keyring --import --import-options import-show /usr/share/keyrings/nginx-archive-keyring.gpg

The output should contain the full fingerprint 573BFD6B3D8FBC641079A6ABABF5BD827BD9BF62 as follows:

    pub   rsa2048 2011-08-19 [SC] [expires: 2027-05-24]
          573BFD6B3D8FBC641079A6ABABF5BD827BD9BF62
    uid                      nginx signing key <signing-key@nginx.com>

Note that the output can contain other keys used to sign the packages.

To set up the apt repository for stable nginx packages, run the following command:

    echo "deb [signed-by=/usr/share/keyrings/nginx-archive-keyring.gpg] \
    https://nginx.org/packages/ubuntu `lsb_release -cs` nginx" \
        | sudo tee /etc/apt/sources.list.d/nginx.list

If you would like to use mainline nginx packages, run the following command instead:

    echo "deb [signed-by=/usr/share/keyrings/nginx-archive-keyring.gpg] \
    https://nginx.org/packages/mainline/ubuntu `lsb_release -cs` nginx" \
        | sudo tee /etc/apt/sources.list.d/nginx.list

Set up repository pinning to prefer our packages over distribution-provided ones:

    echo -e "Package: *\nPin: origin nginx.org\nPin: release o=nginx\nPin-Priority: 900\n" \
        | sudo tee /etc/apt/preferences.d/99nginx

To install nginx, run the following commands:

    sudo apt update
    sudo apt install nginx

## How a request picks a server block

- nginx first matches the listen address and port, then compares the `Host` header with `server_name`.
- Name match order: exact name, longest leading wildcard (`*.example.org`), longest trailing wildcard (`mail.*`), then the first matching regular expression.
- With no match, the `default_server` for that port handles the request (the first block if none is marked).
- To drop requests with unknown host names, add a catch-all:

```nginx
server {
    listen 80 default_server;
    server_name "";
    return 444;
}
```

## Locations and static files

- The longest matching prefix location is remembered, then regular expressions are checked in order; the first matching one wins. `=` is an exact match and `^~` skips the regex check.
- `root` appends the whole request URI to the path. `alias` replaces the location prefix.
- `try_files $uri $uri/ /index.html;` gives a single-page app its fallback.
- `sendfile on; tcp_nopush on;` speeds up file delivery.

## Process control

- `nginx -t` tests the configuration. `nginx -s reload | reopen | quit | stop` signals the master process.
- A reload starts new workers and lets old ones finish their requests. An invalid configuration leaves the old one running.
- After rotating log files, send `reopen` (the `USR1` signal).
- nginx picks the best connection method for the platform (`epoll` on Linux), so `use` rarely needs setting.

## HTTPS

- The certificate file must hold the server certificate first, followed by the intermediate chain.
- `ssl_session_cache shared:SSL:10m;` with `keepalive_timeout` reduces repeated handshakes.
- One server block can serve both protocols: `listen 80; listen 443 ssl;`.
- Self-signed certificates are covered in the [workstation deployment guide](../deployment/django-spa-workstation/README.md) and [self-signed certificates](../../backend/security/self-signed-certificates.md).

## Caching controls

- `proxy_cache_path` (in `http`) sets the location, `keys_zone`, `max_size` and `inactive`.
- `proxy_cache_key`, `proxy_cache_valid`, `proxy_cache_min_uses` and `proxy_cache_methods` control what is cached and for how long.
- `proxy_cache_bypass` skips the cached copy; `proxy_no_cache` prevents saving one. Use both for authenticated or personal responses.
- `proxy_cache_purge` is an NGINX Plus feature.

## Django through uWSGI

Use `uwsgi_pass` for the uwsgi protocol (`proxy_pass` is for HTTP). Illustrative server command:

```bash
uwsgi \
    --chdir=/var/django/projects/myapp \
    --module=myapp.wsgi:application \
    --env DJANGO_SETTINGS_MODULE=myapp.settings \
    --master --pidfile=/usr/local/var/run/uwsgi/project-master.pid \
    --socket=127.0.0.1:29000 \
    --processes=5 \
    --uid=505 --gid=505 \
    --harakiri=20 \
    --max-requests=5000 \
    --vacuum \
    --daemonize=/usr/local/var/log/uwsgi/myapp.log
```

```nginx
http {
    # ...
    upstream django {
        server 127.0.0.1:29000;
    }

    server {
        listen      80;
        server_name myapp.example.com;
        root        /var/www/myapp/html;

        location / {
            index index.html;
        }

        location /static/  {
            alias /var/django/projects/myapp/static/;
        }

        location /main {
            include     /etc/nginx/uwsgi_params;
            uwsgi_pass  django;
            uwsgi_param Host $host;
            uwsgi_param X-Real-IP $remote_addr;
            uwsgi_param X-Forwarded-For $proxy_add_x_forwarded_for;
            uwsgi_param X-Forwarded-Proto $http_x_forwarded_proto;
        }
    }
}
```

[Nginx index](README.md)
