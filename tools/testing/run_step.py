#!/usr/bin/env python3
"""Run one build or test command and keep evidence tied to what was actually run.

Records the command, commit, source hashes, log, exit code and the reports written
during this run (older reports are ignored). Exits with the command's exit code.

  run_step.py --out runs/unit --source 'src/**/*.py' --report 'build/**/*.xml' -- pytest -q

To retry, use a new --out folder and select only the failed tests.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path


def files(patterns):
    return sorted({p for pattern in patterns for p in Path.cwd().glob(pattern) if p.is_file()})


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--out', type=Path, required=True, help='new folder for this run')
    parser.add_argument('--source', action='append', default=[], help='glob of inputs to hash')
    parser.add_argument('--report', action='append', default=[], help='glob of reports to keep')
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not command:
        parser.error('give the command after --')
    args.out.mkdir(parents=True, exist_ok=False)

    def save(name, value):
        (args.out / name).write_text(json.dumps(value, indent=2) + '\n')

    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout.strip())
    # Do not put secrets on the command line: it is stored here.
    save('command.json', command)
    save('source-sha256.json', {str(p.relative_to(Path.cwd())): hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in files(args.source)})
    # Compare with a snapshot: file timestamps can lag the system clock slightly.
    before = {p: p.stat().st_mtime_ns for p in files(args.report)}
    started = time.time_ns()
    with (args.out / 'output.log').open('w') as log:
        code = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT).returncode
    for report in files(args.report):
        if before.get(report) != report.stat().st_mtime_ns:
            target = args.out / 'reports' / report.relative_to(Path.cwd())
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(report, target)
    save('result.json', {'exitCode': code, 'commit': commit, 'dirty': dirty,
                         'startedNs': started, 'endedNs': time.time_ns()})
    print(f'{args.out}: exit {code}')
    return code


if __name__ == '__main__':
    sys.exit(main())
