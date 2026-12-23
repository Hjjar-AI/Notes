# Server hardening checklist

A prioritized checklist for a Linux server that runs a web application. Work through it top to bottom, test after each change, and keep a second session open while changing SSH or firewall rules. Controls reduce risk; they do not remove it. Use [the new server checklist](new-linux-server-checklist.md) for the build order and this page for what "hardened" means.

- [Accounts and access](#accounts-and-access)
- [SSH](#ssh)
- [Network exposure](#network-exposure)
- [Patching](#patching)
- [Services and applications](#services-and-applications)
- [Files, secrets and permissions](#files-secrets-and-permissions)
- [Logging and detection](#logging-and-detection)
- [Recovery](#recovery)
- [Audit commands](#audit-commands)

## Accounts and access

- [ ] Use a personal administrative account with `sudo`; do not log in as `root`.
- [ ] Give each person their own account. Remove accounts for people who left.
- [ ] Run each application as its own unprivileged system user with no login shell.
- [ ] Require strong, unique passwords where passwords are used, and prefer keys for remote login.
- [ ] Review `sudo` rights: `sudo -l -U username`, and files under `/etc/sudoers.d/`.

## SSH

Full detail is in [SSH on Ubuntu](../Systems/Linux/SSH%20on%20Ubuntu.md). Minimum settings in `/etc/ssh/sshd_config` or a drop-in under `/etc/ssh/sshd_config.d/`:

```text
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
```

- [ ] Confirm key login works **in a second session** before disabling passwords.
- [ ] Validate and reload: `sudo sshd -t && sudo systemctl reload ssh` (the unit is `sshd` on some distributions).
- [ ] Protect private keys with a passphrase and mode `600`. Never copy private keys to servers.
- [ ] Use a different key per person or purpose so one can be revoked.

## Network exposure

- [ ] List listeners: `sudo ss -tulpn`. Every listening port needs a reason.
- [ ] Deny inbound by default and allow only SSH, HTTP and HTTPS: [Firewall basics with ufw](../Systems/Linux/firewall-basics-with-ufw.md).
- [ ] Bind databases, caches and application servers to `127.0.0.1` or a private network.
- [ ] Remember that container-published ports can bypass `ufw`: [Docker and Compose essentials](docker-and-compose-essentials.md#data-secrets-and-networking).
- [ ] Put the application behind a reverse proxy with TLS: [Nginx reverse proxy](Nginx/Nginx%20Reverse%20Proxy%20-%20Practical%20Guide.md) and [HTTPS configuration](Nginx/References/Configuring%20HTTPS%20servers.md).
- [ ] Redirect HTTP to HTTPS and renew certificates automatically. Monitor expiry.
- [ ] On a home or office network, check the router for forwarded ports and DMZ settings: [Router port forwarding](../Networking/Home%20Routers/Router%20Port%20Forwarding.md), [DMZ host](../Networking/Home%20Routers/DMZ%20Host.md).

## Patching

- [ ] Apply updates regularly: `sudo apt update && sudo apt upgrade`.
- [ ] Enable unattended security updates (`sudo apt install unattended-upgrades`, then `sudo dpkg-reconfigure --priority=low unattended-upgrades`) and decide who handles reboots.
- [ ] Track application dependencies separately from the operating system: [Python packaging and tooling](../Software%20Design/References/python-packaging-and-tooling.md#lock-and-pin-dependencies), [Node and frontend tooling](../Design%20and%20Documents/Frontend/node-and-frontend-tooling.md#keep-dependencies-healthy).
- [ ] Use a supported operating system release. Old systems stop receiving fixes.
- [ ] Rebuild container images to pick up base-image fixes.

## Services and applications

- [ ] Remove or disable services you do not use: `systemctl list-unit-files --state=enabled`.
- [ ] Turn off debug mode in production (`DEBUG = False` in Django) and set explicit allowed hosts. See [Web security for Django hosts](../Backend/Security/Web%20Security%20-%20Django%20Hosts%2C%20CSRF%2C%20and%20SPA%20Cookies.md).
- [ ] Use systemd sandboxing options for application services: [hardening options](../Systems/Linux/systemd-services-and-timers.md#hardening-options).
- [ ] Set request size limits, timeouts and rate limits at the proxy.
- [ ] Do not expose admin interfaces publicly. Restrict by network, VPN or authentication.
- [ ] Keep session, permission and private-file rules as described in [Sessions, permissions and private storage](../Backend/Security/Sessions%20Permissions%20and%20Private%20Storage.md).

## Files, secrets and permissions

- [ ] Keep secrets out of Git, images and world-readable files: [Secrets management](secrets-management.md).
- [ ] Application code is owned by a deploy user and not writable by the web service. Only upload and data directories are writable.
- [ ] Restrictive default `umask` for service accounts (for example `027`) and `chmod 600` on key files.
- [ ] Find unexpected world-writable files: `sudo find / -xdev -type f -perm -0002 2>/dev/null`.
- [ ] Encrypt backups and the disks that hold sensitive data where the threat model needs it: [Encrypted backups](../Verification%20and%20Recovery/Encrypted%20Backups%20-%20Format%20and%20Recovery%20Design.md).

## Logging and detection

- [ ] Keep authentication and service logs, rotated and retained for a defined period: [Logging and monitoring basics](logging-and-monitoring-basics.md).
- [ ] Check failed logins: `sudo journalctl -u ssh --since yesterday | grep -i "failed"`.
- [ ] Consider `fail2ban` to block repeated failures. It complements, not replaces, key-only SSH.
- [ ] Alert on disk space, certificate expiry, failed backups and service downtime from a separate monitor.
- [ ] Synchronize time (`timedatectl`), so logs from different systems line up.

## Recovery

- [ ] Backups run automatically, are stored off the machine, and have been **restored successfully**: [Backup strategy and restore rehearsal](backup-strategy-and-restore.md).
- [ ] The runbook says how to rebuild the server from nothing and who has the keys.
- [ ] You know how to revoke a leaked key or token and rotate secrets without downtime.

## Audit commands

```bash
sudo ss -tulpn                              # listening ports and owners
sudo ufw status verbose                     # firewall state
systemctl list-unit-files --state=enabled   # services that start at boot
sudo sshd -T | grep -Ei "permitrootlogin|passwordauthentication|pubkeyauthentication"
last -n 10                                  # recent logins
sudo apt list --upgradable                  # pending updates
df -h && free -h                            # capacity
sudo find /etc -xdev -type f -perm -0002    # world-writable configuration
```

Run audits on systems you own or administer. Record what you changed, when and why.

[Operations index](README.md)
