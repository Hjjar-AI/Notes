"""Check unqualified Android string resources against explicit locale folders."""

import argparse
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


RESOURCE_TYPES = {"string", "string-array", "plurals"}
LOCALE = re.compile(r"(?:[a-z]{2,3}(?:-r[A-Z]{2})?|b\+[A-Za-z0-9]+(?:\+[A-Za-z0-9]+)*)")


def read_resources(directory):
    resources = {}
    if directory.exists() and not directory.is_dir():
        raise ValueError(f"{directory}: expected a resource directory")
    for path in sorted(directory.glob("*.xml")):
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as error:
            raise ValueError(f"{path}: {error}") from error
        if root.tag != "resources":
            raise ValueError(f"{path}: expected a resources document")
        for item in root:
            kind = item.get("type") if item.tag == "item" else item.tag
            if kind not in RESOURCE_TYPES:
                continue
            name = item.get("name")
            if not name:
                raise ValueError(f"{path}: {kind} has no name")
            key = ("array" if kind == "string-array" else kind, name)
            if key in resources:
                raise ValueError(f"{path}: repeated {kind}/{name} (also in {resources[key][1]})")
            translatable = item.get("translatable", "true")
            if translatable not in {"true", "false"}:
                raise ValueError(f"{path}: invalid translatable attribute on {kind}/{name}")
            resources[key] = (translatable == "true", path)
    return resources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--res", type=Path, action="append", required=True, help="One source set's res folder. Repeat for other sets.")
    parser.add_argument("--locale", action="append", required=True, help="Android locale qualifier, e.g. en, pt-rBR, or b+sr+Latn.")
    args = parser.parse_args()
    if any(not LOCALE.fullmatch(locale) for locale in args.locale):
        parser.error("Use Android locale qualifiers without 'values-' or device qualifiers")
    failed = False
    checked = declared = 0
    try:
        for directory in args.res:
            if not directory.is_dir():
                raise ValueError(f"{directory}: missing res directory")
            base = read_resources(directory / "values")
            declared += len(base)
            expected = {key for key, (translatable, _) in base.items() if translatable}
            for locale in sorted(set(args.locale)):
                localized_dir = directory / f"values-{locale}"
                localized = read_resources(localized_dir)
                for key in sorted(expected - localized.keys()):
                    print(f"{localized_dir}: missing {'/'.join(key)}", file=sys.stderr)
                    failed = True
                for key in sorted(localized.keys() - expected):
                    reason = "non-translatable base key" if key in base else "missing base key"
                    print(f"{localized[key][1]}: unexpected {'/'.join(key)} ({reason})", file=sys.stderr)
                    failed = True
                checked += len(expected)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    if not declared and not failed:
        print("No base string resources in the selected source sets", file=sys.stderr)
        return 2
    if not failed:
        print(f"Checked {checked} resource/locale pairs across {len(args.res)} source set(s).")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
