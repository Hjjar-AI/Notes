# Low-RAM desktop tuning

Make 2–4 GB of memory usable on a light Linux desktop. These settings are for XFCE, LXQt and similar sessions on old hardware; they are distribution-neutral and apply equally to Debian, Xubuntu, Lubuntu and their derivatives. Nothing here replaces more RAM, and nothing here is free: each change trades something.

[Linux index](README.md)

- [Measure first](#measure-first)
- [Choose a memory strategy](#choose-a-memory-strategy)
- [Configure zram](#configure-zram)
- [Tune the kernel](#tune-the-kernel)
- [Trim the desktop](#trim-the-desktop)
- [Turn off services you do not use](#turn-off-services-you-do-not-use)
- [CPU frequency and heat](#cpu-frequency-and-heat)
- [Applications and browser settings](#applications-and-browser-settings)
- [Verify](#verify)

## Measure first

Record a baseline so you can tell whether anything helped.

```bash
free -h
swapon --show
systemd-analyze
systemd-analyze blame | head -n 15
ps -eo pid,rss,comm --sort=-rss | head -n 12
```

Write the numbers down with the date. "It feels faster" is not a measurement, and half of these changes are placebo on a machine whose real problem is a failing disk or a compositor.

## Choose a memory strategy

You cannot have all three of these, and picking badly makes things slower:

| Strategy | Needs disk swap | Good for | Cost |
| --- | --- | --- | --- |
| **zram only** | No | Desktops on flash storage, machines with no swap partition | No hibernation; when zram fills, the kernel must kill something |
| **zswap + swap file** | Yes | Systems that need a disk swap safety net or hibernation | Writes to disk when the compressed pool fills |
| **zram + disk swap file** | Yes | A common default, and the one to be careful with | The kernel can end up keeping cold pages in zram while writing hot pages to disk |

That last row is the trap. With a high-priority zram device and a low-priority swap file, the kernel fills zram first and then sends *everything after that* to disk. Over time the oldest, coldest pages sit in zram and the pages you are actually using go to the slow device. The effect is a machine that feels slower with zram enabled than without it.

Two honest ways out:

1. **zram only, plus an OOM helper.** Remove the disk swap, run zram at 50–100 % of RAM, and install `systemd-oomd` or `earlyoom` so memory pressure kills a browser tab instead of hanging the desktop for minutes.
2. **zswap in front of a swap file.** No separate swap device, no priority inversion, and hibernation still possible. Enable it on the kernel command line and disable zram.

For a 2 GB desktop, option 1 with `earlyoom` is the usual choice; option 2 suits a laptop that hibernates.

## Configure zram

```bash
sudo apt install -y zram-tools
```

`/etc/default/zramswap`:

```text
# zstd compresses better, lz4 is faster; on a Pentium 4 prefer lz4
ALGO=lz4
PERCENT=50
PRIORITY=100
```

```bash
sudo systemctl restart zramswap
swapon --show
zramctl
```

`zram-tools` uses `ALGO`, `PERCENT` (of RAM), `SIZE` (MiB, overrides `PERCENT`) and `PRIORITY`. Both Debian and Ubuntu carry it in their standard repositories. If the old `zram-config` package is installed, purge it first so the two do not both create devices.

`systemd-zram-generator` is the alternative; it is configured in `/etc/systemd/zram-generator.conf`:

```ini
[zram0]
zram-size = ram / 2
compression-algorithm = zstd
```

Pick one of the two mechanisms, not both.

If you go the zram-only route, remove the disk swap deliberately:

```bash
sudo swapoff -a
sudo sed -i.bak '/[[:space:]]swap[[:space:]]/s/^/#/' /etc/fstab
sudo apt install -y earlyoom
systemctl status earlyoom --no-pager
```

Check `/etc/fstab` afterwards with your own eyes. A commented swap line that is also referenced by a systemd unit will produce a warning at boot, which is harmless but confusing.

If you go the zswap route instead, disable zram and turn zswap on:

```text
GRUB_CMDLINE_LINUX_DEFAULT="quiet splash zswap.enabled=1 zswap.zpool=zsmalloc zswap.max_pool_percent=25"
```

Apply with `sudo update-grub` and reboot, then confirm `grep -R . /sys/module/zswap/parameters/enabled` reads `Y`. Leave zswap off if zram is on: with both enabled, zswap prevents zram from being used effectively.

## Tune the kernel

```bash
sudo tee /etc/sysctl.d/99-low-ram.conf > /dev/null <<'EOF'
# With zram (in-memory swap), page out early: swapping to RAM is cheap.
# The allowed range is 0-200; values above 100 are documented as reasonable
# only for in-memory swap. Drop to 10 with a disk-only swap.
vm.swappiness=133

# Read one page per swap-in instead of eight. With no seek cost to amortise,
# the default of 3 pollutes the cache with pages you do not need.
vm.page-cluster=0

# Flush dirty pages earlier, in smaller batches: smoother on old disks.
vm.dirty_background_ratio=5
vm.dirty_ratio=10

# Keep inode and dentry caches: re-reading metadata from an old disk is slower.
vm.vfs_cache_pressure=50
EOF
sudo sysctl --system
```

Then choose:

| Setting | With zram | Disk swap only |
| --- | --- | --- |
| `vm.swappiness` | 100–150, up to 180 on some distributions | 10 |
| `vm.page-cluster` | `0` | leave default |
| `vm.vfs_cache_pressure` | 50 | 50–100 |

Do not set `vm.swappiness=133` on a system that only has a disk swap; that pushes the machine into constant disk writes, which is the thrashing the setting is supposed to prevent.

## Trim the desktop

The compositor is the single biggest win on a single-core CPU with an old GPU.

- **XFCE:** Applications → Settings → **Window Manager Tweaks** → **Compositor** → clear **Enable display compositing**. If you keep it for tear-free video, at least turn off shadows under windows and docks, and set window opacity to 100 %.
- **LXQt:** Session Settings → disable compositor, or use `openbox` without `picom`.
- Turn off event and input-feedback sounds (Settings → Appearance → Settings).
- Use a solid background instead of a large photographic wallpaper.
- Reduce panel plugins: each one is a process or a periodic redraw.
- Disable desktop icons if you do not use them.

With compositing off you may see tearing in video. The Radeon `TearFree` Xorg option fixes that without a compositor; see [the distribution guide](legacy-64bit-distribution-choice.md#graphics-radeon-hd-45504650).

## Turn off services you do not use

Only disable what you have confirmed you do not need.

```bash
systemd-analyze blame | head -n 15
systemctl list-units --type=service --state=running
```

| Service | Disable when | Command |
| --- | --- | --- |
| `bluetooth` | No Bluetooth adapter | `sudo systemctl disable --now bluetooth` |
| `ModemManager` | No mobile broadband dongle | `sudo systemctl disable --now ModemManager` |
| `cups`, `cups-browsed` | No printer | `sudo systemctl disable --now cups cups-browsed` |
| `snapd` | You removed Snap | See [remove Snap](remove-snap-and-install-native-packages.md) |
| `avahi-daemon` | You do not use `.local` names or network discovery | `sudo systemctl disable --now avahi-daemon` |

Do not disable `systemd-journald`, `NetworkManager`, or `dbus`. Disabling the journal makes every future diagnosis harder, and the space you recover is small. Cap it instead:

```bash
sudo journalctl --vacuum-size=50M
```

## CPU frequency and heat

Prescott-era CPUs predate `intel_pstate`. If the motherboard and BIOS support SpeedStep, `acpi-cpufreq` exposes governors:

```bash
sudo apt install -y cpufrequtils
cpufreq-info | head -n 20
```

- With `acpi-cpufreq`, `ondemand` or `schedutil` lets the CPU drop when idle and ramp during a page load.
- Without SpeedStep, there is nothing to tune: clean the heatsink and fan, replace the thermal paste, and keep idle CPU near 1–3 % so the fan stays quiet.
- A machine that throttles or shuts down under load has a cooling problem, not a software one.

## Applications and browser settings

The browser is usually the largest consumer on a 2 GB machine.

| Firefox preference | Default | Set to | Why |
| --- | --- | --- | --- |
| `dom.ipc.processCount` | 8 | `2` | Limits separate content processes |
| `browser.cache.disk.enable` | `true` | `false` | Avoids disk cache churn on a slow drive |
| `browser.cache.memory.capacity` | `-1` (auto) | `65536` | Caps the memory cache at 64 MB |
| `browser.sessionhistory.max_total_viewers` | `-1` (auto) | `1` | Keeps one page cached for Back |

Change these in `about:config`, one at a time, and measure. They reduce peak memory at the cost of some speed on revisits.

Application choices that cost nothing to make:

- `abiword` and `gnumeric` instead of a full office suite, when documents are simple.
- `mpv` instead of a heavy media player, with hardware decoding where the Radeon supports it.
- One browser window with few tabs, rather than several browser profiles.
- An ad blocker in every browser; it is the cheapest CPU saving available on old hardware.

## Verify

```bash
free -h
zramctl
swapon --show
cat /proc/sys/vm/swappiness
systemd-analyze
```

What a healthy result looks like on a 2 GB machine after login, with nothing open: well under 500 MB used, zram active at priority 100, no disk swap in use, boot under a minute on a mechanical disk.

If the machine still pauses for seconds at a time, look for a failing disk before tuning further:

```bash
sudo dmesg | grep -iE 'ata|I/O error|reallocated|smart'
sudo apt install -y smartmontools && sudo smartctl -a /dev/sda | head -n 40
```

A dying drive produces exactly the symptoms people try to fix with swappiness.

Sources and checks: distilled in January 2027 from external draft guides and corrected against current kernel guidance: `vm.swappiness` accepts 0–200 and values above 100 are documented only for in-memory swap, `page-cluster=0` removes read-ahead that makes no sense for zram, and mixing zram with a disk swap file can invert page recency. `zram-tools` options (`ALGO`, `PERCENT`, `SIZE`, `PRIORITY`) and the `zram-generator` configuration format were checked against current packages. Source-only review: no machine was tuned or benchmarked here.
