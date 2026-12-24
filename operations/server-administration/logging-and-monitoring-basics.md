# Logging and monitoring basics

- [What to log](#what-to-log)
- [Django logging configuration](#django-logging-configuration)
- [Rotate and retain logs](#rotate-and-retain-logs)
- [What to monitor](#what-to-monitor)
- [A minimal uptime and disk check](#a-minimal-uptime-and-disk-check)
- [Alerting without noise](#alerting-without-noise)
- [Incident first steps](#incident-first-steps)

Logs explain what happened. Monitoring tells you something is wrong before someone reports it. A small application needs both, but not a large platform.

## What to log

| Log | Do not log |
| --- | --- |
| Request outcome: method, path, status, duration | Passwords, tokens, session IDs, API keys |
| Errors with a stack trace and a request identifier | Full card numbers or government identifiers |
| Security events: failed logins, permission denials, password changes | Private patient or customer records. Log an internal ID instead. |
| Jobs: start, finish, counts, failures | Entire request bodies by default |
| Deployments and migrations: who, what version, when | Anything you would not want in a screenshot sent to a vendor |

Choose levels deliberately: `DEBUG` for developer detail, `INFO` for normal milestones, `WARNING` for recoverable surprises, `ERROR` for failed operations, `CRITICAL` for the service being unusable. Production usually runs at `INFO` or `WARNING`.

Add a **request ID** to every log line from a request so you can follow it across the app, proxy and database. Prefer one line per event with consistent `key=value` fields, or JSON if you ship logs to a collector.

## Django logging configuration

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s %(levelname)s %(name)s %(message)s",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "standard",
        },
        "file": {
            "class": "logging.handlers.WatchedFileHandler",
            "filename": "/var/log/myapp/app.log",
            "formatter": "standard",
        },
    },
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django.request": {"handlers": ["console", "file"], "level": "WARNING", "propagate": False},
        "myapp": {"handlers": ["console", "file"], "level": "INFO", "propagate": False},
    },
}
```

`WatchedFileHandler` reopens the file if `logrotate` moves it. If the app runs under systemd or Docker, logging to the console is often simplest, because the platform captures it (`journalctl -u myapp` or `docker compose logs`). In application code, create a logger with `logging.getLogger(__name__)` and pass values as arguments: `logger.info("Imported %d rows", count)`.

## Rotate and retain logs

Without rotation a log file eventually fills the disk. `/etc/logrotate.d/myapp`:

```text
/var/log/myapp/*.log {
    weekly
    rotate 8
    compress
    delaycompress
    missingok
    notifempty
    create 0640 myapp myapp
}
```

Test without changing anything: `sudo logrotate --debug /etc/logrotate.d/myapp`. Force a rotation once with `sudo logrotate --force /etc/logrotate.d/myapp`. For the journal, see the vacuum commands in [systemd services and timers](../../systems/linux/systemd-services-and-timers.md#read-logs). Retain logs only as long as you need them, and keep access to them restricted, because they often contain addresses and identifiers.

## What to monitor

| Signal | Example | Why |
| --- | --- | --- |
| Availability | Health URL returns `200` | Is it up at all |
| Latency | Median and 95th-percentile response time | Users feel slowness first |
| Errors | Rate of `5xx` responses and exceptions | Detects broken releases |
| Saturation | CPU, memory, disk, database connections, queue length | Warns before a limit is hit |
| Jobs | Last successful run time of each scheduled job | Silent failures are common |
| Backups | Age of the newest verified backup | A backup that stopped running is invisible |
| Certificates | Days until the TLS certificate expires | Expiry causes avoidable outages |

Expose a lightweight `/health` endpoint that checks what the app needs to serve (for example, that it can run `SELECT 1`). Keep it free of secrets and avoid expensive work. Capacity questions are covered in [Concurrency, rate limits and capacity](../data-and-reliability/concurrency-and-capacity-planning.md).

## A minimal uptime and disk check

`/usr/local/bin/check-app.sh`:

```bash
#!/usr/bin/env bash
set -u

url="https://app.example.com/health"
threshold=85

status=$(curl -s -o /dev/null -m 10 -w "%{http_code}" "$url")
if [ "$status" != "200" ]; then
  echo "ALERT: $url returned $status" >&2
  exit 1
fi

used=$(df --output=pcent / | tail -1 | tr -dc '0-9')
if [ "$used" -ge "$threshold" ]; then
  echo "ALERT: root filesystem at ${used}%" >&2
  exit 2
fi

echo "ok"
```

Run it every few minutes from a [systemd timer](../../systems/linux/systemd-services-and-timers.md#schedule-with-a-timer) or cron, and send a non-zero exit to email, Telegram or another channel you actually read. A Telegram route is described in the [Telegram reporting system](../../networking/telegram/telegram-reporting-system.md). Monitor from a different machine or service than the one being watched, otherwise an outage also silences the alert.

## Alerting without noise

- Alert on symptoms users feel (site down, errors rising), not on every resource spike.
- Every alert should name an action. If nobody would do anything, it is a dashboard item, not an alert.
- Require a condition to persist (for example three failed checks in a row) before paging.
- Review alerts that fired but needed no action, and remove or retune them.
- Test the alert path itself on a schedule.

## Incident first steps

1. Confirm the impact: what is failing, for whom, since when.
2. Check what changed: recent deploys, migrations, certificates, disk space, traffic.
3. Read the logs around the first failure, not the last: `journalctl -u myapp --since "30 min ago"`.
4. Stabilize first (roll back, restart, free disk space), then investigate.
5. Record a short timeline and a follow-up for the cause. Use [Release bundle verification](../deployment/verify-release-bundles.md) and [Client-server rollout](../deployment/client-server-rollout.md) to check what version is actually deployed.

[Operations index](../README.md)
