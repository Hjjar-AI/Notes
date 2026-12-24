#!/usr/bin/env python3
"""Check public test vectors for a PBKDF2 + AES-256-GCM file format.

A second implementation, independent of the application, catches format drift and
proves tampering is rejected. Needs the `cryptography` package. Use public test
passwords only.

vectors.json:
  {"iterations": 200000, "domains": ["myfile:v1", "mybackup:v1"],
   "vectors": [{"domain": "myfile:v1", "publicTestPassword": "...", "keyHex": "...",
                "plaintextUtf8": "...",
                "envelope": {"salt": "b64", "nonce": "b64", "ct": "b64", "tag": "b64"}}]}

The additional authenticated data is domain + salt + nonce. Omit salt for raw keys.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def check(condition, message):
    # Not `assert`: assertions vanish under python -O.
    if not condition:
        raise SystemExit(message)


def main(path):
    spec = json.loads(Path(path).read_text(encoding='utf-8'))
    check(spec['vectors'], 'No vectors')
    accepted = rejected = 0
    for vector in spec['vectors']:
        field = lambda name: base64.b64decode(vector['envelope'].get(name, ''), validate=True)
        salt, nonce, sealed = field('salt'), field('nonce'), field('ct') + field('tag')
        key = bytes.fromhex(vector['keyHex'])
        if salt:
            derived = hashlib.pbkdf2_hmac('sha256', vector['publicTestPassword'].encode(), salt,
                                          spec['iterations'], 32)
            check(derived == key, 'Key derivation mismatch')
        aad = vector['domain'].encode() + salt + nonce
        plain = vector['plaintextUtf8'].encode()
        check(AESGCM(key).encrypt(nonce, plain, aad) == sealed, 'Encryption mismatch')
        check(AESGCM(key).decrypt(nonce, sealed, aad) == plain, 'Decryption mismatch')
        accepted += 1
        flip = lambda data, i: data[:i] + bytes([data[i] ^ 1]) + data[i + 1:]
        bad = [(key, flip(sealed, 0), aad), (key, flip(sealed, len(sealed) - 1), aad),
               (flip(key, 0), sealed, aad), (key, sealed, b'')]
        bad += [(key, sealed, d.encode() + salt + nonce) for d in spec['domains'] if d != vector['domain']]
        for bad_key, bad_sealed, bad_aad in bad:
            try:
                AESGCM(bad_key).decrypt(nonce, bad_sealed, bad_aad)
            except InvalidTag:
                rejected += 1
            else:
                raise SystemExit('Tampered input was accepted')
    print(f'{accepted} vectors round-tripped; {rejected} tampered inputs rejected.')


if __name__ == '__main__':
    check(len(sys.argv) == 2, 'usage: verify_aead_vectors.py vectors.json')
    main(sys.argv[1])
