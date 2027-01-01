# Removing Snap and installing native packages

Ubuntu-family systems ship Firefox, Thunderbird and the software store as snaps. On an older machine that costs disk space, boot time and idle memory. This guide removes the Snap system cleanly, blocks it from coming back, installs native `.deb` builds from the vendor repository, and measures the difference. Worked on Ubuntu/Xubuntu 26.04; the steps are the same from 22.04 onward with a shorter snap list.

[Linux index](README.md)

- [What Snap costs on an old machine](#what-snap-costs-on-an-old-machine)
- [Before you start](#before-you-start)
- [Remove the snaps](#remove-the-snaps)
- [Purge snapd](#purge-snapd)
- [Block it from returning](#block-it-from-returning)
- [Install native Firefox and Thunderbird](#install-native-firefox-and-thunderbird)
- [Lighter browsers](#lighter-browsers)
- [Measure and verify](#measure-and-verify)
- [Troubleshooting](#troubleshooting)
- [Putting Snap back](#putting-snap-back)

## What Snap costs on an old machine

| Component | What it is | Cost on legacy hardware |
| --- | --- | --- |
| `snapd` | Background daemon managing mounts, confinement and updates | Tens of megabytes of resident memory, continuously |
| `.snap` files | Compressed SquashFS images in `/var/lib/snapd/snaps` | Decompression on application start; noticeable on a hard disk |
| Loop devices | One `/dev/loopN` per mounted snap | Slower boot, cluttered `lsblk` and `df` |
| Base and content snaps | Shared runtimes such as `core24`, `gnome-46-2404`, `mesa-2404` | 1.5–3 GB of disk, removed only after their dependants |
| Transitional packages | The `firefox` apt package that installs the snap | Silently reinstalls `snapd` unless you pin it |

None of that is a bug: the sandboxing and automatic updates are worth the cost on a current laptop. On a 2 GB single-core machine with a mechanical disk, it is the difference between a browser that starts in three seconds and one that starts in fifteen.

## Before you start

1. **Confirm the release and architecture:**

```bash
lsb_release -a
uname -m
```

2. **Back up what lives inside the snap profiles.** `--purge` deletes them without a snapshot. Firefox: `Ctrl+Shift+O` → **Import and Backup** → **Export Bookmarks to HTML**. Then copy the profile directories somewhere outside `~/snap`:

```bash
mkdir -p ~/snap-backups
cp -r ~/snap/firefox/common/.mozilla ~/snap-backups/mozilla 2>/dev/null || true
cp -r ~/snap/thunderbird/common/.thunderbird ~/snap-backups/thunderbird 2>/dev/null || true
ls -la ~/snap-backups
```

3. **Check the network works.** You are about to remove the only browser. Confirm the package manager can reach a mirror before you do:

```bash
ping -c 3 deb.debian.org
apt-get -s install -y curl | tail -n 3
```

4. **Keep a second way in**: a terminal, or SSH from another machine, in case the graphical session breaks.

## Remove the snaps

```bash
snap list
```

A fresh 26.04 desktop shows something like `bare`, `core24`, `desktop-security-center`, `firmware-updater`, `firefox`, `gnome-46-2404`, `gtk-common-themes`, `mesa-2404`, `prompting-client`, `snap-store`, `snapd`, `snapd-desktop-integration`, `thunderbird`. The exact list changes between releases and between ISO and upgrade installs, which is why you list first instead of pasting a fixed list.

Snap refuses to remove a base while something depends on it. Remove top-down:

```bash
# Applications first
sudo snap remove --purge firefox thunderbird snap-store firmware-updater snapd-desktop-integration desktop-security-center prompting-client

# Then shared runtimes
sudo snap remove --purge gtk-common-themes gnome-46-2404 mesa-2404 bare

# Then the core base and the daemon snap
sudo snap remove --purge core24
sudo snap remove --purge snapd
```

Then confirm, and remove anything the list still shows:

```bash
snap list
```

`--purge` skips the compressed snapshot Snap would otherwise keep in `/var/lib/snapd/snapshots`. That saves time and disk on an old drive, and it is why the backups above matter.

Large removals take 5–15 minutes on a mechanical disk. Do not press `Ctrl+C`. Watch progress from a second terminal:

```bash
snap changes
```

A status of `Doing` means work is still happening. Interrupting `snapd` mid-transaction leaves database locks behind.

## Purge snapd

```bash
sudo systemctl daemon-reload
sudo systemctl stop snapd.service snapd.socket snapd.seeded.service
sudo systemctl disable snapd.service snapd.socket snapd.seeded.service
sudo apt purge -y snapd
sudo apt autoremove --purge -y
```

Then remove the leftovers, including every user's `~/snap`:

```bash
sudo rm -rf /snap /var/snap /var/lib/snapd /var/cache/snapd /usr/lib/snapd
rm -rf ~/snap
lsblk | grep -c loop || true
```

`systemctl daemon-reload` before the stop avoids warnings about unit files that have already changed on disk.

## Block it from returning

Ubuntu's `firefox` and `thunderbird` apt packages are transitional: they run `snap install`. Negative pins stop that permanently, including during unattended upgrades.

```bash
sudo tee /etc/apt/preferences.d/nosnap.pref > /dev/null <<'EOF'
Package: snapd
Pin: release a=*
Pin-Priority: -10

Package: firefox*
Pin: release o=Ubuntu*
Pin-Priority: -1

Package: thunderbird*
Pin: release o=Ubuntu*
Pin-Priority: -1
EOF
sudo apt update
apt-cache policy snapd | head -n 6
```

`Candidate: (none)` with `Pin-Priority: -10` means the block is active. The `firefox*` and `thunderbird*` pins exist because those wrapper names would otherwise pull the snap back in; they must be combined with a real source for Firefox, which is the next step.

`sudo apt-mark hold snapd` is a weaker alternative that blocks upgrades but not a fresh install of a dependency. Use the pins.

## Install native Firefox and Thunderbird

Mozilla publishes both in one apt repository. Import the key and check the fingerprint rather than trusting the download:

```bash
sudo apt install -y wget gpg ca-certificates
sudo install -d -m 0755 /etc/apt/keyrings
wget -q https://packages.mozilla.org/apt/repo-signing-key.gpg -O- | sudo tee /etc/apt/keyrings/packages.mozilla.org.asc > /dev/null
gpg --show-keys --with-fingerprint /etc/apt/keyrings/packages.mozilla.org.asc
```

The fingerprint must be **`35BAA0B33E9EB396F59CA838C0BA5CE6DC6315A3`**. If it differs, stop and re-download; do not add the repository.

Add the source. Current Mozilla instructions use the deb822 format for Debian 13 and Ubuntu 24.10 and newer, and the one-line format for older releases:

```bash
sudo tee /etc/apt/sources.list.d/mozilla.sources > /dev/null <<'EOF'
Types: deb
URIs: https://packages.mozilla.org/apt
Suites: mozilla
Components: main
Signed-By: /etc/apt/keyrings/packages.mozilla.org.asc
EOF
```

```bash
sudo tee /etc/apt/preferences.d/mozilla > /dev/null <<'EOF'
Package: *
Pin: origin packages.mozilla.org
Pin-Priority: 1000
EOF
sudo apt update
sudo apt install -y firefox thunderbird
```

On an older release, replace the `.sources` file with:

```bash
echo 'deb [signed-by=/etc/apt/keyrings/packages.mozilla.org.asc] https://packages.mozilla.org/apt mozilla main' | sudo tee /etc/apt/sources.list.d/mozilla.list > /dev/null
```

Restore profiles if you backed them up:

```bash
cp -r ~/snap-backups/mozilla ~/.mozilla 2>/dev/null || true
cp -r ~/snap-backups/thunderbird ~/.thunderbird 2>/dev/null || true
```

Only do that once, before the first launch of the native browser. Copying a profile over a profile that already has newer state loses the newer state.

`firefox-esr` is available from the Debian repositories and, on Ubuntu, from `universe`. It is a reasonable choice for an old machine: a slower release cadence and less churn.

## Lighter browsers

If Firefox is still heavy with several tabs on 2 GB, a second browser for reading is cheaper than more RAM. All of these are native packages:

| Browser | Engine | Rough idle use | Install | Note |
| --- | --- | --- | --- | --- |
| Falkon | QtWebEngine (Chromium) | ~180–250 MB | `sudo apt install -y falkon` | Built-in ad blocking, light interface |
| GNOME Web (Epiphany) | WebKitGTK | ~150–220 MB | `sudo apt install -y epiphany-browser` | Fewer features, good with GTK desktops |
| LibreWolf | Gecko | ~300–400 MB | third-party repository | Firefox fork with telemetry removed; verify its source and signature yourself |
| Links2 | Text, optional graphics | under 15 MB | `sudo apt install -y links2` | Instant startup; fine for documentation and forums |

Whatever you choose, add an ad blocker. Blocking tracking scripts typically cuts the CPU spikes and memory per tab by a third or more on old hardware, which is a bigger win than switching browsers.

## Measure and verify

Take the numbers before and after a reboot, and keep them somewhere you will find them again:

```bash
systemd-analyze
free -m
df -h /
lsblk | grep -c loop || true
```

Typical change on a Core 2 Duo class machine with a hard disk: 2.5–4.5 GB of disk freed, 60–140 MB less idle RAM, loop devices down to zero, and a cold Firefox start falling from 12–20 seconds to a few seconds. Treat those as the shape of the improvement, not a promise; measure your own machine.

Confirm nothing snap-related remains:

```bash
command -v snap || echo "no snap command"
dpkg -l | grep -c snapd || true
systemctl list-units --all | grep -i snap || true
```

## Troubleshooting

| Message | Cause | Fix |
| --- | --- | --- |
| `cannot remove "core24": snap is being used by …` | A dependant is still installed | `snap list`, remove the app or runtime named, retry |
| `snap "firefox" has "remove-snap" change in progress` | An earlier removal is still running or was interrupted | `snap changes`; wait, or restart `snapd` and retry after a reboot |
| `E: Package 'firefox' has no installation candidate` | Ubuntu's wrapper is pinned and Mozilla's repository is missing or not updated | Re-check `/etc/apt/sources.list.d/mozilla.sources`, then `sudo apt update` |
| Menu still shows old snap entries | Desktop menu cache still lists removed files | Log out and back in, or `xfce4-panel -r && xfdesktop --reload` on XFCE |
| Firefox starts with a fresh profile | Profile not restored, or `--purge` deleted it | Restore from `~/snap-backups` before first launch |
| `Could not get lock /var/lib/dpkg/lock-frontend` | The unattended upgrade job is running | Wait, or follow [unattended upgrades](unattended-upgrades-operations.md); never delete the lock while `dpkg` runs |

## Putting Snap back

If a snap-only application becomes necessary, undo the block deliberately:

```bash
sudo rm -f /etc/apt/preferences.d/nosnap.pref
sudo apt update
sudo apt install -y snapd
```

Keep the Mozilla pin if you added it; otherwise a later `apt install firefox` may switch you back to the snap without asking.

Sources and checks: distilled in January 2027 from an external draft guide, corrected against the snap sets reported for Ubuntu 26.04 (which include `desktop-security-center` and `prompting-client` in addition to the older list) and against Mozilla's current repository instructions (fingerprint `35BAA0B33E9EB396F59CA838C0BA5CE6DC6315A3`, deb822 sources for Debian 13 and Ubuntu 24.10+). Source-only review: no system was de-snapped here. The disk, memory and launch-time figures are the draft's estimates, not measurements taken in this repository.
