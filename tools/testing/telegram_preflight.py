#!/usr/bin/env python3
"""Read-only check of a dedicated Telegram test bot and group before live tests.

The JSON config holds botToken and chatId. Keep it out of Git with mode 600.
Sends nothing and changes nothing; prints no token, IDs or names.
"""
import json
import os
import stat
import sys
import urllib.parse
import urllib.request


def call(token, method, **values):
    request = urllib.request.Request(f'https://api.telegram.org/bot{token}/{method}',
                                     data=urllib.parse.urlencode(values).encode())
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = json.load(response)
    except Exception as error:
        # The exception text or URL could expose the token.
        raise RuntimeError(f'{method} failed ({type(error).__name__})') from None
    if not payload.get('ok'):
        raise RuntimeError(f"{method} rejected ({payload.get('error_code')})")
    return payload['result']


def inspect(token, chat_id):
    me = call(token, 'getMe')
    chat = call(token, 'getChat', chat_id=chat_id)
    member = call(token, 'getChatMember', chat_id=chat_id, user_id=me['id'])
    hook = call(token, 'getWebhookInfo')
    return {
        'isBot': me.get('is_bot') is True,
        'isGroup': chat.get('type') in ('group', 'supergroup'),
        'isPrivate': not chat.get('username'),
        'isAdministrator': member.get('status') == 'administrator',
        'canPin': bool(member.get('can_pin_messages')),
        'hasNoPin': not chat.get('pinned_message'),
        'hasNoWebhook': not hook.get('url'),
    }


def main():
    if len(sys.argv) != 2:
        print('usage: telegram_preflight.py CONFIG.json', file=sys.stderr)
        return 2
    try:
        if os.name == 'posix' and stat.S_IMODE(os.stat(sys.argv[1]).st_mode) & 0o077:
            raise RuntimeError('config must not be readable by others (chmod 600)')
        with open(sys.argv[1], encoding='utf-8') as stream:
            config = json.load(stream)
        result = inspect(config['botToken'], config['chatId'])
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return 1
    except Exception as error:
        print(f'preflight failed ({type(error).__name__})', file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0 if all(result.values()) else 1


if __name__ == '__main__':
    raise SystemExit(main())
