#!/usr/bin/env python3
"""Preview or copy the Android starter into a Git checkout without replacing files."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

KIT = Path(__file__).resolve().parent


def inventory(include, omit, optional_only):
    starter = KIT / "starter"
    base = {path.relative_to(starter): path for path in starter.rglob("*") if path.is_file()}
    numbers = {path.name[:2] for path in base if path.parent == Path(".github/workflows")}
    unknown_omissions = set(omit) - numbers
    if unknown_omissions:
        raise ValueError("Unknown starter workflow numbers: " + ", ".join(sorted(unknown_omissions)))
    selected = {} if optional_only else {
        path: source for path, source in base.items()
        if path.parent != Path(".github/workflows") or path.name[:2] not in omit
    }
    optional = {path.name[:2]: path for path in (KIT / "optional-workflows").glob("[0-9][0-9]-*.yml")}
    unknown = set(include) - optional.keys()
    if unknown:
        raise ValueError("Unknown optional workflow numbers: " + ", ".join(sorted(unknown)))
    for number in include:
        path = optional[number]
        selected[Path(".github/workflows") / path.name] = path
    return sorted(selected.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--include", nargs="*", default=[], metavar="NUMBER",
                        help="Add optional workflow numbers, such as 02 07 08")
    parser.add_argument("--omit", nargs="*", default=[], metavar="NUMBER",
                        help="Skip selected starter workflows, such as 06 for a library")
    parser.add_argument("--optional-only", action="store_true", help="Copy only selected optional workflow files")
    parser.add_argument("--apply", action="store_true", help="Copy files absent from the checkout")
    args = parser.parse_args()
    root = args.checkout.resolve(strict=True)
    git_root = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                                       text=True, stderr=subprocess.DEVNULL).strip()
    if Path(git_root).resolve() != root:
        raise ValueError("Select the Git repository root")
    if args.optional_only and (not args.include or args.omit):
        parser.error("--optional-only requires --include and excludes --omit")
    targets = inventory(args.include, args.omit, args.optional_only)
    new = []
    for relative, source in targets:
        destination = root / relative
        if any((root / part).is_symlink() for part in [relative, *relative.parents]):
            raise ValueError(f"Refusing symlink in destination path for {relative}")
        if source.is_symlink() or any(parent.exists() and not parent.is_dir()
                                     for parent in destination.parents if parent.is_relative_to(root)):
            raise ValueError(f"Invalid destination or source for {relative}")
        if destination.exists():
            if destination.is_file() and destination.read_bytes() == source.read_bytes():
                continue
            raise ValueError(f"Existing file differs: {relative}. Merge it by hand.")
        new.append((relative, source))
    for relative, source in new:
        print(relative.as_posix())
        if args.apply:
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            with source.open("rb") as incoming, destination.open("xb") as outgoing:
                shutil.copyfileobj(incoming, outgoing)
    print(f"{len(new)} new files {'installed' if args.apply else 'proposed'}.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Install stopped. {error}")
