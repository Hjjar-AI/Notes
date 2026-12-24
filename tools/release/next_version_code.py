#!/usr/bin/env python3
"""Suggest the next version code. Read-only: it reserves nothing.

Takes the highest of a local counter file, tags on the remote named
<prefix><number>, and a floor for builds already handed out, then adds one.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

MAXIMUM = 2_100_000_000  # Google Play's versionCode limit


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--counter', type=Path, required=True)
    parser.add_argument('--remote', default='origin')
    parser.add_argument('--tag-prefix', default='build/')
    parser.add_argument('--floor', type=int, default=0, help='highest code already distributed')
    args = parser.parse_args()
    try:
        # A missing counter is an error, not zero: silently restarting would reuse codes.
        local = int(args.counter.read_text().strip())
        output = subprocess.run(['git', 'ls-remote', '--tags', args.remote], capture_output=True,
                                text=True, timeout=30, check=True).stdout
    except (OSError, ValueError, subprocess.SubprocessError):
        sys.exit('Cannot read the counter or remote tags; preserve existing counters.')
    pattern = re.compile(r'refs/tags/' + re.escape(args.tag_prefix) + r'(\d+)(?:\^\{\})?$', re.M)
    code = max(local, args.floor, *map(int, pattern.findall(output)), 0) + 1
    if code > MAXIMUM:
        sys.exit('Version sequence exhausted; do not reset it')
    print(f'Next suggested code: {code}. This is not a reservation.')


if __name__ == '__main__':
    main()
