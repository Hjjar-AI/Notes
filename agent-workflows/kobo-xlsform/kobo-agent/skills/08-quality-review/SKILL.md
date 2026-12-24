---
name: 08-quality-review
description: Pre-deployment QA checklist for XLSForms, testing matrix, duplicate-submission strategies, PII/privacy rules, and a lightweight review workflow inside Kobo.
---

# Quality and review

## Pre-deploy checklist

- [ ] All `name`s unique, snake_case, ASCII
- [ ] Every select has matching `list_name` rows; no orphan choices
- [ ] Every constraint has a `constraint_message` in the form language
- [ ] Date logic is blank-safe (`${x} = '' or …`)
- [ ] IDs/phones/account numbers are `text` (+ regex), never integer
- [ ] `required` only where truly mandatory (over-requiring → junk answers)
- [ ] Default language set; every `label::` column header spelled identically
- [ ] `version` bumped on every re-upload
- [ ] Previewed in BOTH web form and KoboCollect
- [ ] Test export → check long numbers and dates in the XLS export
- [ ] RTL rendering checked (Arabic labels)

## Test matrix (minimum 5 submissions)

| Case                     | Checks                          |
|--------------------------|---------------------------------|
| Fastest happy path       | No blockers                     |
| Refuse/blank optionals   | Blank-safe logic actually saves |
| Wrong formats            | Every constraint message shows  |
| Extreme values           | 0, max, future dates rejected   |
| Repeat edge              | Count = 0 or very large         |

## Duplicates (Kobo cannot block them)

Pick one or combine:

1. **Review field workflow** (simple, works today):

```tsv
type	name	label::Arabic (ar)	default	required
select_one review_status	review_status	حالة المراجعة	draft	yes
```
choices: `draft / approved / needs_fix`. Supervisors filter the data table on
`draft`, verify against source documents, then set `approved` (needs "change"
permission). Reports filter on `approved` only.

2. **Post-export dedupe**: export → check duplicates on the ID column in
   Excel/pandas → clean → re-import if needed.
3. **Registers/Entities**: Kobo has newer registry features for unique
   entities — evolving area; verify in current docs before promising it.

## Privacy rules

- Collect the minimum PII; free-text fields can accidentally capture extra PII.
- Restrict permissions; supervisors ≠ admins.
- Never put real submissions in repos, chat examples, or screenshots.
- Public anonymous links can be submitted to by anyone — don't use them for
  sensitive forms; require login instead.

## Reviewing someone else's XLSForm (audit order)

1. Sheet/column structure (01) → 2. types (02) → 3. logic/regex (03) →
4. lists/cascades (04) → 5. layout/languages (05) → 6. repeats/export shape
(06) → 7. permissions/deployment (07). Report findings as a table:
`column | issue | severity | fix`.
