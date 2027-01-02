"""Validate a bounded UTF-8 contributor CSV against a JSON column contract."""

import argparse
import csv
from io import StringIO
import json
from pathlib import Path
import sys
import unicodedata


def schema_fields(path):
    spec = json.loads(path.read_text(encoding="utf-8"))
    columns = spec.get("columns") if isinstance(spec, dict) else None
    if not isinstance(columns, dict) or not columns:
        raise ValueError("Schema requires a nonempty columns object")
    for name, rules in columns.items():
        if not name or name != normalize_header(name) or not isinstance(rules, dict):
            raise ValueError("Schema column names must be nonempty and normalized")
        if rules.keys() - {"required", "choices"} or not isinstance(rules.get("required", False), bool):
            raise ValueError(f"Invalid options for schema column {name}")
        choices = rules.get("choices")
        if "choices" in rules and (
            not isinstance(choices, list) or not choices
            or any(not isinstance(value, str) or not value or value != value.strip() for value in choices)
        ):
            raise ValueError(f"Choices for {name} must be a nonempty list of trimmed, nonempty strings")
    return columns


def normalize_header(value):
    return unicodedata.normalize("NFC", value.strip())


def check_rows(rows, columns, max_records):
    header = [normalize_header(value) for value in next(rows, [])]
    if not header:
        raise ValueError("Line 1: missing header")
    positions = {}
    for number, name in enumerate(header, 1):
        if not name or name in positions:
            raise ValueError(f"Header column {number}: blank or duplicated name")
        if name not in columns:
            raise ValueError(f"Header column {number}: unknown name")
        positions[name] = number
    required = {name for name, rules in columns.items() if rules.get("required")}
    missing = required - positions.keys()
    if missing:
        raise ValueError("Required columns missing: " + ", ".join(sorted(missing)))

    count = errors = 0
    for row in rows:
        if not row:
            continue
        count += 1
        if count > max_records:
            raise ValueError(f"CSV exceeds {max_records} records")
        if len(row) != len(header):
            print(f"Record {count}, ending on line {rows.line_num}: wrong column count", file=sys.stderr)
            errors += 1
            continue
        for number, (name, value) in enumerate(zip(header, row), 1):
            rules = columns[name]
            value = value.strip()
            if not value and name in required:
                reason = "required value is blank"
            elif value and "choices" in rules and value not in rules["choices"]:
                reason = "value is outside the allowed choices"
            else:
                continue
            print(f"Record {count}, ending on line {rows.line_num}, column {number}: {reason}", file=sys.stderr)
            errors += 1
    if count == 0:
        raise ValueError("CSV has no data records")
    print(f"Checked {count} records, {errors} errors.")
    return int(errors > 0)


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--schema", type=Path, required=True)
    parser.add_argument("--max-bytes", type=positive, default=2_000_000)
    parser.add_argument("--max-records", type=positive, default=1000)
    args = parser.parse_args()
    try:
        columns = schema_fields(args.schema)
        with args.csv_file.open("rb") as stream:
            payload = stream.read(args.max_bytes + 1)
        if len(payload) > args.max_bytes:
            raise ValueError(f"CSV exceeds {args.max_bytes} bytes")
        data = payload.decode("utf-8-sig")
        if "\0" in data:
            raise ValueError("CSV contains a NUL character")
        # splitlines() also splits Unicode separators that are valid field content.
        rows = csv.reader(StringIO(data, newline=""), strict=True)
        return check_rows(rows, columns, args.max_records)
    except UnicodeDecodeError:
        print("CSV or schema is not UTF-8", file=sys.stderr)
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
