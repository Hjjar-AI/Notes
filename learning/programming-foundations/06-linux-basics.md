# Guide 6: Linux Basics (Files, Permissions, Services, SSH)

[Programming foundations](README.md) · [Learning and research](../README.md)

Most servers run Linux. With about thirty commands you can deploy, check and repair your apps. Examples assume Ubuntu or Debian.

## Contents

1. The terminal
2. Moving around
3. Working with files
4. Reading and editing
5. Searching
6. Pipes and redirects
7. Users and sudo
8. Permissions
9. Processes and ports
10. Services with systemd
11. Installing software
12. Disk and memory
13. Network and firewall
14. SSH
15. Environment variables
16. Scheduled tasks and backups
17. Securing a new server
18. Dangerous commands
19. Practice lab
20. Cheat sheet

---

## 1. The terminal

The **terminal** is the window. The **shell** (usually `bash`) reads your commands.

```text
sam@server:~/myapp$ ls -la
\_/ \____/ \_____/  \____/
user machine folder command and options
```

- `Tab` completes names. Press it constantly.
- Up arrow repeats earlier commands. `Ctrl+R` searches them.
- `Ctrl+C` stops the running program.
- `Ctrl+L` clears the screen.
- Help: `man ls` (press `q` to quit) or `ls --help`.

Names are **case sensitive**: `App.py` and `app.py` are different files.

## 2. Moving around

```bash
pwd               # where am I?
ls                # list
ls -la            # long list, including hidden files
cd /var/log       # absolute path (starts with /)
cd nginx          # relative to where you are
cd ..             # one level up
cd ~              # home folder
cd -              # previous folder
```

| Folder | Contents |
|---|---|
| `/home/name` | A user's files |
| `/etc` | Settings |
| `/var/log` | Logs |
| `/var/www` | Web files |
| `/srv` | Data for services |
| `/tmp` | Temporary files |

Files starting with a dot, such as `.env`, are hidden.

## 3. Working with files

```bash
mkdir -p projects/app/logs      # create folders
touch notes.txt                 # create an empty file
cp notes.txt notes.bak          # copy
cp -r projects projects-copy    # copy a folder
mv notes.bak old.txt            # move or rename
rm old.txt                      # delete
rm -r projects-copy             # delete a folder and its contents
```

**There is no recycle bin.** `rm` is permanent. Use `ls` on the same path first, and consider `rm -i`, which asks before each file.

## 4. Reading and editing

```bash
cat file.txt            # print everything
less file.txt           # scroll; q quits, /word searches
head -n 20 file.txt
tail -n 50 file.log
tail -f file.log        # follow new lines
nano file.txt           # simple editor: Ctrl+O save, Ctrl+X exit
```

If you land in `vim` by accident: press `Esc`, type `:q!` and press Enter to leave without saving.

## 5. Searching

```bash
grep "error" app.log
grep -rn "SECRET_KEY" .                 # in all files, with line numbers
grep -i "warning" app.log               # ignore case
find . -name "*.py"
find . -type f -size +100M
which python
```

## 6. Pipes and redirects

```bash
ps aux | grep gunicorn          # send output to another command
ls -la > list.txt               # write to a file (overwrites)
echo "more" >> list.txt         # append
python app.py > out.log 2>&1    # normal output and errors together
grep " 500 " access.log | wc -l # count lines
```

`>` erases the old content without asking.

## 7. Users and sudo

- Each file and process belongs to a user and a group.
- `root` can do anything.
- `sudo command` runs one command as root.

```bash
whoami
id
sudo adduser deploy
sudo usermod -aG sudo deploy     # allow sudo
```

Don't work as root all day. Don't run your web app as root. If a command fails, understand why before adding `sudo`: creating files as root inside your project causes permission problems later.

## 8. Permissions

```text
-rwxr-x---  1 sam  developers  1024  deploy.sh
\________/     \_/  \________/
permissions   owner   group
```

Read the permission string in parts:

```text
-      rwx      r-x      ---
type   owner    group    others
```

| Letter | On a file | On a folder |
|---|---|---|
| `r` (4) | Read it | List its names |
| `w` (2) | Change it | Create, delete, rename inside |
| `x` (1) | Run it | Enter it |

