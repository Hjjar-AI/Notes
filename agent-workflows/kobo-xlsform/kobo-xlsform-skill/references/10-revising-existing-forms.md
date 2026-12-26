# Revise a form from workbooks, screenshots, and feedback

Read this when updating an existing XLSForm or reconciling it with a spreadsheet or downstream reporting template.

## Audit before changing the form

Inspect the XLSForm and reference workbook separately. For the reference, inventory every sheet and record the role of each one. Include hidden sheets, tables, formulas, named ranges, validation rules, and report calculations that affect the requested output. Some spreadsheet readers expose ordinary validations but omit extension-backed rules. Check the original file when coverage matters. Keep placeholder records and cached report values out of any count of actual submissions.

Compare form fields and destination columns by meaning. A legal status and a contract type can be separate questions even when a destination workbook combines them. A qualification used for an appointment may differ from the most recent qualification earned. Preserve separate questions where the distinction matters. Use a mapping for exact label matches, code-to-label conversions, one-to-many or many-to-one relationships, and items awaiting confirmation.

Keep the current form ID, question paths, and persisted choice values unless the requested change calls for a migration. Check whether collection has started before moving a question across groups, changing a code, or redefining a field. [Kobo deployment and change guidance](https://support.kobotoolbox.org/deploy_form_new_project.html)

## Make questions and choices easy to answer

- Put common, owner-approved options first while retaining eligible alternatives. Use the hint to explain which official record provides the answer. Visibility, requiredness, and a suggested response are separate decisions.
- Compare cascading choices as `(parent_code, child_code)` pairs. A flat list of child names confirms spellings without proving a hierarchy. Use stable codes even when two labels are identical. Show the child question after a valid parent is selected.
- If the owner permits a manual fallback, put it last in each applicable filtered list and name it in the hint. Show a separate text field on that branch. Keep manual values distinguishable for reconciliation, and test changing the parent after answering the child.
- For dates, use the date control. If readers could confuse month and day, add a confirmation with labeled year, month, and day, or an unambiguous `YYYY-MM-DD` display. Make comparisons against optional dates blank-safe. Ask for the exact date or leave the answer empty when the policy permits it.

## Keep optional history optional

Expose the first or most recent event where it helps the normal workflow. Add an independently optional path for further history. If the respondent chooses a count for extra dates, `repeat_count` can use that count and return zero when the path is skipped. Use a separate date field in each repeat instance.

Check 0, 1, several, and unknown events if those states are supported. After adding dates, lower the count and change the first answer to a path where history is irrelevant. Check what is active and what is saved. When the client retains earlier repeat instances, gate the applicable fields by the repeat position as well as by the overall branch, then verify the saved and exported data. If chronology is required, exercise out-of-order dates, same-day policy, and a blank comparison field. [ODK repeat recipes](https://docs.getodk.org/form-repeats/) · [Position and indexed-repeat](https://docs.getodk.org/form-operators-functions/#repeat-groups)

## Verify collection and export separately

| Stage | What to check |
| --- | --- |
| Local conversion | Tab and field references, repeat and group structure, expressions, languages, and generated artifact identity. Record the validator and its result. |
| Runtime or preview | Branch changes, constraints, fallback options, date presentation, and repeat edits in the client staff will use. Name the client or harness actually tested. |
| Synthetic export | Codes and labels against the destination mapping, identifier lengths and leading zeros, date display, blank versus zero, manual values, and parent–child joins. |
| Live rollout | Approved production target, prior-version implications, and a test submission after the authorized deployment. |

Keep identifiers as text through the destination import. Normalize phones or other display formats only under a documented export rule. Put dissimilar grade scales into distinct values or columns unless an approved conversion exists. Inspect the exported repeat sheet and join it through the documented parent key. A local validation result establishes conversion and tested rules in that environment. [Kobo repeat data](https://support.kobotoolbox.org/managing_repeat_groups.html) · [Kobo export options](https://support.kobotoolbox.org/advanced_export.html)

Source and limits — source-only guide drawn from a form revision and its local conversion and JavaRosa validation record. Preview, live deployment, and actual exports remain checks to run against the adopting project's form and client.
