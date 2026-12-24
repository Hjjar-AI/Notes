#!/usr/bin/env python3
"""Run several independent commands (for example two build variants).

A failure does not stop the others, and the exit code stays non-zero.

  run_each.py --print './gradlew assembleDebug' './gradlew assembleDemoDebug'
"""
import argparse
import shlex
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--print', action='store_true', help='show the commands and run nothing')
    parser.add_argument('commands', nargs='+')
    args = parser.parse_args()
    outcome = 0
    for text in args.commands:
        command = shlex.split(text)
        print(shlex.join(command), flush=True)
        if not args.print:
            try:
                outcome = subprocess.run(command).returncode or outcome
            except KeyboardInterrupt:
                return 130
            except OSError as error:
                print(error, file=sys.stderr)
                outcome = 127
    return outcome


if __name__ == '__main__':
    sys.exit(main())
