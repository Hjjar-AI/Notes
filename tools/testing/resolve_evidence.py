#!/usr/bin/env python3
"""Find retained evidence by its original path after it was moved or archived.

manifest.json sits in the evidence folder:

  {"moves": [{"from": "runs/old", "to": "evidence/2026/old"}],
   "archives": [{"path": "packed/2026.zip", "root": "evidence/2026", "files": ["old/log.txt"]}]}

The longest matching move wins. --extract writes an archived file to stdout.
"""
import argparse
import json
import shutil
import sys
import tarfile
from pathlib import Path
from zipfile import ZipFile


def locate(base, key):
    manifest = json.loads((base / 'manifest.json').read_text())
    for move in sorted(manifest.get('moves', []), key=lambda m: len(m['from']), reverse=True):
        if key == move['from'] or key.startswith(move['from'] + '/'):
            key = move['to'] + key[len(move['from']):]
            break
    for archive in manifest.get('archives', []):
        prefix = archive['root'] + '/'
        if key.startswith(prefix) and key[len(prefix):] in archive['files']:
            return base / archive['path'], key[len(prefix):]
    return base / key, None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('base', type=Path, help='evidence folder holding manifest.json')
    parser.add_argument('path', help='original or current path, relative to the folder')
    parser.add_argument('--extract', action='store_true')
    args = parser.parse_args()
    target, member = locate(args.base, args.path)
    if not target.exists():
        parser.exit(1, 'No retained file at this path; check retirement records.\n')
    if not args.extract:
        print(target if member is None else f'{target} :: {member}')
        return
    if member is None:
        parser.exit(2, 'Not archived; open the file directly.\n')
    # Stream the member only; never unpack a whole archive over existing files.
    if '.tar' in target.name:
        with tarfile.open(target) as archive, archive.extractfile(member) as source:
            shutil.copyfileobj(source, sys.stdout.buffer)
    else:
        with ZipFile(target) as archive, archive.open(member) as source:
            shutil.copyfileobj(source, sys.stdout.buffer)


if __name__ == '__main__':
    main()
