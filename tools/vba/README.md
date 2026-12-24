# VBA extraction

[extract_vba.py](extract_vba.py) saves the VBA source of an Office file for review without running any macro.

```bash
python3 -m venv .venv
.venv/bin/pip install oletools
.venv/bin/python tools/vba/extract_vba.py workbook.xlsm --out vba-review
```

Redaction only catches common token and assignment patterns. Read the output before sharing it, and use `--raw` only for a private copy.

*Simplified from a ShiftReport tool supplied on 23 December 2026: its fallback reader depended on a module that was not included, so only the oletools path was kept.*

## All files in this folder

- [extract_vba.py](extract_vba.py)

[Tools index](../README.md)
