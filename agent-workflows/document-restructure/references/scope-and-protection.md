# Scope and protection

Use this reference for the first and last steps of [document restructure](../SKILL.md): settling scope, protecting originals, and reporting. For mapping and templates, read [mapping-and-template.md](mapping-and-template.md). For moving and extending text, read [move-and-extend.md](move-and-extend.md).

## Scope questions

Ask only what changes the work, in one round:

- Which files: all, or a subset? Name the subset explicitly.
- Extend how: elaborate existing points, fill stated gaps, add new sections or chapters?
- Reorganise how: merge files, one standard structure, or order only?
- Output: copy or in place? If in place, where is the untouched copy kept?

Do not ask about preferences that do not change the work. If the user has already answered a question, do not ask it again.

## Protecting the originals

- Copy the folder before touching it and never write to the copy. Every later check compares against it.
- Keep the copy outside the output tree so it is not itself restructured.
- Record the copy location in the report so the comparison can be reproduced.
- Without an untouched copy, loss cannot be proven absent. Do not claim a restructure is lossless without one.

## Verification and report

Run the checks in [lossless editing](../../lossless-editing/SKILL.md) against the untouched copy. A matching file size or working links do not show that nothing was lost.

Report per file: output path, size before and after, what was added, what moved, gaps filled and left open, sources added, and anything inconsistent or lost. State what was not checked. Do not paste chapter or document text into the report.

## Scale

For large sets, work file by file and verify each batch before moving to the next. Parallel agents are safe for reading and research; give each file only one writer to avoid conflicting edits.
