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

## Choose the reference for the task

| Task | Read |
| --- | --- |
| Create a form or fix an import | [Structure](references/01-xlsform-structure.md), [field types](references/02-field-types.md) |
| Write or debug logic | [Constraints](references/03-constraints.md), [calculations](references/05-calculations.md) |
| Build dropdowns and conditional lists | [Choices and cascades](references/04-choices-cascading.md) |
| Add groups or repeatable history | [Grouping and repeats](references/06-grouping-repeats.md) |
| Improve layout, hints or translations | [Best practices](references/07-best-practices.md), [multi-language](references/09-multi-language.md) |
| Revise an existing workbook or map a reference export | [Revising existing forms](references/10-revising-existing-forms.md) |
| Preview, deploy, collect or export | [Deployment and testing](references/08-deployment.md) |

## Work from the user's scope

1. Establish who answers, which clients and languages they use, the collection scope, and which outputs are required. If updating a form, check its version and existing submissions. Treat screenshots as examples and source files as evidence of the behavior they actually show.
2. Build or revise the fields, choice lists, and logic. Keep question paths and choice values stable when existing submissions or consumers depend on them. Derive status categories, history limits, and requiredness from the collection contract.
3. Validate with the available converter, then exercise the changed branches in the target client or a named harness. Record checks that still need a preview or export.

## Rules that affect the data

- Use `text` for identifiers, phones, serial numbers, and account numbers. Verify that export and import preserve them as text too.
- Match every inline select to a choice list. Keep names stable and unique where required, with choice names unique within their list.
- Pair every group and repeat opener with its matching end row.
- Use matching language suffixes for labels, hints, and constraint messages. Give each constraint an actionable message.
- Guard comparisons with optional fields. Keep visibility and requiredness separate.

## Deliver the requested artifact

For a review, report the findings and evidence. For an edit, deliver the revised XLSForm workbook when file tools are available. For text-only handoff, use separate TSV blocks for the sheets. Name the artifact version and verification scope. Deploy only within the authorized release task.
