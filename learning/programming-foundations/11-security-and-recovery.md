# Guide 11: Security and Recovery

[Programming foundations](README.md) · [Learning and research](../README.md)

Security lowers the chance of trouble. Recovery limits the damage when it happens anyway. You need both.

## Contents

1. Think like this
2. Secrets
3. Your own accounts
4. Untrusted input
5. File uploads
6. Server and web settings
7. Dependencies
8. Android
9. Working safely with AI tools
10. Personal data
11. Backups
12. Recovery playbooks
13. After an incident
14. Checklist

---

## 1. Think like this

Ask three questions:

1. What do I have that matters? (user data, passwords, money, the server, my signing key)
2. Who could misuse it? (bots scanning the internet, a curious user, a lost laptop, me by mistake)
3. What is the cheapest protection, and how would I recover?

Public servers get scanned by bots soon after they appear. "Nobody knows my app" is not protection.

## 2. Secrets

A secret is anything that gives access: passwords, API keys, tokens, signing keys, SSH private keys.

- Keep them in environment variables or a secret store, not in code.
- Add `.env` to `.gitignore` and use `chmod 600`.
- Use different secrets for development and production.
- Give each key the smallest permissions and set spending limits.
- Anything in an APK or a web build is public. Call paid APIs **from your server**.

Make a strong random value:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(48))"
```

### If a secret leaks

1. Revoke or change it now.
2. Check the provider's logs and bills.
3. Remove it from code.
4. Find how it leaked and close that.
5. Then clean Git history if useful.

## 3. Your own accounts

An attacker who gets your GitHub or email account gets everything.

- A password manager, with a unique password per account.
- Two-factor login on email, GitHub, domain registrar, hosting and Google Play.
- Save the recovery codes somewhere offline.
- Lock your computer and encrypt its disk.

## 4. Untrusted input

Treat everything from outside as untrusted: forms, URLs, headers, files, app requests and other services.

Validate on the server: type, length, range and allowed values.

### SQL injection

Use the ORM or placeholders. See [guide 4](04-databases-and-sql.md).

### Cross-site scripting

Let Vue and Django escape text. Avoid `v-html` and `|safe` for user content.

### Command injection

```python
import subprocess

host = "example.com"

# DANGEROUS if host comes from a user:
#   subprocess.run(f"ping -c 1 {host}", shell=True)

# SAFER: a list, no shell. Also check host against what you allow.
subprocess.run(["ping", "-c", "1", "--", host], timeout=5)
```

### Path traversal

A name like `../../etc/passwd` tries to escape your folder.

```python
from pathlib import Path

BASE = Path("/srv/myapp/files").resolve()


def safe_path(name):
    target = (BASE / name).resolve()
    if not target.is_relative_to(BASE):
        raise PermissionError("outside the allowed folder")
    return target
```

### Server fetching URLs

If your server downloads a URL that a user gives, they may aim it at internal services. Allow only the hosts you expect.

## 5. File uploads

```python
import secrets
from pathlib import Path

from flask import Flask, jsonify, request

