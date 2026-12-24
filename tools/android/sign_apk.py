#!/usr/bin/env python3
"""Sign an already-built APK and verify it before publishing it anywhere.

Secrets come from the environment only: SIGN_KEY_ALIAS, SIGN_STORE_PASSWORD,
SIGN_KEY_PASSWORD, and SIGN_KEYSTORE (path) or SIGN_KEYSTORE_BASE64 (not both).

  sign_apk.py app-release-unsigned.apk --build-tools $ANDROID_HOME/build-tools/36.0.0 \\
      --package com.example.app --cert-sha256 AB:CD:... --out release/v12
"""
import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(*command):
    # Signing tools can print private paths and aliases: capture, never forward.
    result = subprocess.run(list(map(str, command)), capture_output=True, text=True, timeout=180)
    if result.returncode:
        raise ValueError(f'{Path(command[0]).name} failed')
    return result.stdout


def sign(args):
    expected = args.cert_sha256.replace(':', '').lower()
    if not re.fullmatch(r'[0-9a-f]{64}', expected):
        raise ValueError('expected certificate must be a SHA-256 fingerprint')
    path, encoded = os.environ.get('SIGN_KEYSTORE'), os.environ.get('SIGN_KEYSTORE_BASE64')
    if bool(path) == bool(encoded):
        raise ValueError('set exactly one of SIGN_KEYSTORE, SIGN_KEYSTORE_BASE64')
    if args.out.exists():
        raise ValueError('output already exists; it is not overwritten')
    tools = args.build_tools
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary)
        if encoded:
            path = work / 'key.store'
            path.touch(mode=0o600)
            path.write_bytes(base64.b64decode(''.join(encoded.split()), validate=True))
        signed = work / args.apk.name.replace('-unsigned', '')
        run(tools / 'zipalign', '-c', '-P', '16', '4', args.apk)
        run(tools / 'apksigner', 'sign', '--ks', path, '--ks-key-alias', os.environ['SIGN_KEY_ALIAS'],
            '--ks-pass', 'env:SIGN_STORE_PASSWORD', '--key-pass', 'env:SIGN_KEY_PASSWORD',
            '--v4-signing-enabled', 'false', '--out', signed, args.apk)
        certificates = re.findall(r'certificate SHA-256 digest: ([0-9a-fA-F]+)',
                                  run(tools / 'apksigner', 'verify', '--print-certs', signed))
        if [c.lower() for c in certificates] != [expected]:
            raise ValueError('signer mismatch')
        badging = run(tools / 'aapt2', 'dump', 'badging', signed)
        if not badging.startswith(f"package: name='{args.package}' "):
            raise ValueError('package mismatch')
        if 'application-debuggable' in badging and not args.debug:
            raise ValueError('release APK is debuggable')
        # Publishable files appear only after every check has passed.
        args.out.mkdir(parents=True)
        shutil.copyfile(signed, args.out / signed.name)
        digest = hashlib.sha256((args.out / signed.name).read_bytes()).hexdigest()
        receipt = {'apk': signed.name, 'package': args.package, 'certificateSha256': expected,
                   'versionCode': re.search(r"versionCode='(\d+)'", badging).group(1),
                   'sourceCommit': os.environ.get('GITHUB_SHA', '')}
        (args.out / 'release-info.json').write_text(json.dumps(receipt, indent=2) + '\n')
        info = hashlib.sha256((args.out / 'release-info.json').read_bytes()).hexdigest()
        (args.out / 'SHA256SUMS.txt').write_text(f'{digest}  {signed.name}\n{info}  release-info.json\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('apk', type=Path)
    parser.add_argument('--build-tools', type=Path, required=True)
    parser.add_argument('--package', required=True)
    parser.add_argument('--cert-sha256', required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--debug', action='store_true', help='allow a debuggable APK (debug identity only)')
    args = parser.parse_args()
    try:
        sign(args)
    except (OSError, ValueError, KeyError, AttributeError, subprocess.SubprocessError) as error:
        reason = error if isinstance(error, ValueError) else type(error).__name__
        sys.exit(f'Signing failed: {reason}')
    print(f'Signed and verified: {args.out}')


if __name__ == '__main__':
    main()
