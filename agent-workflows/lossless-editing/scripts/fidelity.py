#!/usr/bin/env python3
"""Report text and facts present in ORIGINAL_DIR but not in NEW_DIR.

Usage: python3 fidelity.py ORIGINAL_DIR NEW_DIR

The comparison covers Markdown, plain text, reStructuredText, TeX, HTML, and
Org files. It is read-only and skips symbolic links. A nonzero exit status
means that at least one line or fact needs review; it is not a verdict about
whether a rewrite was intentional.
"""

import argparse
import pathlib
import re
import sys
import unicodedata
from collections import Counter

EXT = {".md", ".txt", ".rst", ".tex", ".html", ".org"}
FACTS = {
    "url": r"https?://[^\s)\]>\"»]+",
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "quote": r"«([^»\n]{2,})»|“([^”\n]{2,})”|\"([^\"\n]{2,})\"",
    "number": r"\d+(?:[.,]\d+)*",
}


def read(root):
    root = pathlib.Path(root)
    if not root.is_dir():
        raise ValueError("not a folder: {}".format(root))
    out = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in EXT:
            continue
        out[str(path.relative_to(root))] = unicodedata.normalize(
            "NFC", path.read_text(encoding="utf-8", errors="replace")
        )
    return out


def norm(line):
    line = re.sub(r"^\s*(#{1,6}|[-*+>]|\d+[.)])\s+", "", line)
    return " ".join(line.split())


def grams(text, n=4):
    words = re.findall(r"\w+", text.lower())
    if len(words) < n:
        return [tuple(words)] if words else []
    return [tuple(words[i:i + n]) for i in range(len(words) - n + 1)]


def facts(text):
    found = {}
    for kind, pattern in FACTS.items():
        values = []
        for match in re.finditer(pattern, text):
            value = next((group for group in match.groups() if group), match.group(0))
            values.append(value.rstrip(".,;:"))
        found[kind] = Counter(values)
    return found


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", help="untouched original folder")
    parser.add_argument("new", help="edited folder")
    args = parser.parse_args(argv)
    if pathlib.Path(args.original).resolve() == pathlib.Path(args.new).resolve():
        parser.error("original and new folders must be different")
    try:
        old, new = read(args.original), read(args.new)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if not old or not new:
        parser.error("no text files found in one of the folders")

    have = Counter(norm(line) for text in new.values() for line in text.splitlines())
    blob = " ".join(norm(line) for text in new.values() for line in text.splitlines())
    words = " ".join(re.findall(r"\w+", blob.lower()))
    newgrams = {gram for text in new.values() for gram in grams(text)}

    missing = []
    for name, text in old.items():
        for number, line in enumerate(text.splitlines(), 1):
            normalized = norm(line)
            if not re.search(r"\w", normalized):
                continue
            if have[normalized] > 0:
                have[normalized] -= 1
                continue
            line_grams = grams(normalized)
            if len(line_grams) == 1 and len(line_grams[0]) < 4:
                coverage = 1.0 if " {} ".format(" ".join(line_grams[0])) in " {} ".format(words) else 0.0
            else:
                coverage = sum(gram in newgrams for gram in line_grams) / len(line_grams)
            missing.append((coverage, name, number, normalized))

    print("files: {} original, {} new".format(len(old), len(new)))
    print("\n== original lines not found verbatim: {} (lowest coverage first)".format(len(missing)))
    for coverage, name, number, line in sorted(missing):
        print("{:5.0%}  {}:{}  {}".format(coverage, name, number, line[:160]))

    old_facts = facts("\n".join(old.values()))
    new_facts = facts("\n".join(new.values()))
    lost = 0
    for kind in FACTS:
        difference = old_facts[kind] - new_facts[kind]
        if difference:
            print("\n== fewer occurrences of {}:".format(kind))
            for value, count in difference.most_common():
                print("  -{}  {}  (left in new: {})".format(count, value, new_facts[kind][value]))
                lost += count
    if not missing and not lost:
        print("\nOK: every original line and fact is present.")
    return 1 if missing or lost else 0


if __name__ == "__main__":
    raise SystemExit(main())
