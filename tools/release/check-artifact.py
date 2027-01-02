"""Verify an artifact against a separately obtained JSON release record."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def parse_manifest(path):
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict) or type(record.get("format")) is not int or record["format"] != 1:
        raise ValueError("Expected artifact manifest format 1")
    if not isinstance(record.get("artifact"), str):
        raise ValueError("Manifest is missing the artifact filename")
    size = record.get("bytes")
    if type(size) is not int or size < 0:
        raise ValueError("Manifest byte count must be a nonnegative integer")
    checksum = record.get("sha256")
    if not isinstance(checksum, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", checksum):
        raise ValueError("Expected a complete SHA-256 digest")
    revisions = record.get("sources")
    if not isinstance(revisions, dict) or not revisions:
        raise ValueError("Manifest must name at least one source revision")
    if any(not name or not isinstance(sha, str) or not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}", sha)
           for name, sha in revisions.items()):
        raise ValueError("Expected named sources with full Git object IDs")
    return record


def check(artifact, record, expected_sources):
    if artifact.name != record["artifact"]:
        raise ValueError("Artifact filename differs from the release record")
    for name, expected in expected_sources:
        if record["sources"].get(name, "").lower() != expected.lower():
            raise ValueError(f"Source revision does not match the requested {name}")
    checksum = hashlib.sha256()
    count = 0
    with artifact.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            count += len(chunk)
            if count > record["bytes"]:
                raise ValueError("Artifact is larger than recorded")
            checksum.update(chunk)
    if count != record["bytes"] or checksum.hexdigest() != record["sha256"].lower():
        raise ValueError("Artifact byte count or SHA-256 differs from the release record")


def source(value):
    name, separator, sha = value.partition("=")
    if not separator or not re.fullmatch(r"[A-Za-z0-9._-]+", name) or not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}", sha):
        raise argparse.ArgumentTypeError("expected NAME=FULL_GIT_OBJECT_ID")
    return name, sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--expect-source", type=source, action="append", required=True)
    args = parser.parse_args()
    names = {name for name, _ in args.expect_source}
    if len(names) != len(args.expect_source):
        parser.error("Provide each source name once")
    try:
        record = parse_manifest(args.manifest)
        check(args.artifact, record, args.expect_source)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Verified size, SHA-256, filename and {len(names)} expected source revision(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
