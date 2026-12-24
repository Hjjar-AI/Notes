# XLSForm Structure

An XLSForm is an Excel file (.xlsx) with 3 worksheets: `survey`, `choices`, `settings`.

## survey sheet

Core columns (minimum):

| Column | Required | Notes |
|--------|----------|-------|
| type | yes | Field type: text, integer, select_one, begin_group, etc. |
| name | yes | Unique identifier, ASCII lowercase with underscores, no spaces |
| label | yes* | Display text. Use `label::Arabic (ar)` for Arabic. |
| required | no | `yes` or leave blank |
| relevant | no | Skip logic expression. Field shows only when true. |
| constraint | no | Validation expression. Data rejected when false. |
| constraint_message | no | Message shown when constraint fails |
| calculation | no | Auto-computed value |
| appearance | no | Layout hints: field-list, minimal, horizontal, etc. |
| hint | no | Help text under the label. Use `hint::Arabic (ar)` |
| choice_filter | no | Filter choices dynamically. Used with cascading selects. |

Special types that are NOT fields (no label needed):

```
start       → auto timestamp when form opens
end         → auto timestamp when form submitted
today       → auto date stamp
now         → auto datetime stamp
deviceid    → device identifier
username    → collector username
phonenumber → device phone number
```

## choices sheet

| Column | Notes |
|--------|-------|
| list_name | Must match `select_one` or `select_multiple` name in survey |
| name | Unique within the list, ASCII lowercase_with_underscores |
| label | Display text. Use `label::Arabic (ar)` |
| [extra] | Optional extra column for choice_filter. E.g. `governorate` |

## settings sheet

| Column | Required | Notes |
|--------|----------|-------|
| form_title | yes | Display title of the form |
| form_id | yes | Unique ID, lowercase, underscores |
| version | yes | Version number (1, 2, 3...) |
| default_language | yes | Language code: `en`, `ar`, `fr` |
| instance_name | no | Expression for named instances in exports |
| style | no | `pages` (default) or `table` |

## File naming

Save as `.xlsx` with the form_id as the filename:
`my_form_name_v1.xlsx`

## Import steps

1. Open Excel or Google Sheets.
2. Create 3 sheets named exactly: `survey`, `choices`, `settings`.
3. Paste each TSV starting at cell A1 of the matching sheet.
4. Save as `.xlsx`.
5. KoboToolbox → New Project → Upload an XLSForm.
6. Preview → check for errors → Deploy.

## Common import errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Duplicate name" | Same name used twice | Rename one |
| "Choice list not found" | `select_one X` but no list X in choices | Add list X |
| "Unmatched begin/end" | `begin_group` without `end_group` | Add end_group |
| "Invalid type" | Typo in type column | Check against field type list |
| "Label required" | Missing label on a visible field | Add label |
| "Column not recognized" | Misspelled column header | Use exact header name |
