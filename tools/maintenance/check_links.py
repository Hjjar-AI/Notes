#!/usr/bin/env python3
"""Check local Markdown links and heading anchors in a guide library.

Usage:
    python3 check_links.py [--root DIR] [--exclude PATH ...] [--whitespace]

Checks every inline link, reference-style link and <a id> anchor in *.md files
under ROOT. External links (http, https, mailto, computer:) are ignored.
Exit status is 1 when any problem is found, so the script can run in CI.

Anchors follow GitHub's rules: headings are lowercased, punctuation is
removed, spaces become hyphens, and repeated headings get -1, -2 suffixes.
Links inside fenced code blocks and inline code are not checked.
"""
import argparse
import os
import re
import sys
import unicodedata
from urllib.parse import unquote

FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+)(.+?)\1")
INLINE_LINK = re.compile(r"(?<!\!)\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*(<[^>]*>|[^)\s]*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
IMAGE_LINK = re.compile(r"\!\[(?:[^\[\]]*)\]\(\s*(<[^>]*>|[^)\s]*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
REF_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:(?!:)\s*(<[^>]*>|\S+)")
REF_USE = re.compile(r"\[(?:[^\[\]]+)\]\[([^\]]*)\]")
HTML_ANCHOR = re.compile(r"""<a\s+[^>]*?(?:id|name)\s*=\s*["']([^"']+)["']""", re.I)
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
EXTERNAL = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:)", re.I)


def slugify(text):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)   # links keep their text
    text = re.sub(r"<[^>]+>", "", text)                      # html tags
    text = text.replace("`", "").replace("*", "")
    text = unicodedata.normalize("NFKC", text).strip().lower()
    out = []
    for ch in text:
        if ch.isalnum() or ch in "_-":
            out.append(ch)
        elif ch.isspace():
            out.append("-")
        elif unicodedata.category(ch).startswith("M"):       # combining marks (Arabic diacritics)
            out.append(ch)
    return "".join(out)


def strip_inline_code(line):
    return INLINE_CODE.sub(lambda m: " " * len(m.group(0)), line)


def parse(path):
    """Return (anchors, links, whitespace_problems) for one Markdown file."""
    anchors, links, ws = set(), [], []
    seen = {}
    refs = {}
    in_fence, fence_char, fence_len = False, "", 0
    with open(path, encoding="utf-8", errors="replace", newline="") as fh:
        raw = fh.read()
    if raw and not raw.endswith("\n"):
        ws.append((raw.count("\n") + 1, "no newline at end of file"))
    lines = raw.split("\n")
    # front matter
    start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start = i + 1
                break
    for n, line in enumerate(lines[start:], start + 1):
        line = line.rstrip("\r")
        m = FENCE.match(line)
        if m:
            marker = m.group(1)
            if not in_fence:
                in_fence, fence_char, fence_len = True, marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and line.strip().strip(fence_char) == "":
                in_fence = False
            continue
        if in_fence:
            continue
        if line != line.rstrip() and not line.endswith("  "):
            ws.append((n, "trailing whitespace"))
        if "\t" in line:
            ws.append((n, "tab character"))
        h = HEADING.match(line)
        if h:
            slug = slugify(h.group(2))
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            anchors.add(slug if count == 0 else f"{slug}-{count}")
        for a in HTML_ANCHOR.findall(line):
            anchors.add(a)
        clean = strip_inline_code(line)
        d = REF_DEF.match(clean)
        if d:
            refs[d.group(1).lower()] = (n, d.group(2))
            links.append((n, d.group(2)))
            continue
        for rx in (INLINE_LINK, IMAGE_LINK):
            for m in rx.finditer(clean):
                links.append((n, m.group(1)))
        for m in REF_USE.finditer(clean):
            key = (m.group(1) or "").lower()
            links.append((n, ("ref:" + key) if key else None))
    resolved = []
    for n, target in links:
        if target is None:
            continue
        if target.startswith("ref:"):
            key = target[4:]
            if key and key not in refs:
                resolved.append((n, target, "undefined reference"))
            continue
        resolved.append((n, target, None))
    return anchors, resolved, ws


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="library root (default: current directory)")
    ap.add_argument("--exclude", action="append", default=[], help="path prefix relative to root to skip (repeatable)")
    ap.add_argument("--whitespace", action="store_true", help="also report trailing whitespace, tabs and missing final newline")
    ap.add_argument("--quiet", action="store_true", help="print problems only")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    excludes = [os.path.normpath(e) for e in args.exclude]

    def excluded(rel):
        rel = os.path.normpath(rel)
        return any(rel == e or rel.startswith(e + os.sep) for e in excludes)

    md_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        dirnames[:] = sorted(d for d in dirnames if not d.startswith(".git") and not excluded(os.path.join(rel_dir, d)))
        for f in sorted(filenames):
            if f.lower().endswith(".md"):
                md_files.append(os.path.join(dirpath, f))

    cache = {}
    problems = 0
    links_checked = 0

    def info(p):
        if p not in cache:
            cache[p] = parse(p)
        return cache[p]

    for path in md_files:
        rel = os.path.relpath(path, root)
        anchors, links, ws = info(path)
        base = os.path.dirname(path)
        for n, target, err in links:
            if err:
                print(f"{rel}:{n}: {err}: {target}")
                problems += 1
                continue
            t = target.strip()
            if t.startswith("<") and t.endswith(">"):
                t = t[1:-1]
            if not t or EXTERNAL.match(t):
                continue
            links_checked += 1
            file_part, _, frag = t.partition("#")
            file_part = unquote(file_part.split("?")[0])
            frag = unquote(frag)
            if file_part.startswith("/"):
                print(f"{rel}:{n}: absolute path link (not portable): {t}")
                problems += 1
                continue
            dest = os.path.normpath(os.path.join(base, file_part)) if file_part else path
            if file_part and not os.path.exists(dest):
                print(f"{rel}:{n}: missing target: {t}")
                problems += 1
                continue
            if frag and (not file_part or dest.lower().endswith(".md")):
                if os.path.isdir(dest):
                    continue
                a = info(dest)[0] if dest != path else anchors
                if frag.lower() not in {x.lower() for x in a}:
                    print(f"{rel}:{n}: missing anchor #{frag} in {os.path.relpath(dest, root)}")
                    problems += 1
        if args.whitespace:
            for n, msg in ws:
                print(f"{rel}:{n}: {msg}")
                problems += 1

    if not args.quiet:
        print(f"Checked {len(md_files)} Markdown files and {links_checked} local links; {problems} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
