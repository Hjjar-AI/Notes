"""Shared adb helper: find the existing SDK and always name the device."""
import os
import shutil
import subprocess
from pathlib import Path


def find_adb():
    """ANDROID_HOME or ANDROID_SDK_ROOT first, then PATH. Downloads nothing."""
    for name in ('ANDROID_HOME', 'ANDROID_SDK_ROOT'):
        candidate = Path(os.environ.get(name, '')) / 'platform-tools' / 'adb'
        if os.environ.get(name) and candidate.is_file():
            return str(candidate)
    found = shutil.which('adb')
    if not found:
        raise SystemExit('adb not found; set ANDROID_HOME')
    return found


class Device:
    def __init__(self, serial):
        self.serial, self.path = serial, find_adb()

    def command(self, *args):
        return [self.path, '-s', self.serial, *args]

    def __call__(self, *args, check=True, binary=False, timeout=60, input=None):
        return subprocess.run(self.command(*args), capture_output=True, text=not binary,
                              check=check, timeout=timeout, input=input)

    def installed(self, package):
        return 'package:' in self('shell', 'pm', 'path', package, check=False).stdout
