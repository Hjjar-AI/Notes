---
name: 02-question-types
description: Kobo/XLSForm question types with usage examples — numbers, selects, dates, media (photo/audio), GPS, barcode, consent, meta questions (start, deviceid, audit), and the parameter column.
---

# Question types

## Quick reference

| Category | Types |
|----------|-------|
| Text     | `text`, `barcode` (scan → text) |
| Numbers  | `integer`, `decimal`, `range` (slider) |
| Choice   | `select_one`, `select_multiple` |
| Time     | `date`, `time`, `datetime` |
| Geo      | `geopoint`, `geotrace`, `geopolyline` |
| Media    | `image`, `audio`, `video`, `file` |
| Passive  | `note`, `calculate`, `hidden` |
| Meta     | `start`, `end`, `today`, `deviceid`, `username`, `phonenumber`, `audit` |
| Consent  | `acknowledge` (must tick to proceed) |

## Examples

### Slider (range) — parameters in the `parameter` column (verify exact keys in current docs)

```tsv
type	name	label::Arabic (ar)	parameter
range	satisfaction	مدى رضاك عن الخدمة (1 إلى 5)	start=1 end=5 step=1
```

### Multi-select with a limit

```tsv
type	name	label::Arabic (ar)	constraint	constraint_message::Arabic (ar)
select_multiple services	الخدمات المستخدمة	count-selected(.) <= 3	اختر ثلاث خدمات كحد أقصى
```

### Consent that must be ticked

```tsv
type	name	label::Arabic (ar)	required
acknowledge	consent	أقر بأنني موافق على المشاركة في هذا الاستبيان	yes
```

### Photo with reduced size (saves data; Collect)

```tsv
type	name	label::Arabic (ar)	parameter
image	site_photo	صورة الموقع	max-pixels=1024
```

### GPS point

```tsv
type	name	label::Arabic (ar)	required
geopoint	location	تسجيل الموقع	yes
```

### Meta block (put at the top of the form)

```tsv
type	name	label
start	start
end	end
today	today
deviceid	device_id
audit	audit_log
```

## Caveats

- `deviceid`, `phonenumber`: reliable in KoboCollect (Android); blank or
  meaningless in anonymous web links.
- `username`: only meaningful when submitters must log in.
- `audit`: detailed change-tracking in Collect; web support is partial (verify).
- `file` upload: web forms only — Collect cannot attach arbitrary files.
- `barcode` requires a scanning app on the device (e.g. Google Play Services /
  a ZXing scanner).
- Avoid `rank`/`score` matrix types: poorly supported; build with
  `select_one` rows instead.
