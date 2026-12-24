#!/usr/bin/env python3
"""Remove only the messages a live test created, and unpin only if the pin is one of them.

config.json holds botToken and chatId (mode 600, outside Git). owned.json is a list
of message IDs that the test recorded as it sent them.
"""
import json
import sys
from pathlib import Path

from telegram_preflight import call


def cleanup(token, chat_id, owned):
    failed = []

    def attempt(label, method, **values):
        try:
            call(token, method, chat_id=chat_id, **values)
        except RuntimeError as error:
            failed.append(f'{label}: {error}')

    try:
        pin = call(token, 'getChat', chat_id=chat_id).get('pinned_message', {}).get('message_id')
    except RuntimeError as error:
        pin, failed = None, [f'read pin: {error}']
    if pin in owned:
        attempt('unpin', 'unpinChatMessage', message_id=pin)  # never unpinAllChatMessages
    for message in owned:  # one failure must not stop the others
        attempt('delete', 'deleteMessage', message_id=message)
    return failed


def main():
    if len(sys.argv) != 3:
        print('usage: telegram_cleanup.py config.json owned.json', file=sys.stderr)
        return 2
    config = json.loads(Path(sys.argv[1]).read_text())
    owned = json.loads(Path(sys.argv[2]).read_text())
    if not isinstance(owned, list) or not all(type(n) is int and n > 0 for n in owned):
        print('Invalid ownership record; review by hand', file=sys.stderr)
        return 1
    failed = cleanup(config['botToken'], config['chatId'], owned)
    print(f'{len(owned)} owned messages processed; {len(failed)} failed steps')
    for line in failed:
        print(line, file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
