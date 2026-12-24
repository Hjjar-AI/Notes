#!/usr/bin/env bash
# Example nightly backup. Edit the database name, paths and destination.
set -euo pipefail

stamp=$(date +%F)
dest=/var/backups/myapp
mkdir -p "$dest"

pg_dump --format=custom --file="$dest/app-$stamp.dump" app
pg_restore --list "$dest/app-$stamp.dump" > /dev/null   # fail if the archive is unreadable

# Keep 14 days locally; copy off the machine separately (rsync, restic, ...).
find "$dest" -name 'app-*.dump' -mtime +14 -delete

date -u +%FT%TZ > "$dest/last-success"
