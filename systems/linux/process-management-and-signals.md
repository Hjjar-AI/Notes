# Processes, signals and safe termination

Find a process, understand what state it is in, and end it without taking the machine down. Includes the cases where `kill -9` does not work and why.

[Linux index](README.md)

- [What a process is](#what-a-process-is)
- [States tell you whether killing will work](#states-tell-you-whether-killing-will-work)
- [Inspect without killing](#inspect-without-killing)
- [Find the process holding a file or port](#find-the-process-holding-a-file-or-port)
- [Signals](#signals)
- [Termination commands](#termination-commands)
- [Taking a process down without killing it](#taking-a-process-down-without-killing-it)
- [sudo and the ownership rule](#sudo-and-the-ownership-rule)
- [Never kill these](#never-kill-these)
- [Services belong to systemd](#services-belong-to-systemd)

## What a process is

A running program with its own address space, execution context and kernel resources: open file descriptors, working directory, environment, and user and group credentials. On disk it is just a file; the process is the state that file has built.

| Identifier | Meaning | Use |
| --- | --- | --- |
| `PID` | Process ID; `1` is the init system | Targeting a signal |
| `PPID` | Parent PID, the process that forked it | Finding who should have reaped a zombie |
| `PGID` | Process group; one group per shell pipeline | Signalling a whole pipeline with a negative PID |
| `SID` | Session ID, usually tied to a terminal login | Logout behaviour |

Everything the kernel knows is in `/proc/<PID>/`, which is useful when no tool exists:

```bash
tr '\0' ' ' < /proc/1234/cmdline; echo
cat /proc/1234/status | head -n 12
ls -l /proc/1234/exe
sudo ls -l /proc/1234/fd
```

The `cmdline` file is the only reliable record of what a process was *actually* started with, which matters when a service has several instances.

## States tell you whether killing will work

The `STAT` (or `S`) column in `ps` and `top`:

| State | Meaning | Signals work? |
| --- | --- | --- |
| `R` | Running or waiting for CPU | Yes |
| `S` | Interruptible sleep, waiting for an event | Yes |
| `D` | Uninterruptible sleep, waiting on kernel I/O | **No**, not until the I/O returns or times out |
| `Z` | Zombie: finished, waiting for the parent to read its status | It is already dead |
| `T` | Stopped, by `SIGSTOP` or a debugger | `SIGCONT` resumes it |

Two consequences worth remembering:

- A process in `D` state survives `kill -9` because the kernel cannot deliver the signal until the blocking operation ends. Usually the storage, an NFS mount or a driver is the real problem. `reboot` is sometimes the only way out.
- A zombie consumes only a process-table entry. Killing it changes nothing; signal or restart its **parent** so the parent calls `wait()`.

## Inspect without killing

```bash
ps aux                                  # everything, BSD style
ps -ef                                  # everything, with PPID
ps auxf                                 # tree view
ps -eo pid,ppid,user,stat,pcpu,pmem,etime,args --sort=-pcpu | head -n 20
```

Filter without matching your own `grep`:

```bash
ps aux | grep '[u]nattended'
```

`pgrep` returns PIDs directly, which is what you want before a `pkill`:

```bash
pgrep -af unattended          # PID and full command line
pgrep -u root -af apt         # processes owned by root matching apt
pgrep -x dpkg                 # exact name match only
pidof systemd
```

`top` and `htop` are fine for a look; `htop`'s `F9` sends a signal, and `F5` shows the process tree. Both are conveniences over `pgrep` plus `kill`, and both make it easy to signal the wrong row. Verify with `pgrep -af` first when the process matters.

## Find the process holding a file or port

```bash
sudo lsof /var/lib/dpkg/lock-frontend
sudo fuser -v /var/lib/dpkg/lock-frontend
sudo lsof -i :8080
sudo ss -lntup | grep ':8080 '
```

`lsof` on a lock file answers "who is blocking my package operation". `ss -lntup` lists listening sockets with the owning process, which is the fastest way to find what already occupies port 53, 80 or 443.

## Signals

A signal is an asynchronous notification. If the process registered a handler, the handler runs and can clean up. Otherwise the kernel applies the default action.

| Signal | Number | Default | Catchable | Use |
| --- | --- | --- | --- | --- |
| `SIGHUP` | 1 | Terminate | Yes | Terminal hangup; by convention "reload configuration" (`nginx`, `sshd`) |
| `SIGINT` | 2 | Terminate | Yes | `Ctrl+C` |
| `SIGQUIT` | 3 | Core dump | Yes | `Ctrl+\`; leaves a core for debugging |
| `SIGKILL` | 9 | Terminate | **No** | Immediate, handled by the kernel; no cleanup |
| `SIGTERM` | 15 | Terminate | Yes | The polite default: flush, release locks, exit |
| `SIGCONT` | 18 | Continue | Yes | Resume after `SIGSTOP` |
| `SIGSTOP` | 19 | Stop | **No** | Freeze unconditionally |
| `SIGTSTP` | 20 | Stop | Yes | `Ctrl+Z` |

The escalation rule: **`SIGTERM`, wait, then `SIGKILL`**. `SIGKILL` never reaches the program, so buffers are not flushed, temporary files are not removed and, for a package manager, the database is left mid-transaction. Half of the "broken after I killed it" stories are this.

## Termination commands

```bash
kill 4521                                  # SIGTERM
kill -15 4521
kill -s TERM 4521
kill -9 4521 4522 4590                     # several PIDs
kill -TERM -4520                           # a whole process group
```

```bash
pkill firefox                              # pattern, SIGTERM
pkill -9 firefox
pkill -f "python3 /usr/bin/unattended-upgrade"   # full command line: be specific
pkill -u tempuser
pkill -t pts/2
```

```bash
killall nginx                              # exact name
sudo killall -9 dpkg
killall -i chrome                          # confirm each match
killall -I Firefox                         # case-insensitive
```

Differences that cause accidents: `pkill` matches a substring by default and can match your own shell with `-f`; `killall` needs an exact name. **On Linux, `killall` with no argument does nothing useful, but never run it bare**: the historical UNIX behaviour of killing every process is gone, and the habit is still dangerous. `pkill -f python` on a modern desktop matches services, package jobs and your own editor plugins; check with `pgrep -af` first.

On X11, `xkill` turns the cursor into a cross and closes the connection of the window you click. It ends the window, not the application, so use it only for a frozen GUI.

## Taking a process down without killing it

Sometimes the answer is not to kill but to deprioritise:

```bash
sudo renice -n 19 -p 1234        # lowest CPU priority
sudo ionice -c 3 -p 1234         # disk I/O only when nothing else needs it
```

A runaway backup, indexer or compile is often fine to keep running at idle priority. That is a better outcome than killing it and starting over. See [systemd services and timers](systemd-services-and-timers.md) for `CPUWeight` and `IOWeight` on managed services.

## sudo and the ownership rule

A normal user may only signal their own processes. Otherwise:

```text
bash: kill: (1234) - Operation not permitted
```

`sudo` gives the `CAP_KILL` capability and bypasses the check. That is exactly why the safe flow is:

```bash
pgrep -af target            # what will be matched, in full
sudo kill -15 PID           # polite first
ps -p PID                   # did it exit?
sudo kill -9 PID            # only if it did not
```

## Never kill these

| Process | Role | What happens |
| --- | --- | --- |
| `systemd` (PID 1) | Root of the user-space tree | Kernel panic: "Attempted to kill init!" |
| `kthreadd` (PID 2), `[kworker/*]` | Kernel threads (bracketed names) | Kernel threads ignore user signals; trying is futile |
| `systemd-journald`, `rsyslogd` | Logging | Lost logs; services that write to stdout stall |
| `dbus-daemon` | Inter-process bus | Desktop, network manager and systemd controls break |
| `sshd` parent | Remote access | You can be locked out of a remote server |
| `Xorg`, `gdm`/`sddm`, the Wayland compositor | Display and login | The session and all unsaved GUI work dies |

If something in that list looks like the problem, restart the session or the machine instead, and read the journal afterwards.

## Services belong to systemd

Killing the PID of a managed service usually gets it respawned (`Restart=always`), which looks like the process is unkillable.

```bash
systemctl status nginx --no-pager
sudo systemctl stop nginx                  # SIGTERM, wait TimeoutStopSec, then SIGKILL
sudo systemctl kill -s SIGKILL nginx       # signal every process in the unit's cgroup
sudo systemctl restart nginx
```

`systemctl stop` is always preferable: it finds the whole cgroup, not just the main PID, and honours the unit's stop timeout. For a service that ignores `SIGTERM`, set `TimeoutStopSec` in a drop-in (`sudo systemctl edit nginx`) rather than reaching for `kill -9`.

For the special case of a package job that will not stop, see [unattended upgrades: stuck jobs](unattended-upgrades-operations.md#a-job-that-will-not-stop).

Sources and checks: distilled in January 2027 from an external draft guide. Signal numbers and default actions follow the Linux `signal(7)` table for x86 and arm; `pkill`/`killall` matching semantics follow their man pages. Source-only review: processes were not signalled on a live system for this guide.
