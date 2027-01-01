# unattended-upgrades: how it works and what to do when it hangs

Automatic security updates are worth having. This guide explains what `unattended-upgrades` actually runs, how to tell a slow update from a hung one, how to stop a job without breaking `dpkg`, how to repair the package database afterwards, and how to schedule and throttle it.

[Linux index](README.md)

- [What runs, and when](#what-runs-and-when)
- [Configuration you should and should not edit](#configuration-you-should-and-should-not-edit)
- [Is it working or hung](#is-it-working-or-hung)
- [Common causes of a hang](#common-causes-of-a-hang)
- [Stop it gracefully](#stop-it-gracefully)
- [A job that will not stop](#a-job-that-will-not-stop)
- [Repair the package database](#repair-the-package-database)
- [Schedule, throttle, exclude](#schedule-throttle-exclude)
- [Turn it off properly](#turn-it-off-properly)

## What runs, and when

| Piece | Job |
| --- | --- |
| `apt-daily.timer` | Runs `apt-daily.service`: refresh package lists, and download upgrades if configured |
| `apt-daily-upgrade.timer` | Runs `apt-daily-upgrade.service`, which executes `/usr/bin/unattended-upgrade` |
| `/usr/lib/apt/apt.systemd.daily` | The script that reads the `APT::Periodic::` switches and decides whether to act |
| `unattended-upgrade` | The Python program that reads `Unattended-Upgrade::` settings and installs |

Default schedule on Debian 13 and recent Ubuntu: `apt-daily.timer` at 06:00 and 18:00 with up to 12 hours of random delay; `apt-daily-upgrade.timer` at 06:00 with up to 60 minutes of delay. Both are `Persistent=true`, so a run missed while the machine was off happens shortly after boot. That is why a laptop can start installing updates the moment you open the lid.

Process tree during a real run:

```text
systemd (1)
└── unattended-upgrade
    └── dpkg --unpack / --configure
        └── maintainer scripts (postinst, dkms, update-initramfs, ...)
```

A second unit matters at shutdown: `unattended-upgrades.service` does nothing until shutdown, and then blocks it while an upgrade finishes (up to roughly 25 minutes) so a power-off cannot land in the middle of an install. When you see "A stop job is running for Unattended Upgrades Shutdown", that is this unit, and letting it finish is the correct choice.

Check the timers before blaming the configuration:

```bash
systemctl list-timers 'apt-daily*' --all
systemctl status apt-daily.timer apt-daily-upgrade.timer --no-pager
```

## Configuration you should and should not edit

| File | Owns | Edit it? |
| --- | --- | --- |
| `/etc/apt/apt.conf.d/20auto-upgrades` | Whether the periodic jobs run | Yes; it is a small local file |
| `/etc/apt/apt.conf.d/50unattended-upgrades` | Which repositories, exclusions, reboot policy | **No**: it belongs to the package. Use an override |
| `/etc/apt/apt.conf.d/52unattended-upgrades-local` | Your settings, read after the packaged file | Yes |

The values in `20auto-upgrades` are intervals in days, not booleans:

```text
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
APT::Periodic::AutocleanInterval "7";
```

`"0"` disables a step. If nothing ever installs and the log is empty or missing, this file is missing, or another file sets `APT::Periodic::Enable "0"` (some container and cloud images do):

```bash
grep -rn 'Periodic::' /etc/apt/apt.conf.d/
```

Put local policy in a file that sorts after the packaged one. Scalars override; **lists such as `Package-Blacklist` are appended to, not replaced**:

```text
// /etc/apt/apt.conf.d/52unattended-upgrades-local
Unattended-Upgrade::Automatic-Reboot "false";
Unattended-Upgrade::Automatic-Reboot-WithUsers "false";
Unattended-Upgrade::Remove-Unused-Dependencies "false";
Unattended-Upgrade::Package-Blacklist {
    "linux-image-";
    "linux-headers-";
    "nvidia-driver-";
};
```

`Automatic-Reboot` defaults to `false`, but `Automatic-Reboot-WithUsers` defaults to **`true`**, so enabling reboots reboots machines with an open SSH session unless you also set that to `false`. `Automatic-Reboot-Time` is required once reboots are enabled, otherwise the machine reboots immediately after the run.

Debian uses `Unattended-Upgrade::Origins-Pattern`; Ubuntu uses `Unattended-Upgrade::Allowed-Origins`. Copying a Debian snippet into Ubuntu silently does nothing.

## Is it working or hung

A large update can legitimately take 15 minutes. Check progress before touching anything:

```bash
sudo tail -f /var/log/unattended-upgrades/unattended-upgrades.log
sudo tail -f /var/log/dpkg.log
ps auxf | grep -A 5 -iE '[u]nattended|[a]pt|[d]pkg'
```

- New `status unpacked` or `status installed` lines in `dpkg.log` mean it is installing, not hung.
- A child process named `dkms` means a kernel module is compiling. Ten minutes at 100 % CPU is normal for an out-of-tree driver.
- `update-initramfs` or `dracut` rebuilding boot images takes minutes on a slow disk.
- Silent logs for 15 minutes with near-zero CPU and disk activity is a hang.

Useful one-shot status:

```bash
sudo systemctl status apt-daily-upgrade.service --no-pager
sudo journalctl -u apt-daily-upgrade.service --since '1 week ago' --no-pager | tail -n 30
sudo unattended-upgrade --dry-run --debug 2>&1 | tail -n 40
```

The dry run shows what the next real run would consider, and which packages your blacklist excludes. It is the fastest way to prove that a configuration edit did what you intended.

## Common causes of a hang

| Cause | Evidence | Fix |
| --- | --- | --- |
| Dead or slow mirror | `apt` waiting in a network state; long stalls between log lines | Stop the job, then replace the mirror; see [sources](#schedule-throttle-exclude) |
| Interactive prompt in a maintainer script | `debconf` or `ucf` question, no terminal attached | Configure non-interactively, or answer with `dpkg --configure -a` from a terminal |
| A service restart that hangs in `postinst` | Child process is `systemctl restart ...` | Stop the job, fix the unit's stop behaviour, reconfigure |
| Disk full | `df -h / /boot /var` shows 100 % | Free space; `update-initramfs` fails first on a full `/boot` |
| Stuck network filesystem | Process in `D` state | Fix or unmount the filesystem; `SIGKILL` cannot help |
| Waiting for another apt process | `Could not get lock` in another terminal | Wait for the other job, or find it with `lsof` |

Always check `df -h / /boot /var` early. A full `/boot` from accumulated kernels is a classic cause of a half-installed kernel package.

## Stop it gracefully

```bash
sudo systemctl stop unattended-upgrades
sudo systemctl stop apt-daily-upgrade.service apt-daily.service
sleep 20
ps aux | grep -iE '[u]nattended|[a]pt|[d]pkg'
```

Stopping the unit sends `SIGTERM` to the main process and its children. If processes are gone, stop here: nothing else is needed, and no lock file should be deleted.

If you only want to prevent the next run and not interrupt the current one, disable the timers:

```bash
sudo systemctl mask apt-daily-upgrade.timer
```

## A job that will not stop

Only after `systemctl stop` has failed and you have confirmed the job is deadlocked:

```bash
sudo systemctl kill -s SIGKILL apt-daily-upgrade.service
sudo systemctl kill -s SIGKILL unattended-upgrades.service
ps aux | grep -iE '[u]nattended|[a]pt|[d]pkg'
```

If the processes are outside any unit, signal them by name, having listed them first with `pgrep -af`:

```bash
sudo pkill -9 -f '/usr/bin/unattended-upgrade'
sudo killall -9 dpkg dpkg-deb 2>/dev/null || true
```

Then confirm zero remaining processes. **Only then** remove stale lock files:

```bash
sudo rm -f /var/lib/dpkg/lock-frontend /var/lib/dpkg/lock
sudo rm -f /var/cache/apt/archives/lock /var/lib/apt/lists/lock
```

Deleting a lock while `dpkg` is running lets two package managers write `/var/lib/dpkg/status` at once, which corrupts the database. The order matters more than the command.

## Repair the package database

Any forced kill of `dpkg` leaves work half done. Run these in order:

```bash
sudo dpkg --configure -a
sudo apt-get install -f
sudo apt-get update
sudo apt-get check
```

- `dpkg --configure -a` finishes packages that were unpacked but not configured.
- `install -f` repairs dependencies left broken by the interrupted run.
- `check` reports a consistent dependency tree; silence is success.

If `dpkg --configure -a` stalls on the same package again, find it and watch the script:

```bash
ps aux | grep -E '[d]pkg|[p]ostinst|[c]onfigure'
sudo dpkg --configure -a --debug=10
```

A maintainer script that prompts is the usual reason. Running it from an interactive terminal lets you answer. As a last resort for one broken package, inspect `/var/lib/dpkg/info/<package>.postinst` before editing anything, or reinstall it:

```bash
sudo apt-get install --reinstall <package>
```

Do not delete files from `/var/lib/dpkg/info` to "fix" a package; that breaks the database in ways `apt` cannot repair automatically.

If a kernel package was interrupted, rebuild the boot images and confirm `/boot` has room:

```bash
df -h /boot
sudo dpkg --configure -a
sudo update-initramfs -u -k all
```

## Schedule, throttle, exclude

**Move the run to a quiet hour.** The empty `OnCalendar=` line is required: it clears the packaged value, otherwise your time is added and the job runs twice.

```bash
sudo systemctl edit apt-daily.timer
```

```ini
[Timer]
OnCalendar=
OnCalendar=*-*-* 02:00
RandomizedDelaySec=30m
Persistent=false
```

Then the same for `apt-daily-upgrade.timer`, for example `03:00` with `RandomizedDelaySec=15m`. `Persistent=false` stops a missed run from firing at boot, which is usually what you want on a laptop.

```bash
sudo systemctl daemon-reload
systemctl list-timers 'apt-daily*'
```

**Limit bandwidth** in the local override file:

```text
Acquire::http::Dl-Limit "2000";
```

That is kilobytes per second, so `2000` is about 2 MB/s.

**Exclude what breaks the machine.** Kernel and driver packages are the ones that need a reboot or a compile; leaving them to a human is a legitimate policy, as long as they get installed eventually:

```text
Unattended-Upgrade::Package-Blacklist {
    "linux-image-";
    "linux-headers-";
    "nvidia-driver-";
    "r8168-dkms";
};
```

Always test with `sudo unattended-upgrade --dry-run --debug` after an edit, and add a reminder to your calendar for the excluded packages. An exclusion that nobody remembers is an unpatched kernel.

**Keep the log.** `/var/log/unattended-upgrades/` holds the decision log, the raw `dpkg` output, and a shutdown log. Rotate rather than delete; see [logging and monitoring](../../operations/server-administration/logging-and-monitoring-basics.md).

## Turn it off properly

Turning it off entirely means nobody patches the machine, so make it a decision with an owner and a replacement process.

```bash
sudo dpkg-reconfigure -plow unattended-upgrades     # answer "No"
```

That is the supported path and it rewrites `20auto-upgrades`. To stop the timers as well:

```bash
sudo systemctl disable --now apt-daily.timer apt-daily-upgrade.timer
```

Then set the periodic switches to `"0"` so nothing else can re-enable a run:

```text
APT::Periodic::Update-Package-Lists "0";
APT::Periodic::Unattended-Upgrade "0";
```

A better middle ground for a desktop: keep automatic security updates, exclude kernel and driver packages, disable `Persistent` so nothing runs at boot, and schedule the rest for the middle of the night.

Sources and checks: distilled in January 2027 from an external draft guide and corrected against current practice: timers and their default schedules, `apt.systemd.daily`, the `20auto-upgrades` interval semantics, the recommendation to override `50unattended-upgrades` with a file that sorts after it (scalars override, lists append), Ubuntu's `Allowed-Origins` against Debian's `Origins-Pattern`, the `Automatic-Reboot-WithUsers` default of `true`, and the shutdown inhibitor's role. Source-only review: no upgrade was interrupted or repaired here, so the recovery commands are unverified in this repository.
