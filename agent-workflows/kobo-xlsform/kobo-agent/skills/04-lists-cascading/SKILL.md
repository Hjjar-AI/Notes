---
name: 04-lists-cascading
description: Choice lists in XLSForm — choices sheet rules, cascading (filtered) selects with choice_filter, very long lists, external CSV choices, and duplicate-name handling.
---

# Lists and cascading selects

## Choices sheet rules

- Columns: `list_name`, `name`, `label::Lang (code)`, optional extra columns
  for filtering, optional `image` column (filename of attached image).
- One table can hold many lists; keep related lists adjacent for readability.

## Cascading selects (region → district → city)

survey
```tsv
type	name	label::Arabic (ar)	choice_filter
select_one region	region	المحافظة / المنطقة
select_one district	district	المديرية / القضاء	district_region=${region}
select_one city	city	المدينة / البلدة	city_district=${district}
```

choices (extra columns = filter keys)
```tsv
list_name	name	label::Arabic (ar)	district_region	city_district
region	north	الشمال
region	south	الجنوب
district	north_a	المنطقة الشمالية أ	north
district	north_b	المنطقة الشمالية ب	north
district	south_a	المنطقة الجنوبية أ	south
city	city_a1	مدينة أ1		north_a
city	city_a2	مدينة أ2		north_a
city	city_b1	مدينة ب1		north_b
city	city_s1	مدينة س1		south_a
```

Rules: the filter column in **choices** holds the parent's `name` (machine
value), and `choice_filter` in **survey** compares it to the parent answer.
Always select parents top-down; a filtered child shows nothing until its
parent is answered.

## Very long lists (hundreds+)

- Up to a few hundred rows: fine directly in the choices sheet.
- Thousands: use an external CSV (verify current Kobo menu path):
  - Type `select_one_external citylist` in survey.
  - Upload `citylist.csv` (columns: `name`, `label`, filter columns) as a
    form attachment/media file.
  - Keep `choice_filter` the same way.
- Always pair long lists with a filter or split them — long scroll lists cause
  data-entry errors.

## Duplicates

- `name` must be unique per list. Two options with identical labels still need
  different names (`other_1`, `other_2`).
- `allow_choice_duplicates` in settings: leave unset unless you truly need it.

## "Other" options

```tsv
type	name	label::Arabic (ar)	relevant
select_one source	water_source	مصدر المياه
text	source_other	حدد المصدر	${water_source}='other'
```

Make the follow-up `relevant` + `required` so "Other" is always specified.
