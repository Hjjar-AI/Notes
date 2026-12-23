# Linux command line cheat sheet

Commands for Debian and Ubuntu style systems. Use `man command` or `command --help` for detail. Prefix with `sudo` only when a command needs administrator rights, and read a destructive command twice before pressing Enter.

## Files and directories

| Goal | Command |
| --- | --- |
| Where am I | `pwd` |
| List with sizes and hidden files | `ls -lah` |
| Tree view to two levels | `tree -L 2` (install with `sudo apt install tree`) |
| Create nested directories | `mkdir -p a/b/c` |
| Copy a directory | `cp -a source/ dest/` |
| Move or rename | `mv old new` |
| Delete a file | `rm file` |
| Delete a directory tree (irreversible) | `rm -r dir/` |
| Preview what a glob matches before deleting | `ls -d pattern*` |
| File type | `file name` |
| Disk use of folders, largest last | `du -sh * \| sort -h` |

## View and process text

| Goal | Command |
| --- | --- |
| Page through a file | `less file` (`/text` searches, `q` quits) |
| First or last lines | `head -n 20 file`, `tail -n 20 file` |
| Follow a growing log | `tail -f file.log` |
| Count lines, words | `wc -l file` |
| Search text in files | `grep -rn "text" path/` |
| Case-insensitive, with context | `grep -rniC 2 "text" path/` |
| Fast recursive search if installed | `rg "text" path/` |
| Sort and de-duplicate | `sort file \| uniq -c \| sort -nr` |
| Print column 2 | `awk '{print $2}' file` |
| Replace text in a stream | `sed 's/old/new/g' file` |
| Edit in place after making a backup | `sed -i.bak 's/old/new/g' file` |
| Compare files | `diff -u a b` |

## Find files

```bash
find . -name "*.log" -mtime +7          # logs older than 7 days
find . -type f -size +100M              # files over 100 MB
find . -name "*.tmp" -print             # preview first
find . -name "*.tmp" -delete            # then delete
```

## Pipes and redirection

| Syntax | Meaning |
| --- | --- |
| `cmd > file` | Write output, replacing the file |
| `cmd >> file` | Append output |
| `cmd 2> errors.txt` | Write errors only |
| `cmd > out.txt 2>&1` | Write output and errors together |
| `cmd1 \| cmd2` | Feed the output of one command into the next |
| `cmd \| tee out.txt` | Show output and save it |
| `cmd1 && cmd2` | Run the second only if the first succeeded |
| `cmd1 \|\| cmd2` | Run the second only if the first failed |

## Permissions and ownership

```bash
ls -l file
chmod 644 file          # owner read/write, others read
chmod 755 script.sh     # owner full, others read/execute
chmod +x script.sh      # add execute
chmod 600 ~/.ssh/id_ed25519     # private keys must not be readable by others
chown user:group file
sudo chown -R user:group dir/
```

Digits are owner, group and others; read is 4, write is 2, execute is 1. Avoid `chmod 777`. If a program needs write access, give it to the right owner or group instead. Multi-user layouts are covered in [Multiple Linux accounts](../Shared%20Administration/Multiple%20Linux%20Accounts.md).

## Processes

| Goal | Command |
| --- | --- |
| Interactive view | `top` or `htop` |
| List processes | `ps aux` |
| Find a process | `pgrep -a name` |
| Ask a process to stop | `kill PID` |
| Force stop as a last resort | `kill -9 PID` |
| Stop by name | `pkill name` |
| Run in the background | `command &` |
| Keep running after logout | `nohup command > out.log 2>&1 &` |
| Which process uses a port | `sudo ss -ltnp 'sport = :8000'` |
| Which process has a file open | `lsof path` |

For anything that should survive reboots or restart on failure, use a service: see [systemd services and timers](systemd-services-and-timers.md).

## Disk and memory

| Goal | Command |
| --- | --- |
| Free space by file system | `df -h` |
| Block devices | `lsblk -f` |
| Memory | `free -h` |
| Largest folders in `/var` | `sudo du -xh /var --max-depth=2 \| sort -h \| tail` |
| Inodes (when space is free but writes fail) | `df -i` |
| Drive health summary | `sudo smartctl -H /dev/sda` (package `smartmontools`) |

## Packages (apt)

```bash
sudo apt update
sudo apt install package
sudo apt upgrade
apt search keyword
apt show package
dpkg -l | grep package
sudo apt remove package          # keep configuration
sudo apt purge package           # remove configuration too
sudo apt autoremove
```

## Networking quick checks

```bash
ip -br addr             # addresses per interface
ip route                # routes and default gateway
ss -tulpn               # listening ports with owners (sudo shows all)
curl -I https://example.com
ping -c 4 192.0.2.1
```

More in the [network troubleshooting toolkit](../../Networking/network-troubleshooting-toolkit.md).

## Archives and transfer

```bash
tar -czf backup.tar.gz folder/      # create
tar -tzf backup.tar.gz              # list
tar -xzf backup.tar.gz -C /target   # extract into a directory
zip -r out.zip folder/
unzip out.zip -d target/
rsync -avh --progress source/ user@host:/path/dest/
scp file user@host:/path/
sha256sum file                      # verify integrity
```

A trailing slash on the `rsync` source copies the folder's contents; without it the folder itself is copied. Add `--dry-run` first.

## Environment and shell

```bash
echo "$PATH"
export NAME=value                    # current shell and children only
printenv NAME
alias ll='ls -lah'
history | tail
!!                                   # repeat the last command
sudo !!                              # repeat it with sudo
```

Put persistent variables and aliases in `~/.bashrc` or `~/.profile`, then run `source ~/.bashrc`. For scripts see the [Bash scripting guide](../../Software%20Design/References/Bash%20Scripting%20Guide.md).

## Shell shortcuts

| Keys | Action |
| --- | --- |
| `Ctrl+C` | Interrupt |
| `Ctrl+D` | End of input, exit |
| `Ctrl+R` | Search history |
| `Ctrl+A` / `Ctrl+E` | Start / end of line |
| `Ctrl+L` | Clear screen |
| `Tab` | Complete |

[Linux index](README.md) · [Systems index](../README.md)
