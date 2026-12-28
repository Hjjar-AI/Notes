#!/usr/bin/env python3
"""Preview or remove explicitly selected files and empty directories.

Usage:
    python3 prune_empty_dirs.py <root> [--remove-suffix .tmp] [--office-locks]
                                [--prune-empty] [--exclude-dir .git]
                                [--json] [--apply]

Defaults to preview mode. Nothing is deleted unless --apply is given.
Only files matching an explicitly named suffix (or Office lock files with
--office-locks) are considered, and directories are pruned only when they
are empty after those files are removed. Symlinks are never followed.
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import sys
from pathlib import Path


def candidates(root: Path, suffixes: set[str], office_locks: bool, excluded: set[str]) -> list[Path]:
    found: list[Path] = []
    for current, dirs, files in os.walk(root, topdown=True, followlinks=False):
        dirs[:] = [d for d in dirs if d not in excluded and not Path(current, d).is_symlink()]
        for name in files:
            path = Path(current, name)
            if path.is_symlink():
                continue
            if (office_locks and name.startswith("~$")) or path.suffix.lower() in suffixes:
                found.append(path)
    return found


def empty_dirs_after(root: Path, removed_files: set[Path], excluded: set[str]) -> list[Path]:
    planned: set[Path] = set()
    ordered: list[Path] = []
    for current, dirs, _ in os.walk(root, topdown=False, followlinks=False):
        dirs[:] = [d for d in dirs if d not in excluded and not Path(current, d).is_symlink()]
        path = Path(current)
        if path == root or path.name in excluded or path.is_symlink():
            continue
        try:
            remaining = False
            for entry in path.iterdir():
                if entry.is_symlink():
                    remaining = True
                    break
                if entry.is_file() and entry in removed_files:
                    continue
                if entry.is_dir() and entry in planned:
                    continue
                remaining = True
                break
            if not remaining:
                planned.add(path)
                ordered.append(path)
        except OSError:
            continue
    return ordered


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "examples:\n"
            "  python3 prune_empty_dirs.py ./work --remove-suffix .tmp --prune-empty\n"
            "  python3 prune_empty_dirs.py ./work --office-locks --prune-empty --apply\n"
            "  python3 prune_empty_dirs.py ./work --remove-suffix .tmp --json\n"
        ),
    )
    parser.add_argument("root", type=Path, help="workspace subtree to inspect")
    parser.add_argument("--remove-suffix", action="append", default=[], metavar=".tmp",
                        help="exact file suffix to include; repeat as needed")
    parser.add_argument("--office-locks", action="store_true", help="include files whose basename starts with ~$")
    parser.add_argument("--prune-empty", action="store_true", help="include directories empty after selected files are removed")
    parser.add_argument("--exclude-dir", action="append", default=[".git", ".venv"],
                        help="directory name to skip; repeat as needed")
    parser.add_argument("--json", action="store_true", help="print the preview or apply result as JSON instead of text")
    parser.add_argument("--apply", action="store_true", help="perform the previewed deletions")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.expanduser().resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    if root.parent == root:
        print("error: refusing to run on a filesystem root", file=sys.stderr)
        return 2
    if not args.remove_suffix and not args.office_locks and not args.prune_empty:
        print("error: nothing selected; pass --remove-suffix, --office-locks, or --prune-empty", file=sys.stderr)
        return 2
    suffixes = {s.lower() if s.startswith(".") else "." + s.lower() for s in args.remove_suffix}
    excluded = set(args.exclude_dir)
    files = candidates(root, suffixes, args.office_locks, excluded)
    dirs = empty_dirs_after(root, set(files), excluded) if args.prune_empty else []
    if args.json and not args.apply:
        payload = {
            "root": str(root),
            "files": [str(p.relative_to(root)) for p in files],
            "dirs": [str(p.relative_to(root)) for p in dirs],
            "file_count": len(files),
            "dir_count": len(dirs),
            "applied": False,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    elif not args.json:
        print(f"Root: {root}")
        print(f"Matching files: {len(files)}; directories empty after cleanup: {len(dirs)}")
        for path in files[:40]:
            print(f"FILE {path.relative_to(root)}")
        for path in dirs[:40]:
            print(f"DIR  {path.relative_to(root)}")
        if len(files) > 40 or len(dirs) > 40:
            print("Preview truncated; narrow the root for a full listing.")
    if not args.apply:
        if not args.json:
            print("Preview only. Add --apply to remove the selected files and prune empty directories.")
        return 0

    changed_modes: dict[Path, int] = {}

    def ensure_parent_writable(parent: Path) -> None:
        if parent not in changed_modes:
            mode = stat.S_IMODE(parent.stat().st_mode)
            if not mode & stat.S_IWUSR:
                changed_modes[parent] = mode
                os.chmod(parent, mode | stat.S_IWUSR)

    removed_files = 0
    removed_dirs = 0
    try:
        for path in files:
            try:
                path.unlink()
            except PermissionError:
                ensure_parent_writable(path.parent)
                path.unlink()
            removed_files += 1
        if args.prune_empty:
            for path in empty_dirs_after(root, set(), excluded):
                try:
                    path.rmdir()
                except PermissionError:
                    ensure_parent_writable(path.parent)
                    path.rmdir()
                removed_dirs += 1
    finally:
        for path, mode in changed_modes.items():
            if path.exists():
                os.chmod(path, mode)
    remaining_files = candidates(root, suffixes, args.office_locks, excluded)
    remaining_dirs = empty_dirs_after(root, set(), excluded) if args.prune_empty else []
    if args.json:
        payload = {
            "root": str(root),
            "files": [str(p.relative_to(root)) for p in files],
            "dirs": [str(p.relative_to(root)) for p in dirs],
            "file_count": len(files),
            "dir_count": len(dirs),
            "applied": True,
            "removed_files": removed_files,
            "removed_dirs": removed_dirs,
            "remaining_files": len(remaining_files),
            "remaining_dirs": len(remaining_dirs),
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(f"Removed {removed_files} files and {removed_dirs} empty directories.")
        print(f"Remaining matching files: {len(remaining_files)}; empty directories: {len(remaining_dirs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
