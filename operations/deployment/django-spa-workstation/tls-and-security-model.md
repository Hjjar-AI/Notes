# TLS certificates and security model

[Django and SPA deployment on a workstation](README.md)

## 4. TLS certificates: four options

Four options, in increasing order of security and setup cost.

### 4.1 Option A — Self-signed certificate

**Use when:** the app is reachable only from loopback or a trusted LAN,
and the browser warning is acceptable.

**Generate once:**

```bash
mkdir -p <project-root>/backend/cert/<name>
PUBLIC_IP="203.0.113.42"     # or your LAN IP if LAN-only

openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \
    -keyout <project-root>/backend/cert/<name>/<name>.key \
    -out    <project-root>/backend/cert/<name>/<name>.pem \
    -subj   "/CN=$PUBLIC_IP" \
    -addext "subjectAltName=IP:$PUBLIC_IP"

chmod 600 <project-root>/backend/cert/<name>/<name>.key
chmod 644 <project-root>/backend/cert/<name>/<name>.pem
```

**The `subjectAltName` extension is required.** Modern browsers ignore
the `CN` field for IP addresses; without a matching SAN entry, the
browser refuses the cert outright rather than offering "proceed anyway".

**Verify:**

```bash
openssl x509 -in <name>.pem -noout -text | grep -A1 "Subject Alternative"
# Expected: IP Address:203.0.113.42
```

**Browser behaviour:**

| Browser | Warning frequency | Can be made permanent? |
|---|---|---|
| Firefox | Once per (host, port) | Yes |
| Chrome / Edge / Brave | Every session | No, not for IPs |
| Safari | Every session | No |
| Mobile Chrome | Every session | No |

**Do not commit the private key.** Add `backend/cert/` to `.gitignore`.

### 4.2 Option B — Let's Encrypt with a dynamic hostname

**Use when:** you want zero browser warning and can accept external
dependencies.

Services like [sslip.io](https://sslip.io) map a hostname like
`203-0-113-42.sslip.io` to the IP `203.0.113.42`. Let's Encrypt can
then issue a real cert for that hostname, which browsers trust.

**What travels where:**

| Traffic | Destination | Retention |
|---|---|---|
| DNS lookup of the hostname | sslip.io (external) | Short, unspecified |
| HTTP-01 challenge from LE | Your server on port 80 | ~90 days of logs at LE |
| Certificate issuance record | Public CT logs | Permanent |
| Your application traffic | Only client ↔ your server | N/A |

**Prerequisites:** port 80 reachable from the public internet during
issuance and each renewal (every 60–90 days). Requires a stable public
IP — if the IP changes, the hostname stops resolving and renewal fails.

**Setup sketch:**

```bash
sudo apt install certbot
sudo certbot certonly --standalone -d 203-0-113-42.sslip.io
# Certs land in /etc/letsencrypt/live/...
```

Point nginx at `/etc/letsencrypt/live/<host>/fullchain.pem` and
`privkey.pem`. This requires the launcher to run with read access to
`/etc/letsencrypt/live/`, which typically means root or a group with
those permissions. Adjust the launcher accordingly.

### 4.3 Option C — Real domain + Let's Encrypt

**Use when:** you want zero warning, an IP-independent hostname, and
can spend ~$10/year.

Identical mechanics to Option B, but the hostname doesn't encode the
IP, so IP changes don't break the cert. Requires owning the domain.

### 4.4 Option D — Internal CA

**Use when:** you control all client machines and want full
independence from external services.

Generate a root CA, install it in every client's trust store once, and
issue leaf certs from it. No sslip.io, no Let's Encrypt, no CT log.

**Cost:** you become the CA. If the root private key leaks, every client
that trusted it is compromised. Rotating means redistributing a new root
to every machine.

### 4.5 Comparison

| | Self-signed | sslip.io + LE | Real domain + LE | Internal CA |
|---|---|---|---|---|
| Browser warning | Yes | No | No | No |
| External dependency | None | High | Medium | None |
| Requires port 80 open | No | Yes (renewal) | Yes (renewal) | No |
| Client machine setup | Click-through | None | None | Install root cert |
| Survives IP change | Yes (regenerate) | No | Yes | Yes |
| Setup effort | 5 minutes | 30 minutes | 30 minutes + purchase | Hours |
| Public-internet safe | Partial (see §10) | Yes | Yes | Yes |

**Recommendation by use case:**

- Loopback / trusted LAN only → **Option A**
- Public internet, casual/small scale → **Option B**
- Public internet, permanent → **Option C**
- Enterprise / air-gapped → **Option D**

## 10. Security model reference

### 10.1 What each layer provides

| | Plain HTTP | Self-signed HTTPS | Real-cert HTTPS |
|---|---|---|---|
| Passive sniffing (tcpdump on a switch port) | Exposed | Protected | Protected |
| Active MITM (ARP spoof, DNS hijack, rogue AP) | Exposed | Exposed (user clicks through) | Protected |
| Server authentication | None | None | Yes |
| Wire encryption | None | Yes | Yes |

### 10.2 Why self-signed doesn't stop active MITM

TLS authenticates the server by verifying the certificate chains to a
trusted root. Self-signed certs have no chain. The browser cannot
distinguish "the legitimate server's self-signed cert" from "an
attacker's self-signed cert" — both produce the same warning. When the
user clicks through, they accept whatever cert was presented.

An attacker who can intercept traffic can present their own cert,
terminate TLS at their end, and forward traffic to the real server.
All traffic — including credentials and session cookies — is visible
to them in plaintext.

### 10.3 Threat-model matrix by network position

| Access path | Realistic passive attacker | Realistic active attacker | Verdict |
|---|---|---|---|
| Loopback (`127.0.0.1`) | The user's own account | Same | HTTPS adds nothing over HTTP |
| Trusted LAN (wired corporate) | Anyone with switch access | Rare: requires spoofing + skill | Self-signed is a meaningful improvement |
| Untrusted LAN (public Wi-Fi) | Common | Common | Self-signed is barely adequate |
| Public internet | ISP, backbone, transit AS | Same actors, more tooling | Self-signed is insufficient |

### 10.4 Choosing based on exposure

- **Loopback only:** self-signed and plain HTTP are equivalent. Pick
  whichever is simpler to operate.
- **Trusted LAN only:** self-signed is worth the setup cost. Real cert
  is nicer but not required.
- **Untrusted LAN or public internet:** get a real cert. The setup
  cost is finite; the exposure is not.

### 10.5 What lives behind the TLS boundary

Once a request reaches the application, the following data is present
in plaintext within the server process and in the WSGI hop between
nginx and gunicorn:

- Login credentials submitted in the request body
- Session cookies in request headers
- All application data (database queries, file reads)

The unix socket between nginx and gunicorn is local-only and mode
`0600`, so this is not a boundary an external attacker can cross. It
is not "encrypted end-to-end" in the sense that a WAF or load balancer
might insert itself, but for a single-machine deployment it is safe.
