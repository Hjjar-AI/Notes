#!/usr/bin/env python3
"""Collect explicitly selected, committed UTF-8 files in a local review packet."""

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import subprocess

MAX_BYTES = 1024 * 1024
PRIVATE_DIRS = {".git", ".ssh", ".aws", ".gnupg", "keys", "local", "private", "secrets"}
KEY_SUFFIXES = {".jks", ".keystore", ".key", ".p8", ".p12", ".pem", ".pfx", ".srjoin"}


def git(repo, *args):
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1"}
    return subprocess.run(
        ["git", "-C", repo, "--literal-pathspecs", *args],
        capture_output=True,
        check=True,
        env=env,
    ).stdout


def selected_path(value):
    path = PurePosixPath(value)
    parts = [part.casefold() for part in path.parts]
    if not parts or path.is_absolute() or ".." in parts or "\\" in value or ":" in value:
        raise ValueError(f"Use a file path relative to the repository root: {value}")
    if (
        PRIVATE_DIRS.intersection(parts)
        or parts[-1] == ".env"
        or parts[-1].startswith(".env.")
        or parts[-1].endswith(".srjoin.json")
        or path.suffix.lower() in KEY_SUFFIXES
    ):
        raise ValueError(f"Protected file or directory: {value}")
    return str(path)


def collect(repo, revision, paths):
    root = os.fsdecode(git(repo, "rev-parse", "--show-toplevel").rstrip(b"\n"))
    commit = git(root, "rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}")
    commit = commit.decode("ascii").strip()
    selected = list(dict.fromkeys(selected_path(value) for value in paths))
    listing = git(root, "ls-tree", "-lz", "--full-tree", commit, "--", *selected)
    entries = {}
    for record in listing.split(b"\0"):
        if record:
            metadata, filename = record.split(b"\t", 1)
            entries[os.fsdecode(filename)] = metadata.split()

    consumed = 0
    files = []
    for name in selected:
        fields = entries.get(name)
        if fields is None or fields[0] not in {b"100644", b"100755"}:
            raise ValueError(f"Expected a committed regular file: {name}")
        mode, _, object_id, size = fields
        consumed += int(size)
        if consumed > MAX_BYTES:
            raise ValueError("The selected file contents exceed 1 MiB")
        content = git(root, "cat-file", "blob", object_id.decode("ascii"))
        if b"\0" in content:
            raise ValueError(f"Expected UTF-8 text: {name}")
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ValueError(f"Expected UTF-8 text: {name}") from error
        files.append({"path": name, "mode": mode.decode("ascii"), "text": text})
    return {"commit": commit, "files": files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path, help="Create a new local JSON packet")
    parser.add_argument("paths", nargs="+", help="Exact file paths relative to the Git root")
    args = parser.parse_args()

    try:
        packet = collect(args.repo, args.ref, args.paths)
        if args.output is None:
            print(packet["commit"])
            for file in packet["files"]:
                print(file["path"])
            return

        contents = json.dumps(packet, ensure_ascii=True, indent=2) + "\n"
        fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as output:
                output.write(contents)
        except OSError:
            args.output.unlink()
            raise
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Source packet: git command failed (status {error.returncode})\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Source packet: {error}\n")


if __name__ == "__main__":
    main()
