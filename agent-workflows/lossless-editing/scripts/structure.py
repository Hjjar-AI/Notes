#!/usr/bin/env python3
"""Check relative Markdown links, anchors, and required headings.

Usage: python3 structure.py ROOT [--require HEADINGS.txt] [--skip README.md]

The check is read-only. Required headings are read one per line exactly as
they should appear. README.md is skipped for required headings by default;
pass additional --skip options to skip more files.
"""

import argparse
import pathlib
import re
import sys
import unicodedata
from urllib.parse import unquote


def slug(heading):
    heading = unicodedata.normalize("NFC", heading.strip().lower())
    heading = "".join(
        char for char in heading
        if char in " -_" or unicodedata.category(char)[0] in "LMN"
    )
    return heading.replace(" ", "-")


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"~~~.*?~~~", "", text, flags=re.S)
    return text


def anchors(text):
    seen, result = {}, set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", strip_code(text), re.M):
        base = slug(heading)
        number = seen.get(base, 0)
        seen[base] = number + 1
        result.add(base if number == 0 else "{}-{}".format(base, number))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="folder containing Markdown files")
    parser.add_argument("--require", help="file containing required heading lines")
    parser.add_argument("--skip", action="append", default=["README.md"],
                        help="file name to skip for required headings; repeatable")
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root)
    if not root.is_dir():
        parser.error("not a folder: {}".format(root))
    files = sorted(path for path in root.rglob("*.md") if not path.is_symlink())
    if not files:
        parser.error("no markdown files found")

    needed = []
    if args.require:
        try:
            needed = [line.strip() for line in pathlib.Path(args.require).read_text(
                encoding="utf-8"
            ).splitlines() if line.strip()]
        except OSError as error:
            parser.error(str(error))

    bad = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        display = path.relative_to(root).as_posix()
        for target in re.findall(r"\[[^\]]*\]\(<?([^)>]+?)>?\)", strip_code(text)):
            if re.match(r"[a-z]+:", target):
                continue
            link_path, _, fragment = unquote(target).partition("#")
            destination = path.parent / link_path if link_path else path
            if not destination.exists():
                print("broken link   {}: {}".format(display, target))
                bad += 1
            elif fragment and destination.suffix == ".md":
                try:
                    destination_anchors = anchors(destination.read_text(encoding="utf-8"))
                except OSError as error:
                    print("unreadable    {}: {} ({})".format(display, target, error))
                    bad += 1
                    continue
                if slug(fragment) not in destination_anchors:
                    print("broken anchor {}: {}".format(display, target))
                    bad += 1
        if needed and path.name not in args.skip:
            lines = {line.strip() for line in text.splitlines()}
            for heading in needed:
                if heading not in lines:
                    print("missing       {}: {}".format(display, heading))
                    bad += 1
    print("{} files checked, {} problems".format(len(files), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
