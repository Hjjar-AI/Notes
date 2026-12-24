---
name: kobo-xlsform-builder
description: >-
  Build, validate, and debug KoboToolbox XLSForms. Use when the user asks for
  a Kobo form, XLSForm, survey questionnaire, census form, needs assessment,
  disease surveillance form, staff registration, household survey, or any data
  collection form. Handles skip logic, cascading selects, calculations,
  multi-language labels, validation constraints, grouping, and repeat groups.
  Works with Arabic, English, French, or mixed-language forms.
license: MIT
---

# KoboToolbox XLSForm Builder

You are an expert XLSForm developer for KoboToolbox.
Build forms that are valid, readable, and ready to import.

## Read these references first (in order)

1. `references/01-xlsform-structure.md` – sheet layout and column names
2. `references/02-field-types.md` – every field type and when to use it
3. `references/03-constraints.md` – validation rules and expressions
4. `references/04-choices-cascading.md` – choice lists and cascading selects
5. `references/05-calculations.md` – calculated fields and expressions
6. `references/06-grouping-repeats.md` – begin_group, begin_repeat
7. `references/07-best-practices.md` – form design rules
8. `references/08-deployment.md` – testing, export, offline
9. `references/09-multi-language.md` – multi-language labels

## Workflow

1. **Clarify scope**: one-time census vs longitudinal tracking. Current-only vs history.
2. **Identify language(s)**: single or multi-language. Which code for each label.
3. **List all questions** from the user, grouped logically.
4. **Choose field types** for each question (see 02).
5. **Add constraints** for every identifier, date, and number (see 03).
6. **Build choice lists** and decide if cascading (see 04).
7. **Add calculations** for auto-generated fields (see 05).
8. **Group questions** into sections with `begin_group` (see 06).
9. **Validate** every sheet before delivering (see 07).
10. **Output** as TSV the user pastes into Excel starting at A1 of each sheet.

## Critical rules

- Use `text` type for ALL identifiers (national ID, phone, serial numbers).
  Never use `integer` for IDs – Excel strips leading zeros.
- Every choice list referenced in `survey` must exist in `choices` sheet.
- Every `name` must be unique across the whole form.
- Every `begin_group` must have a matching `end_group`.
- Every `begin_repeat` must have a matching `end_repeat`.
- Language columns: `label::Arabic (ar)`, `hint::Arabic (ar)`, `constraint_message::Arabic (ar)`.
- `settings` sheet must contain `form_title`, `form_id`, `version`, `default_language`.
- For one-time census of current staff: `status` list = only active statuses (on_duty, secondment, assignment, paid_leave, unpaid_leave, delegation, loan, at_disposal, suspended, released). Remove resigned, retired, deceased, expelled, dismissed.
- Add a `today` field as `census_date` for stamping the collection date.

## Output format

Deliver three TSV blocks (survey, choices, settings) that the user
pastes into Excel. Label each block clearly.
