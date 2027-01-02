---
title: Termux Encyclopedia - the command line and package management
---

# Termux encyclopedia — the command line and package management

[Termux encyclopedia](termux-encyclopedia.md) · [Termux](README.md) · [Library index](../../README.md)

The Linux command line on a phone, and how `pkg`/`apt` actually work here: repositories, mirrors, keys and upgrades.

Part of the [Termux encyclopedia](termux-encyclopedia.md). The text below is the original reference, unchanged; each file ends with a **current practice** section written in January 2027.

## In this volume

- Part 3: The Linux Command Line – An Exhaustive Reference
- Part 4: Package Management – The Heart of Termux

---

## Part 3: The Linux Command Line – An Exhaustive Reference

### 3.1 File System Navigation and Management

Command Syntax Description Extended Notes
ls ls -la List files and directories. -l (long format), -a (all, including hidden), -h (human-readable sizes).
cd cd ~/storage/downloads Change directory. cd - returns to the previous directory.
pwd pwd Print working directory. Shows absolute path.
mkdir mkdir -p project/src Create a directory. -p creates parent directories if they don't exist.
rmdir rmdir empty_folder Remove an empty directory. Fails if folder is not empty.
rm rm -rf folder_name Remove files or directories. DANGEROUS: -r recursive, -f force. Use with extreme caution.
cp cp -r source dest Copy files or directories. -r for directories, -i for interactive prompt.
mv mv old_name new_name Move or rename. Can also move files between directories.
touch touch file.txt Create empty file or update timestamp. Also used to create lock files.
cat cat file.txt Display file content. Use less for large files.
less less log.txt View file content page by page. Press q to quit, / to search.
head head -n 20 file.txt Display first N lines. Default is 10.
tail tail -f log.txt Display last N lines, with real-time updates. -f for "follow" (great for logs).
ln ln -s target link Create symbolic links. -s for symbolic (soft) link. Hard links are not supported on Android.

### 3.2 Text Processing and Searching

Command Syntax Description Advanced Use
grep grep "error" log.txt Search for patterns. -r recursive, -i case-insensitive, -v invert.
ripgrep (rg) rg "TODO" ./src Faster, modern grep. Automatically ignores .gitignore files.
sed sed 's/old/new/g' file.txt Stream editor. Can replace text in files directly with -i.
awk awk '{print $1}' data.csv Pattern scanning and text processing. Powerful for data extraction and reporting.
cut cut -d',' -f2 data.csv Extract columns from delimited files. -d delimiter, -f field.
sort sort -n file.txt Sort lines. -n numeric, -r reverse, -u unique.
uniq uniq -c file.txt Report or omit repeated lines. -c count occurrences.
wc wc -l file.txt Word count. -l lines, -w words, -c characters.

### 3.3 Process Management

Command Description
ps aux List all running processes.
top Real-time process viewer.
htop Enhanced top with mouse support.
kill PID Terminate a process by ID.
killall process_name Terminate all processes with that name.
jobs List background jobs in the current shell.
bg Resume a suspended job in the background.
fg Bring a background job to the foreground.
nohup Run a command immune to hangups (use & to background).

### 3.4 Disk and Storage Management

Command Description
df -h Show disk usage for all mounted file systems.
du -sh * Show total size of each item in the current directory.
du -h --max-depth=1 Show sizes of subdirectories.
mount Show mounted file systems.
umount Unmount a file system (requires root/proot).

### 3.5 User and Permissions Management

Command Description
whoami Show current username.
passwd Change password for the current user.
chmod Change file permissions (e.g., chmod +x script).
chown Change file ownership (requires root/proot).
su Switch user (requires root/proot).

### 3.6 The Hidden Power: Environment Variables

Environment variables configure the behavior of the shell and programs.

Variable Description Example
PATH List of directories to search for executables. export PATH=$PATH:~/bin
HOME Home directory. Default is /data/data/com.termux/files/home.
PREFIX Termux installation directory. Default is /data/data/com.termux/files/usr.
TERM Terminal type. export TERM=xterm-256color
EDITOR Default text editor. export EDITOR=nano
LANG Language/locale setting. export LANG=en_US.UTF-8

---


## Part 4: Package Management – The Heart of Termux

### 4.1 Understanding the pkg Command

