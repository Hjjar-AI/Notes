---
title: Self-Hosting a Flask Web App
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Self-Hosting a Flask Web App

This guide covers everything you need to know to host a Flask web application on your own computer with a static IP address — from development to a production-ready, secure deployment.

---

## Table of Contents

1. [Understanding the Big Picture](#1-understanding-the-big-picture)
2. [Prerequisites](#2-prerequisites)
3. [Preparing Your Flask Application for Production](#3-preparing-your-flask-application-for-production)
4. [Setting Up Your Local Network](#4-setting-up-your-local-network)
5. [Choosing a Domain Name (or Not)](#5-choosing-a-domain-name-or-not)
6. [Production WSGI Server: Gunicorn](#6-production-wsgi-server-gunicorn)
7. [Reverse Proxy: Nginx](#7-reverse-proxy-nginx)
8. [SSL/TLS with Let's Encrypt](#8-ssl-tls-with-lets-encrypt)
9. [Database: PostgreSQL with SQLAlchemy](#9-database-postgresql-with-sqlalchemy)
10. [Keeping Your App Running: systemd](#10-keeping-your-app-running-systemd)
11. [Security Best Practices](#11-security-best-practices)
12. [Monitoring and Logging](#12-monitoring-and-logging)
13. [Deployment Checklist](#13-deployment-checklist)
14. [Common Pitfalls and Troubleshooting](#14-common-pitfalls-and-troubleshooting)

---

## 1. Understanding the Big Picture

Before diving into commands, let's understand how all the pieces fit together.

### The Production Stack

```
Internet → Router (Port Forwarding) → Nginx (Port 80/443) → Gunicorn (Port 8000) → Flask App
```

| Layer | Component | What It Does |
|-------|-----------|--------------|
| **1** | Your Flask App | Your Python code with routes, forms, and business logic |
| **2** | Gunicorn | Production WSGI server that runs your Flask app |
| **3** | Nginx | Reverse proxy that handles static files, SSL termination, and load balancing |
| **4** | Router | Forwards external requests to your computer via port forwarding |
| **5** | Domain + SSL | Makes your site accessible via a memorable name with HTTPS |

### Static vs Dynamic Files: A Critical Distinction

**Static files** are the same for every user and never change:
- CSS files (`style.css`)
- JavaScript files (`app.js`)
- Images (`logo.png`)
- Fonts, favicons

**Dynamic files** change based on the user, time, or database content:
- User dashboards
- Search results
- Form submissions
- Any page that queries a database

**Why this matters:** Nginx serves static files directly, bypassing Python entirely. This makes your site 10-100x faster and frees up Gunicorn workers for dynamic requests.

---

## 2. Prerequisites

### Hardware & Network
- A computer that can run 24/7 (or at least when you want the site accessible)
- **Static public IP address** from your Internet Service Provider
- Administrative access to your router
- A domain name (optional but highly recommended for SSL)

### Software
- **Operating System**: Ubuntu 20.04/22.04/24.04 LTS (recommended) or Windows/macOS
- **Python 3.8+** with `pip` and `venv`
- **PostgreSQL** (for production database)
- **Nginx** (web server / reverse proxy)
- **Git** (for version control)

---

## 3. Preparing Your Flask Application for Production

### Project Structure

```
/var/www/myapp/
├── app/
│   ├── __init__.py          # App factory or main app
│   ├── models.py            # Database models
│   ├── forms.py             # WTForms
│   ├── routes.py            # View functions
│   └── templates/           # Jinja2 templates
├── static/                  # STATIC FILES (served by Nginx)
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│       └── logo.png
├── uploads/                 # USER-UPLOADED FILES (served by Nginx)
├── migrations/              # Alembic database migrations
├── wsgi.py                  # Entry point for Gunicorn
├── requirements.txt
├── .env                     # Environment variables (NEVER commit this!)
└── gunicorn.conf.py         # Gunicorn configuration (optional)
```

### Production-Ready Flask Configuration

Create `app/__init__.py`:

```python
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
from flask_talisman import Talisman
from werkzeug.middleware.proxy_fix import ProxyFix

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    
    # Load configuration from environment variables
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    # Security settings for production
    app.config['SESSION_COOKIE_SECURE'] = True
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['REMEMBER_COOKIE_SECURE'] = True
    app.config['REMEMBER_COOKIE_HTTPONLY'] = True
    
    # Trust proxy headers (critical when behind Nginx)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1, x_for=1)
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    
    # Security headers with Talisman
    Talisman(app, 
             content_security_policy={
                 'default-src': "'self'",
                 'style-src': "'self' 'unsafe-inline'",
                 'script-src': "'self'"
             })
    
    # Register routes
    from app import routes
    app.register_blueprint(routes.bp)
    
    return app
```

### WSGI Entry Point

Create `wsgi.py` in your project root:

```python
from app import create_app

app = create_app()
```

### Environment Variables (.env file)

```bash
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://username:password@localhost/dbname
FLASK_DEBUG=False
```

**Never commit `.env` to version control!** Add it to `.gitignore`.

### Requirements.txt

```
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
Flask-Migrate==4.0.5
Flask-WTF==1.1.1
Flask-Talisman==1.1.0
psycopg2-binary==2.9.7
gunicorn==21.2.0
python-dotenv==1.0.0
```

---

## 4. Setting Up Your Local Network

### Step 1: Assign a Static Local IP to Your Computer

Your computer needs a permanent address on your local network so your router always knows where to send traffic.

**Option A: DHCP Reservation (Recommended)**
1. Log into your router's admin panel (usually `192.168.1.1` or `192.168.0.1`)
2. Find the DHCP or LAN settings
3. Look for "DHCP Reservation" or "Static Lease"
4. Find your computer's MAC address and assign a fixed IP (e.g., `192.168.1.100`)
5. Save and reboot your router

**Option B: Manual Static IP**
- **Ubuntu**: Edit `/etc/netplan/` configuration
- **Windows**: Network Settings → Change adapter options → IPv4 properties
- **macOS**: System Preferences → Network → Advanced → TCP/IP

Choose an IP outside your router's DHCP range (often `192.168.1.100` to `192.168.1.200` is safe).

### Step 2: Configure Port Forwarding on Your Router

Port forwarding tells your router: "When traffic comes in on these ports, send it to my computer".

1. Log into your router's admin panel
2. Find **Port Forwarding**, **Virtual Server**, or **NAT** settings
3. Create these rules:

| Service | External Port | Internal Port | Internal IP Address | Protocol |
|---------|---------------|---------------|---------------------|----------|
| HTTP | 80 | 80 | 192.168.1.100 | TCP |
| HTTPS | 443 | 443 | 192.168.1.100 | TCP |

### Step 3: Configure Your Firewall

**Ubuntu (UFW)**:
```bash
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 22/tcp  # SSH (if needed)
sudo ufw enable
```

**Windows**: Create inbound rules in Windows Defender Firewall for ports 80 and 443.

---

## 5. Choosing a Domain Name (or Not)

### Option A: Use Your Static IP Directly

**Pros:** Free, no setup required
**Cons:** No SSL (HTTPS), hard to remember, looks unprofessional

### Option B: Free Domain Services

**DigitalPlat** (`.dpdns.org`, `.us.kg`):
- Full DNS control — you can use Cloudflare for free SSL
- Looks more professional than DuckDNS
- Requires GitHub authentication

**DuckDNS** (`yourname.duckdns.org`):
- Extremely simple setup
- Works with dynamic IPs
- Limited DNS control (can't use Cloudflare)
- Sometimes blocked by corporate networks

### Option C: Paid Domain ($3-15/year)

Cheap extensions:
- `.xyz` — $0.99 first year
- `.top` — $1.99/year
- `.site` — $2.99/year
- `.club` — $3.99/year
- `.com` — $10-15/year (most professional)

### Domain + SSL: The Recommended Path

If you're building something serious, **buy a domain** and set up SSL. It costs less than a coffee per month and gives you:
- 🔒 Green padlock (HTTPS)
- 📈 Better search engine ranking
- 🎯 Professional appearance
- 🔐 Modern browser features (geolocation, notifications, etc.)

### Pointing Your Domain to Your Static IP

1. Buy a domain from a registrar (Cloudflare, Namecheap, GoDaddy)
2. Go to DNS settings
3. Create an **A record**:
   - Name: `@` (or leave blank for root domain)
   - Value: Your static public IP address
   - TTL: 300 (5 minutes) or default
4. (Optional) Create a **CNAME record** for `www` pointing to your domain

---

## 6. Production WSGI Server: Gunicorn

**Never use Flask's development server (`app.run()`) in production.** It's single-threaded, slow, and insecure.

### Installing Gunicorn

```bash
cd /var/www/myapp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

### Testing Gunicorn Locally

```bash
# Test with 3 workers
gunicorn --workers 3 --bind 127.0.0.1:8000 wsgi:app
```

Visit `http://127.0.0.1:8000` to verify everything works.

### Gunicorn Configuration File

Create `gunicorn.conf.py`:

```python
import multiprocessing

bind = "127.0.0.1:8000"
workers = multiprocessing.cpu_count() * 2 + 1  # (2 × CPU cores) + 1
worker_class = "sync"
timeout = 120
graceful_timeout = 30
max_requests = 1000
max_requests_jitter = 100
preload_app = True

# Logging
accesslog = "/var/log/myapp/gunicorn-access.log"
errorlog = "/var/log/myapp/gunicorn-error.log"
loglevel = "info"
```

Run with the config file:
```bash
gunicorn -c gunicorn.conf.py wsgi:app
```

---

## 7. Reverse Proxy: Nginx

Nginx acts as a reverse proxy, handling static files and passing dynamic requests to Gunicorn.

### Installing Nginx

**Ubuntu**:
```bash
sudo apt update
sudo apt install nginx
sudo systemctl start nginx
sudo systemctl enable nginx
```

### Nginx Configuration

Create `/etc/nginx/sites-available/myapp`:

```nginx
server {
    listen 80;
    server_name your-domain.com;  # Or your static IP
    
    # Redirect HTTP to HTTPS (once SSL is set up)
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;
    
    # SSL certificates (added later with Certbot)
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
    
    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    
    # STATIC FILES - served directly by Nginx (no Python!)
    location /static/ {
        alias /var/www/myapp/static/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    # USER UPLOADS - served by Nginx with cache control
    location /uploads/ {
        alias /var/www/myapp/uploads/;
        expires off;
        add_header Cache-Control "private, no-cache";
    }
    
    # DYNAMIC REQUESTS - proxied to Gunicorn
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host $host;
        proxy_redirect off;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
    
    # Gzip compression for static files
    gzip on;
    gzip_types text/css application/javascript image/svg+xml;
    gzip_min_length 1000;
    gzip_comp_level 6;
}
```

### Enabling the Site

```bash
sudo ln -s /etc/nginx/sites-available/myapp /etc/nginx/sites-enabled/
sudo nginx -t  # Test configuration
sudo systemctl reload nginx
```

### Testing Nginx + Gunicorn

```bash
# Check if Nginx serves static files directly
curl -I http://localhost/static/css/style.css
# Should show "Server: nginx"

# Check if dynamic requests go to Flask
curl -I http://localhost/
# Should show "Server: nginx" (proxied to Gunicorn)
```

---

<a id="8-ssl-tls-with-lets-encrypt"></a>

## 8. SSL/TLS with Let's Encrypt

SSL is **mandatory** for production sites. Without it:
- Passwords and form data are sent in plain text
- Browsers show "NOT SECURE" warnings
- You can't use modern web features (geolocation, notifications, etc.)

Let's Encrypt provides **free SSL certificates** that are valid for 90 days and can be auto-renewed.

### Installing Certbot

```bash
sudo apt update
sudo apt install certbot python3-certbot-nginx
```

### Obtaining an SSL Certificate

```bash
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

Follow the prompts. Certbot will:
1. Verify you control the domain
2. Obtain the certificate
3. Automatically update your Nginx configuration

### Automatic Renewal

Let's Encrypt certificates expire after 90 days. Certbot installs a cron job or systemd timer for auto-renewal:

```bash
sudo systemctl status certbot.timer  # Check if renewal timer is active
```

To test renewal:
```bash
sudo certbot renew --dry-run
```

### Certificate Locations

After installation, certificates are stored at:
- Certificate: `/etc/letsencrypt/live/your-domain.com/fullchain.pem`
- Private key: `/etc/letsencrypt/live/your-domain.com/privkey.pem`

---

## 9. Database: PostgreSQL with SQLAlchemy

### Installing PostgreSQL

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### Creating a Database and User

```bash
sudo -u postgres psql
```

In the PostgreSQL shell:

```sql
CREATE DATABASE myapp;
CREATE USER myuser WITH PASSWORD 'secure_password_here';
GRANT ALL PRIVILEGES ON DATABASE myapp TO myuser;
\q
```

### Flask-SQLAlchemy Configuration

In your Flask app, the database URL should come from environment variables:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
```

In `.env`:
```
DATABASE_URL=postgresql://myuser:secure_password_here@localhost/myapp
```

### Installing psycopg2

```bash
pip install psycopg2-binary
```

### Database Migrations with Alembic

```bash
# Initialize migrations (first time only)
flask db init

# Create a migration after model changes
flask db migrate -m "description of changes"

# Apply migrations
flask db upgrade
```

### Connection Pooling

Gunicorn with multiple workers requires proper database connection management. SQLAlchemy handles this with connection pooling:

```python
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
}
```

### PostgreSQL vs SQLite for Production

| Feature | SQLite | PostgreSQL |
|---------|--------|------------|
| Concurrent users | < 10 | Unlimited |
| Data integrity | Good | Excellent |
| Scalability | Limited | High |
| Backup | File copy | `pg_dump` |
| **Recommendation** | Development only | Production |

---

## 10. Keeping Your App Running: systemd

systemd ensures your Gunicorn process:
- Starts automatically when the server boots
- Restarts if it crashes
- Runs in the background

### Creating the systemd Service File

Create `/etc/systemd/system/myapp.service`:

```ini
[Unit]
Description=Gunicorn instance for my Flask app
After=network.target postgresql.service

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/myapp
Environment="PATH=/var/www/myapp/venv/bin"
Environment="SECRET_KEY=your-secret-key"
Environment="DATABASE_URL=postgresql://myuser:password@localhost/myapp"
Environment="FLASK_DEBUG=False"
ExecStart=/var/www/myapp/venv/bin/gunicorn -c /var/www/myapp/gunicorn.conf.py wsgi:app
ExecReload=/bin/kill -s HUP $MAINPID
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Security note:** Storing secrets in the service file is not ideal. Use a `.env` file and load it:

```ini
EnvironmentFile=/var/www/myapp/.env
```

### Enabling and Starting the Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable myapp
sudo systemctl start myapp
sudo systemctl status myapp  # Check if running
```

### Useful systemd Commands

```bash
# View logs
sudo journalctl -u myapp -f

# Restart after code changes
sudo systemctl restart myapp

# Stop the app
sudo systemctl stop myapp
```

---

## 11. Security Best Practices

### Application Security

1. **Never use `debug=True` in production**
2. **Use a strong SECRET_KEY**:
   ```bash
   python3 -c 'import secrets; print(secrets.token_hex(32))'
   ```
3. **Enable CSRF protection** on all forms (Flask-WTF does this)
4. **Validate all user input** — never trust anything from the client
5. **Use parameterized queries** (SQLAlchemy ORM does this automatically)
6. **Set secure cookie flags**:
   ```python
   SESSION_COOKIE_SECURE = True
   SESSION_COOKIE_HTTPONLY = True
   ```
7. **Implement rate limiting** on login and form endpoints (Flask-Limiter)

### Server Security

1. **Keep your system updated**:
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
2. **Configure UFW firewall** (allow only necessary ports)
3. **Disable root login** over SSH
4. **Use a non-root user** for running the app (`www-data`)
5. **Set proper file permissions**:
   ```bash
   sudo chown -R www-data:www-data /var/www/myapp
   sudo chmod 750 /var/www/myapp
   ```

### User-Uploaded Files

1. **Validate file types** (whitelist approach):
   ```python
   ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf'}
   ```
2. **Limit file size**:
   ```nginx
   client_max_body_size 10M;
   ```
3. **Store files outside the web root** or use `X-Accel-Redirect`
4. **Scan uploads for malware** (ClamAV optional)
5. **Generate random filenames** to prevent path traversal attacks

---

## 12. Monitoring and Logging

### Application Logging

Configure Flask to log to files:

```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    handler = RotatingFileHandler('/var/log/myapp/app.log', 
                                   maxBytes=10485760, 
                                   backupCount=10)
    handler.setLevel(logging.INFO)
    app.logger.addHandler(handler)
```

### Log Rotation

Create `/etc/logrotate.d/myapp`:

```
/var/log/myapp/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 640 www-data www-data
    sharedscripts
    postrotate
        systemctl reload myapp > /dev/null 2>&1 || true
    endscript
}
```

### Monitoring Commands

```bash
# Check if app is running
sudo systemctl status myapp

# View application logs
sudo journalctl -u myapp -f
sudo tail -f /var/log/myapp/app.log

# View Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# Check database logs
sudo tail -f /var/log/postgresql/postgresql-*.log

# Monitor system resources
htop
```

---

## 13. Deployment Checklist

### Before Going Live

- [ ] **Code ready**: All routes tested, forms working, database models defined
- [ ] **Static files**: CSS, JS, images in `/static/` folder
- [ ] **Environment variables**: `.env` file with `SECRET_KEY` and `DATABASE_URL`
- [ ] **Requirements**: `requirements.txt` up to date

### Server Setup

- [ ] Install Python, pip, venv
- [ ] Install PostgreSQL and create database/user
- [ ] Install Nginx
- [ ] Clone/copy application to `/var/www/myapp`
- [ ] Create Python virtual environment
- [ ] Install dependencies from `requirements.txt`
- [ ] Run database migrations: `flask db upgrade`

### WSGI & Reverse Proxy

- [ ] Test Gunicorn: `gunicorn --bind 127.0.0.1:8000 wsgi:app`
- [ ] Configure Gunicorn (`gunicorn.conf.py`)
- [ ] Create systemd service file (`/etc/systemd/system/myapp.service`)
- [ ] Enable and start service: `sudo systemctl enable myapp && sudo systemctl start myapp`
- [ ] Configure Nginx (`/etc/nginx/sites-available/myapp`)
- [ ] Enable Nginx site: `sudo ln -s /etc/nginx/sites-available/myapp /etc/nginx/sites-enabled/`
- [ ] Test Nginx config: `sudo nginx -t`
- [ ] Reload Nginx: `sudo systemctl reload nginx`

### SSL & Domain

- [ ] Point domain A record to your static IP
- [ ] Install Certbot: `sudo apt install certbot python3-certbot-nginx`
- [ ] Obtain SSL certificate: `sudo certbot --nginx -d your-domain.com`
- [ ] Test SSL: Visit `https://your-domain.com`
- [ ] Verify auto-renewal: `sudo systemctl status certbot.timer`

### Security

- [ ] Firewall configured (UFW or Windows Firewall)
- [ ] `DEBUG=False` in environment
- [ ] Strong `SECRET_KEY` set
- [ ] CSRF protection enabled
- [ ] Session cookies set to secure
- [ ] File upload restrictions in place
- [ ] Rate limiting configured (if needed)

### Testing

- [ ] Visit site from local network: `http://your-local-ip`
- [ ] Visit site from internet: `https://your-domain.com`
- [ ] Test all forms (submit data, verify database)
- [ ] Test static files load correctly
- [ ] Check SSL certificate: `https://www.ssllabs.com/ssltest/`

### Backup

- [ ] Set up database backup: `pg_dump myapp > backup.sql`
- [ ] Create cron job for automated backups
- [ ] Back up application code and static files

---

## 14. Common Pitfalls and Troubleshooting

### "Connection Refused"

| Cause | Solution |
|-------|----------|
| Gunicorn not running | `sudo systemctl status myapp` |
| Wrong port | Check Gunicorn binds to `127.0.0.1:8000` |
| Firewall blocking | `sudo ufw allow 8000` (test only) |
| Nginx not running | `sudo systemctl status nginx` |

### "502 Bad Gateway"

| Cause | Solution |
|-------|----------|
| Gunicorn crashed | Check logs: `sudo journalctl -u myapp -f` |
| Nginx can't reach Gunicorn | Check `proxy_pass` URL in Nginx config |
| Wrong socket/port | Verify Gunicorn binds to `127.0.0.1:8000` |

### "403 Forbidden" (Static Files)

| Cause | Solution |
|-------|----------|
| File permissions | `sudo chmod 644 /var/www/myapp/static/*` |
| Wrong alias path | Check `alias` in Nginx `location /static/` block |
| SELinux enabled | `sudo setenforce 0` (temporary) |

### "CSRF Token Missing"

| Cause | Solution |
|-------|----------|
| Missing `{{ form.csrf_token }}` | Add to every form template |
| Session expired | Increase `PERMANENT_SESSION_LIFETIME` |
| HTTPS mixed content | Ensure all requests use HTTPS |

### "Database Connection Failed"

| Cause | Solution |
|-------|----------|
| PostgreSQL not running | `sudo systemctl start postgresql` |
| Wrong credentials | Check `DATABASE_URL` in `.env` |
| Database doesn't exist | Create it: `sudo -u postgres createdb myapp` |
| Connection pool exhausted | Increase `pool_size` in SQLAlchemy config |

### "SSL Certificate Expired"

```bash
# Force renewal
sudo certbot renew --force-renewal

# Check certificate status
sudo certbot certificates
```

### "Port 80/443 Already in Use"

```bash
# Find what's using the port
sudo lsof -i :80
sudo lsof -i :443

# Stop conflicting service
sudo systemctl stop apache2  # if using Apache
```

---

## Final Thoughts

You now have everything you need to deploy a production-ready Flask application on your own hardware. The key takeaways:

1. **Never use Flask's dev server in production** — use Gunicorn
2. **Nginx serves static files** — this makes your site fast
3. **SSL is mandatory** — Let's Encrypt makes it free
4. **Use environment variables** — never hardcode secrets
5. **systemd keeps your app running** — even after crashes or reboots
6. **PostgreSQL over SQLite** for any real production use
7. **A domain name is worth the small cost** — it enables SSL and looks professional

The setup might seem complex, but each piece serves a specific purpose. Once configured, you'll have a robust, secure, and professional web application running from your own computer.

Good luck with your Flask deployment! 🚀
