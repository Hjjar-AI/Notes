# Copy-paste templates

Starting points that the guides link to. Every value is synthetic: replace names, paths, domains and users before use, and never commit real credentials. Read the linked guide before installing a template on a real system. What was and was not checked is recorded in the [source and verification record](../../library/guide-sources-and-checks.md).

| Template | Install it as | Guide |
| --- | --- | --- |
| [AGENTS.example.md](AGENTS.example.md) | Repository root as `AGENTS.md` | [Repository instructions and handoffs](../../agent-workflows/instructions-and-handoffs.md) |
| [myapp.service](myapp.service) | `/etc/systemd/system/myapp.service` | [systemd services and timers](../../systems/linux/systemd-services-and-timers.md#write-a-service) |
| [backup.service](backup.service) and [backup.timer](backup.timer) | `/etc/systemd/system/` | [Schedule with a timer](../../systems/linux/systemd-services-and-timers.md#schedule-with-a-timer) |
| [backup.sh](backup.sh) | `/opt/myapp/scripts/backup.sh`, then `chmod 750` | [Backup strategy and restore rehearsal](../../operations/server-administration/backup-strategy-and-restore.md) |
| [compose.yaml](compose.yaml) | Project root, beside the `Dockerfile` | [Docker and Compose essentials](../../operations/deployment/docker-and-compose-essentials.md#compose-for-an-app-and-its-database) |
| [nginx-reverse-proxy.conf](nginx-reverse-proxy.conf) | `/etc/nginx/sites-available/myapp` | [Nginx reverse proxy](../../operations/nginx/nginx-reverse-proxy-practical-guide.md) |
| [myapp.logrotate](myapp.logrotate) | `/etc/logrotate.d/myapp` | [Rotate and retain logs](../../operations/server-administration/logging-and-monitoring-basics.md#rotate-and-retain-logs) |
| [ci.yml](ci.yml) | `.github/workflows/ci.yml` | [GitHub Actions cheat sheet](../../git/github-actions/github-actions-cheat-sheet.md#minimal-workflow) |
| [pull_request_template.md](pull_request_template.md) | `.github/pull_request_template.md` | [Open a pull request](../../git/commit-messages-and-pull-requests.md#open-a-pull-request) |
| [SECURITY.md](SECURITY.md) | Repository root or `.github/SECURITY.md` | [Security policy file](../../git/github-repository-and-ci.md#security-policy-file) |
| [env.example](env.example) | Project root as `.env.example`; copy to `.env` locally | [Secrets management](../../operations/server-administration/secrets-management.md#local-development) |

## Using a template

1. Copy it; do not edit the shared copy.
2. Replace every placeholder (`myapp`, `app.example.com`, `/opt/myapp`, `change-me`).
3. Run the tool's own check before applying it: `systemd-analyze verify`, `docker compose config`, `sudo nginx -t`, `sudo logrotate --debug`, `bash -n`.
4. Apply it, then confirm the behavior, not only the absence of errors.

The shell script and unit files do not carry the executable bit when copied through some tools. Set it where needed with `chmod`.

[Tools index](../README.md)