pkg is a wrapper around apt that automatically handles permissions and fixes common issues. Use pkg in all cases to avoid problems.

#### 4.1.1 Core pkg Commands

Command Description Example
pkg update Refresh the package list. pkg update
pkg upgrade Upgrade all installed packages. pkg upgrade -y
pkg install Install a package. pkg install python
pkg uninstall Remove a package. pkg uninstall vim
pkg list-installed List installed packages. pkg list-installed
pkg search Search for a package. pkg search ffmpeg
pkg show Show package details. pkg show nodejs
pkg files List files installed by a package. pkg files git
pkg reinstall Reinstall a package. pkg reinstall openssh
pkg clean Remove downloaded .deb files (frees space). pkg clean

#### 4.1.2 Repository Management

Termux uses multiple repositories to organize packages:

Repository Purpose Installation Command
main Core packages (default). Included.
root Packages that require root (still usable with proot). pkg install root-repo
x11 Graphical and desktop-related packages. pkg install x11-repo
tur Third-party user repository (code-server, etc.). pkg install tur-repo

To change the mirror (if downloads are slow):

```bash
termux-change-repo
```

Controls: SPACE to select, ENTER to confirm.

### 4.2 Advanced Package Management with apt

While pkg is recommended, you can also use apt directly for more granular control.

Command Description
apt update Update package index.
apt upgrade Upgrade packages.
apt install Install package.
apt remove Remove package.
apt purge Remove package and configuration files.
apt autoremove Remove unused dependencies.
apt clean Clean package cache.

### 4.3 The Complete Package Catalog (Essential Picks)

Category Package Description
Essentials python Python 3 interpreter.
 git Version control.
 curl HTTP client.
 wget Download utility.
 nano Simple text editor.
 vim Advanced text editor.
 openssh SSH client and server.
 termux-api Hardware integration.
 proot User-space chroot.
Development clang C/C++ compiler.
 gcc GNU C compiler (alternative).
 make Build automation.
 cmake Cross-platform build system.
 nodejs JavaScript runtime.
 ruby Ruby interpreter.
 golang Go language.
 rust Rust language.
 openjdk-17 Java development kit.
 php PHP interpreter.
 lua Lua interpreter.
Networking nmap Network scanner.
 iperf3 Bandwidth measurement.
 tcpdump Packet capture.
 netcat-openbsd Networking Swiss Army knife.
 dnsutils DNS tools (dig, nslookup).
Text Processing ripgrep Faster grep.
 jq JSON processor.
 yq YAML processor.
 csvkit CSV manipulation tools.
Multimedia ffmpeg Audio/video conversion.
 yt-dlp YouTube/downloader.
 imagemagick Image editing.
 exiftool Metadata viewer/editor.
 mpv Media player.
System Tools htop Interactive process viewer.
 tmux Terminal multiplexer.
 zsh Enhanced shell.
 fish Friendly interactive shell.
 cronie Cron scheduler.
 rsync Fast file synchronization.
 rclone Cloud storage sync.
 proot-distro Install Linux distros.
Database sqlite Lightweight SQL database.
 mariadb MySQL compatible.
Web Servers nginx High-performance web server.
 apache2 Apache web server.
Fun cmatrix Matrix rain.
 sl ASCII train.
 cowsay Talking cow.
 figlet ASCII banners.
 lolcat Rainbow output.

---


---


## Current practice: mirrors, keys and the repositories you cannot un-see

*Added January 2027, from the Termux wiki package-management page and the mirror list linked there.*

### `pkg update` fails: read the error, pick one of three fixes

| Error | Cause | Fix |
| --- | --- | --- |
| `404 Not Found` on every repository | Mirror is stale or the release it served was rotated | `termux-change-repo` |
| `Signature verification failed` / `NO_PUBKEY` | Keyring out of date, or a mirror serving a mismatched `Release` | `pkg upgrade termux-keyring`, then `termux-change-repo` |
| `E: Unable to locate package X` | Package in a repo you have not added, or a mirror with an incomplete index | Add the repo (`x11-repo`, `root-repo`), or switch mirror |
| `dpkg was interrupted` | A previous install was killed mid-way (often by the phantom-process killer) | `dpkg --configure -a`, then `apt --fix-broken install` |

