---
name: 01-xlsform-basics
description: Core XLSForm structure for KoboToolbox — the survey/choices/settings sheets, column names, settings options, upload errors. Use for any new form or spreadsheet-to-form conversion.
---

# XLSForm basics

## The three sheets (names must be exactly this, lowercase)

| Sheet      | Purpose                          | Required?          |
|------------|----------------------------------|--------------------|
| survey     | Questions, groups, logic         | always             |
| choices    | Options for select questions     | if any selects     |
| settings   | Form title, id, version, style   | recommended        |

## Minimal working form

survey
```tsv
type	name	label::Arabic (ar)	required
start	start
end	end
text	respondent_name	الاسم	yes
select_one yes_no	consent	هل توافق على المشاركة؟	yes
integer	household_size	عدد أفراد الأسرة	yes
note	thanks	شكراً لتعاونكم
```

choices
```tsv
list_name	name	label::Arabic (ar)
yes_no	yes	نعم
yes_no	no	لا
```

settings
```tsv
form_title	form_id	version	default_language	style
استمارة تجريبية	demo_form_v1	1	Arabic (ar)	pages
```

## Common survey columns

| Column             | Use                                            |
|--------------------|------------------------------------------------|
| type               | Question type (`select_one listname`)          |
| name               | Unique snake_case reference                    |
| label::Lang (code) | Question text per language                     |
| hint::Lang         | Small help text under the question             |
| required           | `yes` / empty                                  |
| relevant           | Show only if expression true                   |
| constraint         | Validation expression (use `.` for the value)  |
| constraint_message::Lang | Error text shown on failure             |
| calculation        | For `calculate` fields                         |
| choice_filter      | Cascading selects (see 04)                     |
| appearance         | Widget/layout tweaks (see 05)                  |
| default            | Pre-filled value                               |
| repeat_count       | Fixed number of repeat iterations (see 06)     |
| parameter          | Widget parameters (see 02)                     |

## settings columns

- `form_title`, `form_id` (stable machine id — don't change after deploy),
  `version` (bump on every change), `default_language`,
  `style` (`pages` = one screen per group with `field-list` appearance),
  `allow_choice_duplicates` (`yes` to permit the same name in one list — avoid).

## Hard rules

- Sheet headers in row 1, no merged cells, no blank header cells.
- In `type`, exactly one space: `select_one region`, `select_multiple crops`.
- `name`s: ASCII, unique across the whole form, not starting with a digit.
- Choice `name`s: ASCII, unique **within their list**; labels may repeat.
- Every `select_one X` must have rows in choices with `list_name = X`.
- When pasting TSV into Excel: paste into A1, keep tabs intact.

## Common upload errors → causes

| Error                          | Likely cause                                   |
|--------------------------------|------------------------------------------------|
| "Invalid question type"        | Two spaces or typo in `type`                   |
| "List X not found"             | Missing/mismatched `list_name` in choices      |
| "Duplicate name"               | Two questions share a `name`                   |
| Formula error on open          | Bad expression (unclosed `)` or `${typo}`)     |
| Arabic shows as ????           | File saved as CSV instead of .xlsx — use xlsx  |
