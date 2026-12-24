# systemd services and timers

- [Day-to-day commands](#day-to-day-commands)
- [Write a service](#write-a-service)
- [Run a service as a user](#run-a-service-as-a-user)
- [Schedule with a timer](#schedule-with-a-timer)
- [Read logs](#read-logs)
- [Hardening options](#hardening-options)
- [Troubleshooting](#troubleshooting)

systemd starts services at boot, restarts them if they fail and collects their logs. Use it instead of `nohup` or a shell loop for anything that must keep running, such as a Python web application behind a reverse proxy (see [Nginx reverse proxy](../../operations/nginx/nginx-reverse-proxy-practical-guide.md)).

## Day-to-day commands

| Goal | Command |
| --- | --- |
| Status and recent log lines | `systemctl status myapp` |
| Start, stop, restart | `sudo systemctl start myapp`, `stop`, `restart` |
| Reload configuration without dropping connections, if supported | `sudo systemctl reload myapp` |
| Start at boot / stop starting at boot | `sudo systemctl enable myapp`, `disable` |
| Enable and start in one step | `sudo systemctl enable --now myapp` |
| List failed units | `systemctl --failed` |
| Reload unit files after editing them | `sudo systemctl daemon-reload` |
| Show the effective unit | `systemctl cat myapp` |
| Check a unit file for mistakes | `systemd-analyze verify /etc/systemd/system/myapp.service` |

Whenever you create or edit a unit file, run `sudo systemctl daemon-reload` before restarting.

## Write a service

Create `/etc/systemd/system/myapp.service`:

```ini
[Unit]
Description=My web application
After=network-online.target postgresql.service
Wants=network-online.target

[Service]
Type=simple
User=myapp
Group=myapp
WorkingDirectory=/opt/myapp
EnvironmentFile=/etc/myapp/env
ExecStart=/opt/myapp/.venv/bin/gunicorn --bind 127.0.0.1:8000 project.wsgi:application
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
```

Notes:

- Run as a dedicated unprivileged user. Create it with `sudo useradd --system --home /opt/myapp --shell /usr/sbin/nologin myapp`.
- `EnvironmentFile` keeps secrets out of the unit file, which is world-readable. Protect it: `sudo chmod 640 /etc/myapp/env` and set the group so only the service account can read it.
- Use absolute paths in `ExecStart`. systemd does not use your shell `PATH` or activate a virtual environment; calling the interpreter or executable inside `.venv/bin` is enough.
- Replace `postgresql.service` with whatever the app really depends on, or remove it.
- `Restart=on-failure` restarts after crashes but not after a clean `systemctl stop`.

Then:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now myapp
systemctl status myapp
```

## Run a service as a user

A user unit lives in `~/.config/systemd/user/` and needs no root access.

```bash
mkdir -p ~/.config/systemd/user
# create ~/.config/systemd/user/sync.service, with WantedBy=default.target in [Install]
systemctl --user daemon-reload
systemctl --user enable --now sync
journalctl --user -u sync
```

User services normally stop when you log out. To keep them running without a login session, run `sudo loginctl enable-linger USERNAME`.

## Schedule with a timer

A timer starts a matching service on a schedule. It is a more observable replacement for cron because every run gets logs and a status.

`/etc/systemd/system/backup.service`:

```ini
[Unit]
Description=Nightly backup

[Service]
Type=oneshot
User=myapp
ExecStart=/opt/myapp/scripts/backup.sh
```

`/etc/systemd/system/backup.timer`:

```ini
[Unit]
Description=Run the nightly backup

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true
RandomizedDelaySec=300

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now backup.timer
systemctl list-timers --all
sudo systemctl start backup.service      # run it once now to test
```

| Directive | Meaning |
| --- | --- |
| `OnCalendar=` | Wall-clock schedule. Test one with `systemd-analyze calendar "Mon *-*-* 03:00"`. |
| `OnBootSec=`, `OnUnitActiveSec=` | Relative to boot or to the last run |
| `Persistent=true` | Run a missed job at the next start if the machine was off |
| `RandomizedDelaySec=` | Spread start times to avoid load spikes |

Delivery guarantees for scheduled work, including what to do when a run overlaps or is missed, are in [Notifications and scheduled jobs](../../operations/data-and-reliability/notifications-and-scheduled-jobs.md).

## Read logs

```bash
journalctl -u myapp                 # all logs for the unit
journalctl -u myapp -f              # follow
journalctl -u myapp --since "1 hour ago"
journalctl -u myapp -p err          # errors and worse
journalctl -b                       # this boot
journalctl -b -1                    # previous boot
journalctl --disk-usage
sudo journalctl --vacuum-time=14d   # drop entries older than 14 days
```

Journals are volatile unless `/var/log/journal` exists or `Storage=persistent` is set in `/etc/systemd/journald.conf`. See [Logging and monitoring basics](../../operations/server-administration/logging-and-monitoring-basics.md).

## Hardening options

Add to `[Service]` and test after each change, because a restriction can break legitimate behavior:

```ini
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/myapp /var/log/myapp
```

`ProtectSystem=strict` makes the whole file system read-only except the listed `ReadWritePaths`. Run `systemd-analyze security myapp` for a scored review.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| `Failed to start`, exit code 203/EXEC | `ExecStart` path wrong or file not executable |
| Exit status 217/USER | The `User=` account does not exist |
| Works in a terminal, fails as a service | Environment differs. Use `EnvironmentFile`, absolute paths and the service account's permissions. |
| Restarts in a loop | `journalctl -u myapp -n 50`. Add `StartLimitIntervalSec` and `StartLimitBurst` to stop the loop while you investigate. |
| Edit has no effect | Forgot `daemon-reload`, or a drop-in override in `/etc/systemd/system/myapp.service.d/` takes precedence. See `systemctl cat myapp`. |
| Port in use | `sudo ss -ltnp 'sport = :8000'` finds the owner |

Related: [Linux command line cheat sheet](linux-command-line-cheat-sheet.md), [Desktop launchers](desktop-launchers.md). [Linux index](README.md)
