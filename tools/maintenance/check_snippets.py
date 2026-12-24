#!/usr/bin/env python3
"""Syntax-check fenced code blocks in Markdown guides.

Usage:
    python3 check_snippets.py [--root DIR] [--exclude PATH ...] [--lang LANG ...] [--list]

Checked languages (fence info string, case-insensitive):
    bash, sh, shell   -> `bash -n` (syntax only; nothing is executed)
    json              -> json.loads
    jsonc             -> comments and trailing commas removed, then json.loads
    yaml, yml         -> PyYAML safe_load_all (skipped with a note if PyYAML is absent)
    toml              -> tomllib
    python, py        -> ast.parse
    ini               -> configparser (strict=False)

Skip a block by putting  <!-- snippet-check: skip -->  on the line before its fence.
This is a syntax check only. It does not run the commands or prove the examples work.
Exit status is 1 when any block fails.
"""
import argparse
import ast
import configparser
import json
import os
import re
import subprocess
import sys

try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None
try:
    import yaml
except ImportError:
    yaml = None

FENCE_OPEN = re.compile(r"^(\s{0,3})(`{3,}|~{3,})\s*([A-Za-z0-9_+-]*)")
PLACEHOLDER = re.compile(r"<[A-Za-z][A-Za-z0-9 _.,/-]*>")
SKIP = re.compile(r"<!--\s*snippet-check:\s*skip\s*-->")
LANGS = {"bash": "bash", "sh": "bash", "shell": "bash", "json": "json", "jsonc": "jsonc",
         "yaml": "yaml", "yml": "yaml", "toml": "toml", "python": "python", "py": "python", "ini": "ini"}


def strip_jsonc(text):
    out, i, n = [], 0, len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1]); i += 1
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True; out.append(c)
        elif c == "/" and i + 1 < n and text[i + 1] == "/":
            while i < n and text[i] != "\n":
                i += 1
            continue
        elif c == "/" and i + 1 < n and text[i + 1] == "*":
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        else:
            out.append(c)
        i += 1
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def check(kind, code):
    """Return None when OK, a message when it fails, or 'SKIP: reason'."""
    if kind == "json":
        json.loads(code)
    elif kind == "jsonc":
        json.loads(strip_jsonc(code))
    elif kind == "yaml":
        if yaml is None:
            return "SKIP: PyYAML not installed"
        list(yaml.safe_load_all(code))
    elif kind == "toml":
        if tomllib is None:
            return "SKIP: tomllib needs Python 3.11+"
        tomllib.loads(code)
    elif kind == "python":
        ast.parse(code)
    elif kind == "ini":
        cp = configparser.ConfigParser(strict=False, interpolation=None)
        try:
            cp.read_string(code)
        except configparser.MissingSectionHeaderError:
            # A fragment without a [section] header is fine as a documentation snippet.
            configparser.ConfigParser(strict=False, interpolation=None).read_string("[snippet]\n" + code)
    elif kind == "bash":
        # <placeholder> text is documentation, not shell redirection.
        code = PLACEHOLDER.sub("PLACEHOLDER", code)
        r = subprocess.run(["bash", "-n"], input=code, capture_output=True, text=True, timeout=20)
        if r.returncode:
            return r.stderr.strip().splitlines()[0] if r.stderr.strip() else "bash -n failed"
    return None


def blocks(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().split("\n")
    i, prev_skip = 0, False
    while i < len(lines):
        m = FENCE_OPEN.match(lines[i])
        if m:
            marker, lang = m.group(2), m.group(3).lower()
            skip = prev_skip or (i > 0 and bool(SKIP.search(lines[i - 1])))
            start = i + 1
            j = start
            while j < len(lines):
                c = re.match(r"^\s{0,3}(" + re.escape(marker[0]) + r"{" + str(len(marker)) + r",})\s*$", lines[j])
                if c:
                    break
                j += 1
            indent = len(m.group(1))
            body = [re.sub(r"^ {1,%d}" % indent, "", ln) if indent else ln for ln in lines[start:j]]
            yield start + 0, lang, "\n".join(body), skip
            i = j + 1
            prev_skip = False
            continue
        prev_skip = bool(SKIP.search(lines[i]))
        i += 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--exclude", action="append", default=[], help="path prefix relative to root to skip")
    ap.add_argument("--lang", action="append", default=[], help="only check these languages")
    ap.add_argument("--list", action="store_true", help="list every checked block, not only failures")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    excludes = [os.path.normpath(e) for e in args.exclude]
    only = {LANGS.get(l.lower(), l.lower()) for l in args.lang}

    def excluded(rel):
        rel = os.path.normpath(rel)
        return any(rel == e or rel.startswith(e + os.sep) for e in excludes)

    counts, failed, skipped = {}, 0, {}
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        dirnames[:] = sorted(d for d in dirnames if not d.startswith(".git") and not excluded(os.path.join(rel_dir, d)))
        for f in sorted(filenames):
            if not f.lower().endswith(".md"):
                continue
            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, root)
            for line, lang, code, skip in blocks(path):
                kind = LANGS.get(lang)
                if not kind or (only and kind not in only) or skip:
                    continue
                try:
                    res = check(kind, code)
                except Exception as e:  # syntax errors from parsers
                    res = f"{type(e).__name__}: {str(e).splitlines()[0] if str(e) else ''}"
                if res and res.startswith("SKIP:"):
                    skipped[res] = skipped.get(res, 0) + 1
                    continue
                counts[kind] = counts.get(kind, 0) + 1
                if res:
                    failed += 1
                    print(f"{rel}:{line}: {kind} block failed: {res}")
                elif args.list:
                    print(f"{rel}:{line}: {kind} ok")
    total = sum(counts.values())
    summary = ", ".join(f"{v} {k}" for k, v in sorted(counts.items())) or "none"
    print(f"Checked {total} block(s) ({summary}); {failed} failed.")
    for k, v in skipped.items():
        print(f"Note: {v} block(s) not checked. {k[5:]}.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