UPLOAD_DIR = Path("uploads")
ALLOWED = {".png", ".jpg", ".jpeg", ".pdf"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024    # 5 MB


@app.post("/api/upload")
def upload():
    file = request.files.get("file")
    if file is None or not file.filename:
        return jsonify(error="file is required"), 400
    suffix = Path(file.filename).suffix.lower()
    if suffix not in ALLOWED:
        return jsonify(error="file type not allowed"), 415
    UPLOAD_DIR.mkdir(exist_ok=True)
    name = secrets.token_hex(16) + suffix
    file.save(UPLOAD_DIR / name)
    return jsonify(name=name), 201
```

- Require login in a real app ([guide 5](05-login-and-permissions.md)).
- Never use the user's file name as the path.
- The extension does not prove the content. Check the content too when it matters.
- Store uploads outside your code folder, and never let the server execute them.
- Private files must be served through a permission check.

## 6. Server and web settings

- HTTPS for everything public.
- Debug off.
- Only needed ports open. SSH with keys.
- Database not reachable from the internet.
- The app runs as a limited user.
- Automatic security updates.
- Rate limits on login and expensive actions.

Helpful headers in the Nginx `server` block:

```nginx
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "DENY" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
```

If a `location` block has its own `add_header`, it does not inherit these. Repeat them there.

A simple Nginx rate limit (the first line goes outside `server`):

```text
limit_req_zone $binary_remote_addr zone=login:10m rate=5r/m;

location = /api/login {
    limit_req zone=login burst=5 nodelay;
    limit_req_status 429;
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

## 7. Dependencies

Every package is someone else's code running with your permissions.

- Check the exact name. Look-alike and AI-invented names can be traps.
- Check who maintains it, how widely it is used and when it was updated.
- Be careful with releases that are only days old.
- Commit lock files and pin versions.
- Run `pip-audit` and `npm audit` regularly.
- Remove what you don't use.
- Update in small steps, with tests.

## 8. Android

- No API secrets in the app.
- Keep `android:exported="false"` unless another app must reach the component. Launcher activities are exported on purpose.
- Use HTTPS. Allow cleartext only for specific local addresses, ideally only in debug builds.
- Never accept all certificates.
- Ask for as few permissions as possible.
- Treat data from intents and deep links as untrusted.
- In a `WebView`, don't enable JavaScript bridges for pages you don't control.
- Code shrinking makes reading harder. It is not security.
- Back up the signing or upload key.

## 9. Working safely with AI tools

- Don't give an AI agent production passwords or direct access to production data.
- Let it work on a copy, in a branch.
- Read commands before approving them, especially installs, deletes and anything with `sudo`.
- Web pages, issues and README files can contain instructions aimed at AI tools. Be suspicious when an agent suddenly wants to do something unrelated.
- Check what your AI tool sends and stores before using it with private code or user data.

## 10. Personal data

- Collect only what you need.
- Say what you collect and why.
- Let users delete their account and data.
- Delete old data you no longer need.
- Keep personal data out of logs and test databases.
- Privacy laws, such as the GDPR in Europe, may apply. Check before launching an app that holds personal data.

## 11. Backups

**The 3-2-1 rule:** three copies, on two kinds of storage, one somewhere else.

| Back up | Notes |
|---|---|
| Database | Daily or more often |
| Uploaded files | They are not in the database |
| `.env` and server config | Store encrypted |
| Code | Git with a remote |
| Android keystore and passwords | Lose it and you may be unable to update your app |

`backup.sh` for SQLite and uploads:

```bash
#!/usr/bin/env bash
set -euo pipefail
umask 077

APP=/srv/myapp
OUT=/srv/backups
STAMP=$(date +%F-%H%M)

mkdir -p "$OUT"
sqlite3 "$APP/db.sqlite3" ".backup $OUT/db-$STAMP.db"
if [ -d "$APP/uploads" ]; then
    tar -czf "$OUT/uploads-$STAMP.tar.gz" -C "$APP" uploads
fi
find "$OUT" -type f -mtime +14 -delete
```

Use a folder that holds **only** backups, because old files in it are deleted. Schedule it with cron ([guide 6](06-linux-basics.md)), and copy the results off the machine, encrypted.

**Test a restore** every few months:

```bash
sqlite3 db-copy.db "PRAGMA integrity_check;"
sqlite3 db-copy.db ".tables"
```

Then point a test copy of the app at it and log in.

## 12. Recovery playbooks

### A deploy broke the app

1. Read the logs.
2. Return to the last good version ([guide 8](08-deployment-and-networking.md)).
3. If a migration is involved, think before restoring: you would lose newer data.

### Data was deleted

1. Stop the app so nothing more changes.
2. Copy the current database aside.
3. Restore a backup to a **separate** file.
4. Copy back what is missing, or switch to the backup.

Restoring SQLite:

```bash
sudo systemctl stop myapp
cp db.sqlite3 db.broken.sqlite3
cp /srv/backups/CHOSEN-BACKUP.db db.sqlite3
sudo chown www-data:www-data db.sqlite3
sudo systemctl start myapp
```

If files named `db.sqlite3-wal` or `db.sqlite3-shm` exist, move them aside too while the app is stopped, so old changes are not applied to the restored file.

### The server may be hacked

1. Cut it off from the internet or shut down public access.
2. Keep a copy of disk and logs if you can.
3. Don't trust the machine. Build a **new** one from clean sources.
4. Change every secret, from a clean computer.
5. Restore data from a backup made before the break-in, and check it.
6. Tell affected users, and check your legal duties.

### I lost my signing key

If your app uses Play App Signing and you lost the **upload** key, you can request a reset in Play Console. If you sign and distribute APKs yourself, there is usually no way back: users must install a new app.

### Disk is full

```bash
df -h
sudo du -xh / --max-depth=1 | sort -h
sudo journalctl --vacuum-time=14d
```

Know what a file is before deleting it.

### Locked out

- SSH: use your hosting provider's web console.
- Django admin: `python manage.py changepassword USERNAME`.

## 13. After an incident

Write it down, without blaming:

```markdown
## What happened
## When noticed, and how
## Impact
## Cause
## What fixed it
## What will prevent it, or detect it sooner
```

## 14. Checklist

- [ ] Two-factor login on my important accounts
- [ ] No secrets in Git, APK or web build
- [ ] Server checks input, login and ownership
- [ ] Debug off, HTTPS on, few open ports
- [ ] Dependencies checked and updated
- [ ] Automatic backups, with a copy elsewhere
- [ ] A restore has been tested
- [ ] Signing key backed up
- [ ] I know what to do first in an incident

## Go deeper

- [OWASP Top 10 2025](../../backend/security/owasp-top-10-2025-guide.md)
- [History rewrites and secret cleanup](../../git/history-rewrites-and-secret-cleanup.md)
- [Durable writes and offline recovery](../../verification-and-recovery/durable-writes-and-offline-recovery.md)
- [Encrypted backups, format and recovery](../../verification-and-recovery/encrypted-backups-format-and-recovery-design.md)
- [Legal and selling preparation](../../agent-workflows/prompts/security-and-compliance/legal-and-selling-preparation.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. The incident advice was checked against the OWASP Top 10 2025 and the library's secret-cleanup guide; no incident was reproduced here. Source-only review: nothing in it was executed end to end on the target stack.
