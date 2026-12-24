# Home server with a static IP and self-signed HTTPS

For a small app with no domain name. A domain with a publicly trusted certificate is better when you can get one, because it removes all the manual trust steps.

## Render, review, then activate

Have a script write the Nginx configuration, systemd units, timer lines, an environment fragment and the certificate into an ignored review folder. It should refuse to overwrite an existing folder, never replace `.env` and start nothing. Then, after reading the files:

1. Create the public directories for static files and downloads, owned by the service account and readable by Nginx. Nothing private goes there.
2. Merge the environment fragment into `.env` (mode 600). Production: debug off, HTTPS only, explicit allowed host and trusted CSRF origin.
3. Check before activating: `nginx -t`, `systemd-analyze verify`, and the framework's deployment check.
4. Enable the service and the scheduled workers. Add cron lines without replacing existing ones.

## Certificate

The certificate needs the IP address as a Subject Alternative Name. Keep the private key mode 600 and never distribute it. Share the public certificate and its fingerprint through a trusted channel. Plan renewal before expiry, including an update of any app that pins it. See [self-signed certificates](../../backend/security/self-signed-certificates.md).

## Network and services

- Forward only 443, plus 80 for the redirect. Secure your SSH access before changing firewall rules.
- Never expose the application server port, the database or a development server.
- Check reachability from a different network: ISP restrictions and address stability cannot be seen from inside.
- Test real email delivery and push notifications separately. Source code cannot prove delivery.

## Updates and recovery

Back up and verify, stop the API and scheduled writers, note the running commit, update, check configuration and restart. Do not load old data into a live server without replaying later deletions.

*From project documents supplied on 23 December 2026; not re-tested here. The source project had not run this against a real IP, Nginx or public HTTPS.*

[Operations index](../README.md)
