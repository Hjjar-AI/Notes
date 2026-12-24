# Field Types Reference

## Input types

| Type | Input | Notes |
|------|-------|-------|
| `text` | Free text | Use for ALL identifiers (IDs, phone, serial). Preserve leading zeros. |
| `integer` | Whole number | Not for IDs. Excel may lose leading zeros. |
| `decimal` | Decimal number | For ratings, measurements, points. |
| `date` | Date picker | Format YYYY-MM-DD internally |
| `time` | Time picker | |
| `datetime` | Date + time | |
| `geopoint` | GPS coordinates | lat, lon, alt, accuracy. Opens map on mobile. |
| `image` | Camera / photo | Stores file reference. |
| `audio` | Audio recorder | |
| `video` | Video recorder | |
| `barcode` | Camera scan | Scans QR/barcode into text value. |
| `signature` | Drawing pad | User draws signature. |
| `note` | Display only | Shows text, not a data field. No `name` needed. |

## Select types

| Type | Behavior | Notes |
|------|----------|-------|
| `select_one list_name` | Single choice from list | Most common |
| `select_multiple list_name` | Multiple choices from list | Use `selected()` in constraints |
| `select_one_from_file list_name` | Single choice from external CSV | For large lists (1000+) |
| `select_multiple_from_file list_name` | Multiple from external CSV | |

## Group types

| Type | Purpose |
|------|---------|
| `begin_group` | Visual grouping / sections / skip logic on group level |
| `end_group` | Closes the group |
| `begin_repeat` | Repeating section (e.g., list of children, list of vehicles) |
| `end_repeat` | Closes the repeat |

## When to use which

- **Free text answer** → `text`
- **Date** → `date`
- **Yes/No** → `select_one yes_no`
- **Gender** → `select_one gender`
- **Province** → `select_one province`
- **Province → District → Sub-district** → cascading `select_one` with `choice_filter`
- **Multiple diseases observed** → `select_multiple disease_list`
- **Number of children** → `integer`
- **GPS location** → `geopoint`
- **Photo evidence** → `image`
- **Auto-calculated name** → `calculate` type or `calculation` column
- **Display instructions** → `note`
- **Staff with multiple job changes** → `begin_repeat`