`termux-change-repo` is the tool the project ships for exactly this: a menu of mirrors (Grimler in Europe, A1RM9, Cloudflare/Hetzner-backed mirrors), and it rewrites `/etc/apt/sources.list` for you. Switching to the geographically nearest working mirror fixes the majority of "Termux is broken" reports.

Resist `apt update --allow-insecure-repositories` and `--allow-unauthenticated`. They suppress the check that exists to stop a mirror from shipping a modified binary, and the resulting state is worse than the error message.

### The three optional repositories

```bash
pkg install x11-repo      # X11 packages: termux-x11, tigervnc, desktop apps
pkg install root-repo     # tools that need a rooted device (tsu, tcpdump); useless without root
pkg install tur-repo      # Termux User Repository: extra/experimental packages, community built
```

`tur-repo` deserves a warning: it contains community builds that are **not** built against the same library versions as the main repository, so installing something from it can pull a newer `libllvm` or `libcurl` and leave every other package complaining about a missing symbol. When that happens the fix is to remove the package you installed, `pkg remove tur-repo`, and reinstall anything it upgraded:

```bash
pkg remove <package>
pkg remove tur-repo
pkg update && pkg upgrade -y        # reconcile against main
```

If a binary fails with `CANNOT LINK EXECUTABLE ... library "libX.so" not found`, a `tur-repo` remnant is the first hypothesis — see [troubleshooting](termux-encyclopedia-08-use-cases-and-troubleshooting.md).

### `pkg` versus `apt`

`pkg` is a thin wrapper that sets the right flags and paths; `apt` is the real thing underneath.

| Task | Command | Notes |
| --- | --- | --- |
| Update index | `pkg update` | `apt update` works identically |
| Upgrade everything | `pkg upgrade` | Asks before replacing config files; `-y` for scripts |
| Install | `pkg install git` | Multiple packages in one call, one transaction |
| Search | `pkg search <term>` | Searches names and descriptions |
| Which package owns a file | `pkg files <pkg>` | Also `dpkg -S /path/to/file` |
| Package info | `pkg show <pkg>` | Version, size, dependencies |
| Remove | `pkg uninstall <pkg>` | `pkg remove` is the same |
| Autoremove orphans | `pkg autoclean` | `apt autoremove` is more thorough |
| Reinstall | `pkg reinstall <pkg>` | Faster than remove + install, keeps config |
| Clean the cache | `pkg clean` | Frees `$PREFIX/var/cache/apt`; useful when storage is tight |

The distinction that matters in practice: **`pkg upgrade` is not safe to interrupt**. A killed upgrade (battery saver, phantom killer, a closed terminal) leaves `dpkg` in a half-configured state, and the next command refuses to run until `dpkg --configure -a` completes.

### Where everything lives

```
/data/data/com.termux/files/usr/     $PREFIX — the whole Linux userland (~2 GB typical)
/data/data/com.termux/files/home/    $HOME — your files, dotfiles, projects
~/storage/shared/                    /sdcard, via termux-setup-storage
$TMPDIR                              temporary; cleared by Android, not by you
```

`$PREFIX` is the answer to "where did this go?" for anything installed by `pkg`, and `df -h $PREFIX` is the answer to "why did the install fail with `ENOSPC`". Termux lives in the app's private data directory, so app storage usage in Android settings grows with every `pkg install` and is not visible as media.

### What is genuinely not available

The list is short and worth internalising so you stop looking for workarounds:

- **No systemd.** There is no PID 1 of yours; process supervision is `termux-services` (runit) or plain `nohup`/`tmux`.
- **No root**, unless the device is rooted and you run `tsu`. Most `ip`, `iptables`, `mount` and raw-socket operations need it.
- **No Docker or LXC.** Namespaces are unavailable to unprivileged apps; `proot-distro` gives you a root filesystem *without* kernel isolation, which is enough for userspace software and not enough for containers.
- **No kernel modules, no custom kernels, no `io_uring` tuning.** You are a guest of Android's kernel.
- **Ports below 1024** are not bindable. `sshd` uses 8022 for this reason; web servers use 8080.

What *is* available is a full compiler toolchain (`clang`, `rust`, `golang`, `python`, `nodejs`), the usual Unix text tools, and `git` — which is enough for development, automation and most server-side work.

---

[Back to the encyclopedia index](termux-encyclopedia.md) · [Termux](README.md)
