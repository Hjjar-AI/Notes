#!/usr/bin/env python3
"""Create and verify a zip of new or changed files.

Usage: python3 package.py BASE_DIR NEW_DIR OUTPUT_ZIP

Only regular files are considered, and symlinks are skipped. The output zip
must not already exist and should be outside both input folders. No files are
deleted or modified in either input folder.
"""

import argparse
import pathlib
import sys
import zipfile


def files(root):
    root = pathlib.Path(root)
    if not root.is_dir():
        raise ValueError("not a folder: {}".format(root))
    result = {}
    for path in root.rglob("*"):
        if path.is_symlink() or not path.is_file():
            continue
        result[path.relative_to(root).as_posix()] = path
    return result


def inside(path, root):
    path = pathlib.Path(path)
    root = pathlib.Path(root)
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_dir", help="untouched baseline folder")
    parser.add_argument("new_dir", help="edited folder")
    parser.add_argument("output_zip", help="new zip path; an existing path is refused")
    args = parser.parse_args(argv)

    try:
        base = files(args.base_dir)
        new = files(args.new_dir)
    except ValueError as error:
        parser.error(str(error))

    output = pathlib.Path(args.output_zip)
    if output.exists() or output.is_symlink():
        parser.error("output zip already exists: {}".format(output))
    if inside(output, args.base_dir) or inside(output, args.new_dir):
        parser.error("output zip must be outside both input folders")

    changed = sorted(
        name for name, path in new.items()
        if name not in base or base[name].read_bytes() != path.read_bytes()
    )
    baseline_only = sorted(set(base) - set(new))

    try:
        with zipfile.ZipFile(str(output), "w", zipfile.ZIP_DEFLATED) as archive:
            for name in changed:
                archive.write(str(new[name]), name)
        with zipfile.ZipFile(str(output), "r") as archive:
            if archive.testzip() is not None:
                raise ValueError("archive integrity check failed")
            if set(archive.namelist()) != set(changed):
                raise ValueError("archive file list does not match the change set")
            for name in changed:
                if archive.read(name) != new[name].read_bytes():
                    raise ValueError("archive content mismatch: {}".format(name))
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        try:
            output.unlink()
        except OSError:
            pass
        parser.error(str(error))

    for name in changed:
        print(("new     " if name not in base else "changed ") + name)
    for name in baseline_only:
        print("only in base (review; not packaged) " + name)
    print("{} files -> {} (verified)".format(len(changed), output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
