---
name: 08-quality-review
description: Pre-deployment QA checklist for XLSForms, testing matrix, duplicate-submission strategies, PII/privacy rules, and a lightweight review workflow inside Kobo.
---

# Quality and review

## Audit an existing form or a reference workbook

- Identify the baseline version, active clients, and whether submissions exist. Review all reference sheets for input fields, lookup columns, formulas, validations, reports, and example rows.
- Map source fields by meaning and compare linked lists as parent–child pairs. Keep spreadsheet formulas and cached results separate from observed data and form runtime behavior.
- Confirm unclear mappings before assigning codes. If the owner permits a last-option manual fallback, check the hint, the input field, and the export when the parent choice changes. Preserve stable question paths and choice codes where existing submissions depend on them.

## Pre-deploy checklist

- [ ] All `name`s unique, snake_case, ASCII
- [ ] Every select has matching `list_name` rows; no orphan choices
- [ ] Every constraint has a `constraint_message` in the form language
- [ ] Date logic is blank-safe (`${x} = '' or …`)
- [ ] IDs/phones/account numbers are `text` (+ regex), never integer
- [ ] `required` only where truly mandatory (over-requiring → junk answers)
- [ ] Default language set; every `label::` column header spelled identically
- [ ] `version` bumped on every re-upload
- [ ] Previewed in each client used for collection
- [ ] Test export → check long numbers and dates in the XLS export
- [ ] RTL rendering checked (Arabic labels)

## Pick test cases that cover the revised behavior

| Case                     | Checks                          |
|--------------------------|---------------------------------|
| Fastest happy path       | No blockers                     |
| Refuse/blank optionals   | Blank-safe logic actually saves |
| Wrong formats            | Every constraint message shows  |
| Extreme values           | 0, max, future dates rejected   |
| Cascading choice         | Change the parent after answering the child and test the manual fallback |
| Optional history         | Skip, add several entries, reduce the count, and inspect saved data |
| Export contract          | Text identifiers, unambiguous dates, valid blanks, codes/labels, repeat joins |

Run a local conversion check first, then exercise the relevant branches in a preview or named harness. Verify exports separately with synthetic submissions. Report which stages ran against the delivered version.

## Cross-submission duplicates

A constraint on one answer checks that submission. Cross-submission checks require a lookup or review mechanism. Choose what fits connectivity and the risk of simultaneous submissions.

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
3. **Lookup-backed check**: If the project uses a linked reference dataset, test refresh delays, offline collection, simultaneous submissions, and editing an existing submission. Maintain an independent review when duplicates still matter. [Kobo submission editing guidance](https://support.kobotoolbox.org/howto_edit_single_submissions.html)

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
