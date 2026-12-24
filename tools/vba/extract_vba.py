#!/usr/bin/env python3
"""Extract VBA from an Office file without running it (needs: pip install oletools).

Writes each module, a combined Markdown review and a manifest into a new folder.
Common credential literals are redacted unless --raw is given.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

MAX_INPUT_BYTES = 256 * 1024 * 1024


def digest(data):
    return hashlib.sha256(data).hexdigest()


def redact(source):
    source = re.sub(r'\b\d{6,}:[A-Za-z0-9_-]{20,}\b', '[REDACTED_TOKEN]', source)
    return re.sub(
        r'(?i)(\b(?:password|passphrase|bot_?token|token|chat_?id|group_?id|api_?key)\b\s*(?::=|=)\s*)'
        r'("(?:""|[^"])*"|[-+]?\d+)',
        lambda m: m[1] + '"[REDACTED]"', source)


def read_modules(path):
    from oletools.olevba import VBA_Parser
    parser = VBA_Parser(str(path))
    try:
        if not parser.detect_vba_macros():
            raise ValueError('No VBA modules found')
        return [(str(name), str(stream), source)
                for _, stream, name, source in parser.extract_macros() if source]
    finally:
        parser.close()


def safe_name(name, index):
    extension = Path(name).suffix.lower()
    if extension not in {'.bas', '.cls', '.frm', '.vba'}:
        extension = '.bas'
    stem = name[:-len(extension)] if name.lower().endswith(extension) else name
    stem = re.sub(r'[^\w.-]', '_', stem).strip('. _')[:80] or 'module'
    return f'{index:03d}_{stem}{extension}'


def extract(path, output, raw):
    path = path.resolve(strict=True)
    if not path.is_file() or path.stat().st_size > MAX_INPUT_BYTES:
        raise ValueError('Input is not a file or is too large')
    if output.exists():
        raise ValueError('Output already exists; choose a new folder')
    modules = read_modules(path)  # decode everything before creating output
    if not modules:
        raise ValueError('No VBA modules found')
    output.mkdir(mode=0o700, parents=True)

    def save(name, text):
        target = output / name
        target.write_text(text, encoding='utf-8')
        target.chmod(0o600)
        return target

    entries, combined = [], ['# Extracted VBA\n\nNo macros were executed.\n']
    for index, (name, stream, source) in enumerate(modules, 1):
        text = source if raw else redact(source)
        filename = safe_name(name, index)
        target = save(filename, text)
        entries.append({'file': filename, 'module': name, 'stream': stream,
                        'source_sha256': digest(source.encode('utf-8')),
                        'saved_sha256': digest(target.read_bytes())})
        fence = '`' * (max([2] + [len(x) for x in re.findall(r'`+', text)]) + 1)
        combined.append(f'\n## {filename}\n\n{fence}vb\n{text}\n{fence}\n')
    manifest = {'input': path.name, 'input_sha256': digest(path.read_bytes()),
                'redacted': not raw, 'modules': entries,
                'limits': 'Source only; form binary resources are not reconstructed.'}
    save('manifest.json', json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    save('combined.md', ''.join(combined))
    return len(entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('input', type=Path)
    parser.add_argument('--out', required=True, type=Path, help='new output folder')
    parser.add_argument('--raw', action='store_true', help='keep secrets; keep the output private')
    args = parser.parse_args()
    try:
        count = extract(args.input, args.out, args.raw)
    except Exception as error:
        # Library messages can contain source snippets or embedded credentials.
        print(f'Extraction failed ({type(error).__name__}). Check the file, oletools and the output path.',
              file=sys.stderr)
        return 1
    print(f'Extracted {count} modules.')
    print('UNREDACTED: keep private.' if args.raw else 'Common secrets redacted; review before sharing.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
