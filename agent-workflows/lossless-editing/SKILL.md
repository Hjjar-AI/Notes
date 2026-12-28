---
name: lossless-editing
description: Prove that editing, merging, splitting, translating-layout, or reformatting text lost nothing. Use after any large edit of existing writing, before saying a restructure is complete, or when asked whether anything was dropped.
---

# Lossless Editing

Claim "nothing was lost" only with fresh output from a comparison against untouched originals. A matching file size or working links do not show that nothing was lost.

## When to use

- After a large edit, merge, split, or reformat of existing writing.
- Before reporting a restructure as complete.
- When someone asks whether anything was dropped.

## When not to use

- Filing or renaming documents (use [document archiving](../document-archiving/SKILL.md)).
- Reviewing one artifact across rounds (use [iterative artifact review](../iterative-artifact-review.md)).

## Run the checks

```sh
python3 scripts/fidelity.py ORIGINAL_DIR NEW_DIR
python3 scripts/structure.py NEW_DIR --require headings.txt
```

`fidelity.py` compares across all files, so moving text between files is fine. It reports original lines no longer present verbatim, with the share of their word 4-grams that survive, and numbers, URLs, quoted strings, and emails that disappeared. `structure.py` reports broken relative links and anchors, and files lacking required headings (one heading per line in `headings.txt`, written as it appears, for example `## Evidence`).

Run both scripts from this skill's folder, or pass their full paths. Both use only the Python standard library. See [reading-results.md](references/reading-results.md) for how to classify each reported line, and [limits-and-joins.md](references/limits-and-joins.md) for what the scripts cannot judge.

## Read the result

Go through every reported line and put it in one of these:

- **Rewritten on purpose** (say which and why).
- **Reformatted only** (heading level, list marker, table pipe).
- **Lost**: restore it by copying from the original with a script, then rerun.

A high coverage score is not proof: a short line can share all its phrases with other text. A low score on a line you did not mean to change is a loss until shown otherwise.

## Limits, to state in the report

The scripts cannot judge whether moved text still makes sense where it landed, whether pronouns or "as above" still point correctly, or whether two merged passages contradict. Read the joins. See [limits-and-joins.md](references/limits-and-joins.md).

For an independent check by a separate agent, see [fidelity-verifier](../roles/fidelity-verifier.md).

Source: generalized from a reusable agent and skill kit supplied for integration; examples use synthetic values and no project-specific paths.