Add the numbers for each part:

| Number | Means | Typical use |
|---|---|---|
| `755` | owner all, others read and enter | Folders, scripts |
| `644` | owner write, others read | Normal files |
| `600` | only the owner | `.env`, private keys |
| `700` | only the owner, can enter | `~/.ssh` |

```bash
chmod 600 .env
chmod +x deploy.sh
./deploy.sh
sudo chown sam:developers file
sudo chown -R www-data:www-data /var/www/myapp
```

**Never use `chmod -R 777`.** It lets every user change your files. It hides the real problem, which is usually the wrong owner.

### "Permission denied" checklist

1. Which user is the program running as?
2. Who owns the file? (`ls -l`)
3. Can that user enter **every** parent folder? Check with `namei -l /full/path`.
4. SQLite needs write access to the database file **and** its folder.

If your `.env` is `600` and owned by you, a service running as another user can't read it itself. systemd reads an `EnvironmentFile` before switching to that user, but code that opens `.env` directly runs as the service user.

## 9. Processes and ports

A running program is a **process** with an ID (PID).

```bash
ps aux | grep python
top                          # live view, q quits
sudo ss -tlnp                # which program listens on which port
sudo lsof -i :8000
kill 1234                    # ask to stop
kill -9 1234                 # force, last resort
```

In `ss` output, `127.0.0.1:8000` accepts only this machine. `0.0.0.0:8000` accepts connections on every IPv4 interface.

## 10. Services with systemd

A **service** is a program that runs in the background, starts at boot and restarts after a crash.

```bash
sudo systemctl status myapp
sudo systemctl start myapp
sudo systemctl stop myapp
sudo systemctl restart myapp
sudo systemctl reload nginx      # re-read settings without stopping
sudo systemctl enable myapp      # start at boot
sudo systemctl disable myapp
sudo systemctl daemon-reload     # after editing a unit file
journalctl -u myapp -n 100 -f
```

A unit file (`/etc/systemd/system/myapp.service`):

```ini
[Unit]
Description=My app
After=network.target

[Service]
User=www-data
WorkingDirectory=/srv/myapp
EnvironmentFile=/srv/myapp/.env
ExecStart=/srv/myapp/.venv/bin/gunicorn app:app --bind 127.0.0.1:8000
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

Use full paths. A service does not use your activated virtual environment or your shell settings.

`enable` and `start` are different: one is "at boot", the other is "now". `enable --now` does both.

## 11. Installing software

```bash
sudo apt update              # refresh the list
sudo apt upgrade             # install updates
sudo apt install nginx git sqlite3 python3-venv
apt search redis
```

Don't pipe unknown scripts from the internet straight into `sudo bash`. Download, read, then run.

## 12. Disk and memory

```bash
df -h                    # free disk space
du -sh * | sort -h       # which folders are big
free -h                  # memory
uptime                   # load
```

A full disk causes strange errors. Check `df -h` early when something odd happens. Logs can be trimmed with `sudo journalctl --vacuum-time=14d`.

## 13. Network and firewall

```bash
ip addr
ip route
ping -c 4 example.com
curl -I https://example.com
```

The `ufw` firewall. **Allow SSH before enabling**, or you can lock yourself out:

```bash
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status numbered
```

Docker publishes ports in a way that can bypass `ufw` rules, so check published ports separately.

## 14. SSH

SSH is a secure terminal on another machine.

```bash
ssh sam@203.0.113.10
```

### Keys instead of passwords

On your own computer:

```bash
ssh-keygen -t ed25519
ssh-copy-id sam@203.0.113.10
ssh sam@203.0.113.10
```

- `~/.ssh/id_ed25519` is private. Never share it. Give it a passphrase.
- `~/.ssh/id_ed25519.pub` is public and goes on servers.

### Shortcuts

`~/.ssh/config`:

```text
Host myserver
    HostName 203.0.113.10
    User sam
    IdentityFile ~/.ssh/id_ed25519
