#!/usr/bin/env python3
"""Kill the app at named checkpoints, then verify recovery in fresh processes.

Your instrumentation test must implement this contract:
  -e phase prepare    create the fixture
  -e phase interrupt  -e checkpoint NAME: run the operation; at NAME write the
                      process PID to files/checkpoint.pid, then block
  -e phase verify     assert the data is wholly old or wholly new, and usable
  -e phase cleanup    remove the fixture
Use a verification build with its own application ID and no live network or credentials.

  process_death.py --serial X --package com.example.verify \\
      --test com.example.RestoreDeathTest#phase --checkpoint before_commit --checkpoint after_commit
"""
import argparse
import subprocess
import time

from adb import Device

MARKER = 'files/checkpoint.pid'


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--serial', required=True)
    parser.add_argument('--package', required=True)
    parser.add_argument('--test', required=True)
    parser.add_argument('--runner', default='androidx.test.runner.AndroidJUnitRunner')
    parser.add_argument('--checkpoint', action='append', required=True)
    args = parser.parse_args()
    if not all(c.replace('_', '').isalnum() for c in args.checkpoint):
        parser.error('checkpoint names: letters, digits, underscore')
    device = Device(args.serial)
    if not device.installed(args.package):
        raise SystemExit('Install the verification app and test APK first')

    def instrument(phase, checkpoint):
        return device.command('shell', 'am', 'instrument', '-w', '-r', '-e', 'class', args.test,
                              '-e', 'phase', phase, '-e', 'checkpoint', checkpoint,
                              f'{args.package}.test/{args.runner}')

    def run(phase, checkpoint):
        result = subprocess.run(instrument(phase, checkpoint), capture_output=True, text=True, timeout=600)
        if 'OK (1 test)' not in result.stdout or 'FAILURES!!!' in result.stdout:
            raise RuntimeError(phase + ' failed')

    def interrupt(checkpoint):
        device('shell', 'run-as', args.package, 'rm', '-f', MARKER)
        process = subprocess.Popen(instrument('interrupt', checkpoint),
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for _ in range(120):
                pid = device('shell', 'run-as', args.package, 'cat', MARKER, check=False).stdout.strip()
                if pid.isdecimal():
                    break
                if process.poll() is not None:
                    raise RuntimeError('test ended before reaching the checkpoint')
                time.sleep(.5)
            else:
                raise RuntimeError('checkpoint not reached')
            # Confirm the PID is ours before killing it.
            name = device('shell', 'run-as', args.package, 'cat', f'/proc/{pid}/cmdline').stdout.split('\0')[0]
            if name != args.package:
                raise RuntimeError('PID does not belong to the verification package')
            device('shell', 'run-as', args.package, 'kill', '-9', pid)
            process.wait(timeout=60)
        finally:
            if process.poll() is None:
                process.kill()

    failures = 0
    for checkpoint in args.checkpoint:
        try:
            run('prepare', checkpoint)
            interrupt(checkpoint)
            # Twice: recovery itself must leave a state that survives another cold start.
            for _ in range(2):
                device('shell', 'am', 'force-stop', args.package)
                run('verify', checkpoint)
            print('PASS', checkpoint)
        except (RuntimeError, subprocess.SubprocessError) as error:
            failures += 1
            print('FAIL', checkpoint, error)
        finally:
            try:
                run('cleanup', checkpoint)
            except (RuntimeError, subprocess.SubprocessError):
                failures += 1
                print('FAIL', checkpoint, 'cleanup')
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main())
