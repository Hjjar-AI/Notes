# Reading results

Use this reference when interpreting the output of [lossless editing](../SKILL.md). For what the scripts cannot judge, read [limits-and-joins.md](limits-and-joins.md).

## Fidelity output

`fidelity.py` reports two kinds of findings:

1. **Original lines not found verbatim**, with the share of their word 4-grams that survive in the new set (lowest coverage first). Moving text between files is fine because the comparison is across all files.
2. **Fewer occurrences of facts**: URLs, emails, quoted strings, and numbers that disappeared.

## Classifying each reported line

Go through every reported line and put it in one of these:

- **Rewritten on purpose**: you changed the wording deliberately. Say which and why.
- **Reformatted only**: heading level, list marker, table pipe, or whitespace changed but the words did not.
- **Lost**: restore it by copying from the original with a script, then rerun the checks.

## Coverage scores

- A high coverage score is not proof: a short line can share all its phrases with other text that remains.
- A low score on a line you did not mean to change is a loss until shown otherwise.
- A line with fewer than four words is checked by whether its words appear anywhere in the new set; treat a miss as a loss until shown otherwise.

## Structure output

`structure.py` reports broken relative links and anchors, and files lacking required headings. Fix broken links by updating the target or the link, not by deleting the link. If a required heading is missing, add it (even if empty) or record why it does not apply to that file.
