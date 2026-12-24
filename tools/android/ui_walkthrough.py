#!/usr/bin/env python3
"""Scripted screenshots of your own app on a phone, restoring the settings it changed.

It refuses to tap or capture unless your package holds window focus.
steps.json is a list such as:
  [{"wait": "Home"}, {"tap": "Settings"}, {"shot": "settings"}, {"key": 4},
   {"setting": ["font_scale", "2.0"]}, {"text": "abc"}, {"swipe": "up"}]

  ui_walkthrough.py --serial X --activity com.example/.MainActivity steps.json --out runs/ui
"""
import argparse
import json
import re
import shlex
import struct
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

from adb import Device


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('steps', type=Path)
    parser.add_argument('--serial', required=True)
    parser.add_argument('--activity', required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    package = args.activity.split('/')[0]
    device = Device(args.serial)
    steps = json.loads(args.steps.read_text())
    args.out.mkdir(parents=True, exist_ok=False)
    remote = f'/data/local/tmp/walk-{uuid.uuid4().hex}.xml'
    saved, record = {}, {'captures': [], 'completed': False}

    def require_focus():
        window = device('shell', 'dumpsys', 'window').stdout
        if not any(package in line for line in window.splitlines() if 'mCurrentFocus=' in line):
            raise RuntimeError('Another window has focus; not interacting with it')

    def tree():
        require_focus()
        device('shell', 'uiautomator', 'dump', remote)
        return ET.fromstring(device('shell', 'cat', remote).stdout)

    def find(label):
        clean = lambda text: re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]', '', text)  # RTL marks
        for _ in range(8):
            for node in tree().iter('node'):
                if label in (clean(node.get('text', '')), clean(node.get('content-desc', ''))):
                    return node
            time.sleep(.5)
        raise RuntimeError('Not visible: ' + label)

    try:
        device('shell', 'am', 'start', '-W', '-n', args.activity)
        for step in steps:
            (kind, value), = step.items()
            if kind == 'wait':
                find(value)
            elif kind == 'tap':
                left, top, right, bottom = map(int, re.findall(r'\d+', find(value).get('bounds')))
                require_focus()
                device('shell', 'input', 'tap', str((left + right) // 2), str((top + bottom) // 2))
            elif kind == 'key':
                require_focus()
                device('shell', 'input', 'keyevent', str(int(value)))
            elif kind == 'text':
                require_focus()
                device('shell', 'input', 'text', shlex.quote(value.replace(' ', '%s')))
            elif kind == 'swipe':
                require_focus()
                w, h = map(int, re.findall(r'(\d+)x(\d+)', device('shell', 'wm', 'size').stdout)[-1])
                start, end = (.75, .35) if value == 'up' else (.35, .75)
                device('shell', 'input', 'swipe', str(w // 2), str(int(h * start)),
                       str(w // 2), str(int(h * end)), '350')
            elif kind == 'setting':
                name, new = value
                if not re.fullmatch(r'[a-z_]+', name) or not re.fullmatch(r'[\w.]+', new):
                    raise RuntimeError('Unexpected setting')
                saved.setdefault(name, device('shell', 'settings', 'get', 'system', name).stdout.strip())
                device('shell', 'settings', 'put', 'system', name, new)
            elif kind == 'shot':
                if not re.fullmatch(r'[\w-]+', value):
                    raise RuntimeError('Unsafe capture name')
                (args.out / f'{value}.xml').write_bytes(ET.tostring(tree(), encoding='utf-8'))
                png = device('exec-out', 'screencap', '-p', binary=True).stdout
                if not png.startswith(b'\x89PNG'):
                    raise RuntimeError('Invalid screenshot')
                (args.out / f'{value}.png').write_bytes(png)
                width, height = struct.unpack('>II', png[16:24])
                record['captures'].append({'name': value, 'width': width, 'height': height})
            else:
                raise RuntimeError('Unknown step: ' + kind)
            time.sleep(.5)
        record['completed'] = True
    finally:
        for name, old in saved.items():
            verb = ('delete', 'system', name) if old == 'null' else ('put', 'system', name, old)
            device('shell', 'settings', *verb, check=False)
        record['settingsRestored'] = all(
            device('shell', 'settings', 'get', 'system', n, check=False).stdout.strip() == v
            for n, v in saved.items())
        device('shell', 'rm', '-f', remote, check=False)
        (args.out / 'record.json').write_text(json.dumps(record, indent=2) + '\n')


if __name__ == '__main__':
    main()
