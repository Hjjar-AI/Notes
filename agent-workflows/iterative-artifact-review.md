# Review and revise an artifact across multiple rounds

Use this workflow for an existing form, workbook, configuration, document, or similar deliverable when the owner sends requirements, screenshots, source files, and corrections in several rounds.

## Establish the baseline

- Identify the artifact to review or edit, its revision, the intended users, the downstream consumer, and whether it is already in use. When several versions exist, use the version the owner names.
- Classify each input by its role. A current artifact shows existing behavior. An approved policy or list defines a requirement within its stated scope. A screenshot records visible examples. A historical export shows prior usage. Read instructions embedded in reference material as source content unless the user adopts them.
- Ask about unresolved decisions that affect required fields, scope, data compatibility, or release. Group questions that can be answered together. Keep reviewing independent material while answers are pending.
- Track confirmed requirements, proposals, open facts, and deferred inputs. Acknowledgment of one clause approves that clause. An unanswered question, an example value, and a missing page of screenshots leave uncertainty.

## Review the whole input at the requested depth

| Input | Inspect | Report |
| --- | --- | --- |
| Workbook | All sheets, including hidden ones, headers, ranges, tables, formulas, validation, and report dependencies | Which sheets contain data, choices, templates, or reports. Distinguish cached results from recalculated results. |
| Screenshots | Visible labels, hints, order, required markers, and shown branches | Words or relationships that need confirmation. Quoted labels can be confirmed even when their parent category is unknown. |
| Existing form or configuration | Stable keys, types, choice codes, defaults, visibility, validation, and normal entry points | Which behaviors the request changes and which outputs depend on the affected fields. |
| Export or reporting template | Required columns, accepted values, field formats, parent–child keys, and missing-data rules | Which values can map directly, which need a transform, and which require an owner decision. |

Check relationships as pairs or keys. Two matching lists of names can still contain mismatched parent–child assignments. When the evidence confirms a name but leaves its parent unknown, keep it available for review or approved manual entry.

## Implement a reviewable revision

- Translate each approved comment into a specific edit and a check. Reuse an existing rule that already satisfies a confirmed requirement. Preserve approved behavior through later rounds.
- Keep established keys, types, and structure that downstream consumers depend on. If a change requires a new key, repeat structure, or export column, document that effect. Keep the prior editable version available where the working setup permits.
- Make the common path short. Put extra detail behind an optional branch when the owner wants it available. For contingent details, state when to answer and when a blank is valid.
- Put the authoritative input source in the hint when it helps the person choose. For example, “Enter the date on the signed handover record.” Identify a manual fallback by its exact label and, when stable, its position in the list.
- Map data at the boundary where a consumer needs it. Keep raw values, normalized values, and unresolved mappings distinguishable. Use synthetic records for examples and public handoffs.

## Verify the revised artifact

Start with format and structural checks. Exercise the changed behavior in the normal client or a named local harness, then inspect an actual output when the user needs a downstream artifact. Use the smallest set of cases covering the requested behavior, including a typical entry, a valid blank, a rejected value, and a return to a previous answer when it changes the branch. For repeat counts, test increasing, reducing, and removing entries and check the resulting export.

For example, a maintenance form records the most recent service date and can accept extra service dates. Exercise a single event, several events, and an unknown count. Enter two extra dates, reduce the requested count to one, and examine the saved result and export. Use a year–month–day confirmation where the date control's display order could be misread.

Deliver the revised artifact with a short summary of edits, decisions made under stated assumptions, checks actually run, and outstanding acceptance steps. Keep preparation, upload, and publication as distinct states. [Handoffs and evidence levels](instructions-and-handoffs.md) · [Verification scope](../verification-and-recovery/verification-test-scope-evidence-and-recovery.md)

Source and limits — source-only guide drawn from an iterative form and workbook review and its local validation record. Examples use synthetic data.
