#!/usr/bin/env python3
"""Run selected instrumentation methods without touching anything you did not install.

Use separate verification application IDs. The run stops if either package is
already on the device, and uninstalls only what it installed. Writes per-method
logs, results.json and a JUnit file.

  run_instrumented.py --serial X --package com.example.verify \\
      --apk app.apk --apk app-androidTest.apk --method com.example.LoginTest#opens --out runs/1
"""
import argparse
import json
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from adb import Device


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--serial', required=True)
    parser.add_argument('--package', required=True)
    parser.add_argument('--test-package', help='default: <package>.test')
    parser.add_argument('--runner', default='androidx.test.runner.AndroidJUnitRunner')
    parser.add_argument('--apk', type=Path, action='append', required=True, help='app first, then test APK')
    parser.add_argument('--method', action='append', required=True, help='full.ClassName#method')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if len(args.apk) != 2:
        parser.error('give the app APK and the test APK')
    packages = [args.package, args.test_package or args.package + '.test']
    device = Device(args.serial)
    for package in packages:
        if device.installed(package):
            raise SystemExit(f'{package} already installed; existing data left untouched')
    args.out.mkdir(parents=True, exist_ok=False)
    owned, results, cleanup = [], [], []
    try:
        for apk, package in zip(args.apk, packages):
            device('install', '-t', str(apk), timeout=180)
            owned.append(package)
        for method in args.method:
            start = time.monotonic()
            log_path = args.out / (method.replace('#', '-') + '.log')
            with log_path.open('w') as log:
                code = subprocess.run(
                    device.command('shell', 'am', 'instrument', '-w', '-r', '-e', 'class', method,
                                   f'{packages[1]}/{args.runner}'),
                    stdout=log, stderr=subprocess.STDOUT, timeout=1800).returncode
            output = log_path.read_text(errors='replace')
            # am instrument can exit 0 when tests fail, so read the report text.
            passed = code == 0 and 'OK (1 test)' in output and 'FAILURES!!!' not in output
            results.append({'method': method, 'passed': passed, 'seconds': time.monotonic() - start})
            print(f"{'PASS' if passed else 'FAIL'} {method}", flush=True)
    finally:
        for package in reversed(owned):
            try:
                device('uninstall', package, check=False, timeout=120)
                cleanup.append({'package': package, 'absent': not device.installed(package)})
            except (OSError, subprocess.SubprocessError):
                cleanup.append({'package': package, 'absent': False})
        (args.out / 'results.json').write_text(json.dumps(
            {'selected': args.method, 'results': results, 'cleanup': cleanup}, indent=2) + '\n')
        suite = ET.Element('testsuite', name='instrumented', tests=str(len(results)),
                           failures=str(sum(not r['passed'] for r in results)))
        for result in results:
            name, _, method = result['method'].partition('#')
            case = ET.SubElement(suite, 'testcase', classname=name, name=method, time=str(result['seconds']))
            if not result['passed']:
                ET.SubElement(case, 'failure', message='see the per-method log')
        ET.ElementTree(suite).write(args.out / 'TEST-instrumented.xml', encoding='utf-8', xml_declaration=True)
    ok = (len(results) == len(args.method) and all(r['passed'] for r in results)
          and all(c['absent'] for c in cleanup))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
