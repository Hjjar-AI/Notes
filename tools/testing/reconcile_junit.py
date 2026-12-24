#!/usr/bin/env python3
"""Combine JUnit XML from an initial run and its retries: the latest result per test wins.

Give run folders oldest first. Each folder's XML is searched recursively.
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def status(case):
    for tag, name in (('failure', 'failed'), ('error', 'error'), ('skipped', 'skipped')):
        if case.find(tag) is not None:
            return name
    return 'passed'


def reconcile(folders):
    latest, history = {}, []
    for folder in folders:
        for report in sorted(folder.rglob('TEST-*.xml')):
            # The path inside the run keeps variants and device/JVM results apart.
            suite = report.parent.relative_to(folder).as_posix()
            for case in ET.parse(report).getroot().iter('testcase'):
                test = f"{case.get('classname', '')}#{case.get('name', '')}"
                entry = {'suite': suite, 'test': test, 'status': status(case), 'report': str(report)}
                history.append(entry)
                latest[(suite, test)] = entry
    return latest, history


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('runs', nargs='+', type=Path, help='run folders, oldest first')
    parser.add_argument('--expected', type=Path, help='file with one Class#method per line')
    args = parser.parse_args()
    missing_folders = [str(p) for p in args.runs if not p.is_dir()]
    if missing_folders:
        parser.error('not a folder: ' + ', '.join(missing_folders))
    latest, history = reconcile(args.runs)
    counts = {name: sum(e['status'] == name for e in latest.values())
              for name in ('passed', 'failed', 'error', 'skipped')}
    missing = []
    if args.expected:
        wanted = {line.strip() for line in args.expected.read_text().splitlines() if line.strip()}
        missing = sorted(wanted - {test for _, test in latest})
    json.dump({'counts': counts, 'missing': missing, 'latest': list(latest.values()),
               'history': history}, sys.stdout, indent=2)
    print()
    ok = latest and not missing and counts['passed'] == len(latest)
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
