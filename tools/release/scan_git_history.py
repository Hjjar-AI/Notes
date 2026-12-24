#!/usr/bin/env python3
"""Scan all Git history with a checksum-pinned gitleaks, printing counts only.

  scan_git_history.py --archive gitleaks_X_linux_x64.tar.gz --sha256 <published> --report-dir private/

Download the archive yourself from the official release and take the checksum from
there. The detailed report stays in --report-dir (mode 600); never upload it.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path


def scan(args):
    if hashlib.sha256(args.archive.read_bytes()).hexdigest() != args.sha256.lower():
        raise ValueError('scanner checksum mismatch')
    os.umask(0o077)
    args.report_dir.mkdir(parents=True, exist_ok=True)
    report = args.report_dir / 'findings.json'
    report.touch(exist_ok=False)
    with tempfile.TemporaryDirectory() as temporary:
        executable = Path(temporary) / 'gitleaks'
        with tarfile.open(args.archive) as bundle:
            member = bundle.getmember('gitleaks')
            if not member.isfile():
                raise ValueError('expected a regular file')
            executable.write_bytes(bundle.extractfile(member).read())
        executable.chmod(0o700)
        with (args.report_dir / 'scanner.log').open('wb') as log:
            code = subprocess.run([str(executable), 'git', str(args.repo), '--log-opts=--all', '--redact=100',
                                   '--report-format=json', '--report-path', str(report), '--no-banner'],
                                  stdout=log, stderr=log, timeout=600).returncode
    # gitleaks: 0 clean, 1 findings. Anything else is an incomplete scan, not a pass.
    if code not in (0, 1) or not report.stat().st_size:
        raise ValueError('scan incomplete')
    findings = json.loads(report.read_text())
    if not isinstance(findings, list) or (code == 1 and not findings):
        raise ValueError('invalid report')
    return len(findings)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--archive', type=Path, required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--report-dir', type=Path, required=True)
    parser.add_argument('--repo', type=Path, default=Path('.'))
    try:
        count = scan(parser.parse_args())
    except Exception:
        sys.exit('History scan failed or incomplete. No pass claimed.')
    print(f'Scan complete; {count} findings need private review.')
    return 1 if count else 0


if __name__ == '__main__':
    sys.exit(main())