```

Now `ssh myserver` works.

### Copying files

```bash
scp file.txt myserver:/home/sam/
rsync -avz --exclude .venv --exclude .env --exclude node_modules ./ myserver:/srv/myapp/
```

`rsync --delete` removes files on the target that don't exist at the source. Try with `--dry-run` first.

## 15. Environment variables

```bash
export SECRET_KEY="example-only"
echo "$SECRET_KEY"
printenv | sort
```

These last only for the current shell. To load a simple `.env` file you trust:

```bash
set -a
source .env
set +a
```

Keep secrets out of Git and use `chmod 600` on secret files.

## 16. Scheduled tasks and backups

`/srv/myapp/backup.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

mkdir -p /srv/backups
sqlite3 /srv/myapp/db.sqlite3 ".backup /srv/backups/db-$(date +%F).db"
find /srv/backups -name 'db-*.db' -mtime +14 -delete
```

```bash
chmod +x /srv/myapp/backup.sh
crontab -e
```

Add this line to run it every night at 03:00:

```text
0 3 * * * /srv/myapp/backup.sh >> /home/sam/backup.log 2>&1
```

The five fields are minute, hour, day of month, month, day of week. The user whose crontab it is needs permission to read the database and write the backup folder. Run the script by hand once, and copy backups to another machine.

## 17. Securing a new server

1. Update: `sudo apt update && sudo apt upgrade`.
2. Create a normal user with sudo.
3. Set up SSH keys and test them.
4. Turn on the firewall, SSH first.
5. Turn off SSH password login. Keep your current session open while doing this.

```bash
sudo nano /etc/ssh/sshd_config.d/00-hardening.conf
```

```text
PasswordAuthentication no
PermitRootLogin no
```

```bash
sudo sshd -t                                   # check for mistakes
sudo systemctl reload ssh
sudo sshd -T | grep -i passwordauthentication  # confirm
```

Then open a **second** terminal and log in. Close the first only when that works.

6. Consider automatic security updates (`unattended-upgrades`) and `fail2ban`.

## 18. Dangerous commands

| Command | Risk |
|---|---|
| `rm -rf something` | Deletes without asking. An empty variable in the path can be disastrous |
| `chmod -R 777` | Everyone can change everything |
| `dd` | Can overwrite a whole disk |
| `mkfs` | Formats a disk |
| `> file` | Empties the file |
| `curl ... \| sudo bash` | Runs unknown code as root |
| `ufw enable` without SSH allowed | Locks you out |

When AI suggests a command with `sudo`, ask: "What does each part do, and how do I undo it?"

## 19. Practice lab

```bash
mkdir -p ~/lab/site && cd ~/lab
echo "hello" > site/index.html
ls -la site
chmod 600 site/index.html
ls -l site/index.html
chmod 644 site/index.html
cd site
python3 -m http.server 8000
```

In a second terminal:

```bash
curl -i http://127.0.0.1:8000/
ss -tln | grep 8000
```

Stop the server with `Ctrl+C`, try `curl` again and read the error.

More challenges:

1. Write a script that prints the date and disk space.
2. Find every `.md` file in your home folder.
3. Make a file only you can read.

## 20. Cheat sheet

```text
WHERE    pwd  ls -la  cd
FILES    mkdir -p  cp -r  mv  rm  (no undo)
READ     cat  less  tail -f  nano
FIND     grep -rn  find . -name
PERMS    chmod 644/755/600  chown user:group  namei -l
PROCESS  ps aux  top  kill  ss -tlnp
SERVICE  systemctl status|restart|enable --now  journalctl -u NAME -f
SYSTEM   apt update  df -h  du -sh  free -h
REMOTE   ssh  ssh-copy-id  scp  rsync --dry-run
```

## Go deeper

- [Linux command-line cheat sheet](../../systems/linux/linux-command-line-cheat-sheet.md)
- [SSH on Ubuntu](../../systems/linux/ssh-on-ubuntu.md)
- [systemd services and timers](../../systems/linux/systemd-services-and-timers.md)
- [Firewall basics with ufw](../../systems/linux/firewall-basics-with-ufw.md)
- [New Linux server checklist](../../operations/server-administration/new-linux-server-checklist.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Commands and service syntax were checked against the current systemd and OpenSSH manuals; the unit files are examples and were not installed here. Source-only review: nothing in it was executed end to end on the target stack.
