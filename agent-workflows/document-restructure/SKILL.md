---
name: document-restructure
description: Extend, reorganise, merge, or standardise a set of documents without losing the author's content. Use when asked to expand, restructure, clean up, unify, fill gaps in, or improve a folder of writing.
---

# Document Restructure

The author's existing text is the asset. Arrange it better and add to it; never silently replace it with your own version. The workflow is folder-agnostic: it applies to thesis chapters, course notes, a knowledge base, reports, a manual, or any set of related documents.

## When to use

- A folder of writing needs a consistent structure, merged files, or filled gaps.
- Existing text must be preserved while new material is added.
- The user asks to "improve the whole" of a document set, even without saying "restructure".

## When not to use

- Filing or renaming documents by function (use [document archiving](../document-archiving/SKILL.md)).
- Reviewing one artifact across rounds (use [iterative artifact review](../iterative-artifact-review.md)).
- Checking citations in isolation (use [sourced claims](../sourced-claims/SKILL.md)).

## Inputs to confirm first

Ask only what changes the work, in one round: which files (all or a subset); how to extend (elaborate existing points, fill stated gaps, add new sections); how to reorganise (merge files, one standard structure, or order only); and output (copy or in place). See [scope-and-protection.md](references/scope-and-protection.md).

## Workflow

1. **Settle scope.** Confirm files, extension mode, reorganisation mode, and output location. See [scope-and-protection.md](references/scope-and-protection.md).
2. **Protect the originals.** Copy the folder before touching it and never write to the copy. Every later check compares against it. Without it, loss cannot be proven absent. See [scope-and-protection.md](references/scope-and-protection.md).
3. **Map before editing.** Read every file. Record per file: purpose, sections, open items the author listed, duplicates, and contradictions. Do not resolve a contradiction yourself; record both and flag it. See [mapping-and-template.md](references/mapping-and-template.md).
4. **Agree on one template.** Derive it from the material, not from a generic outline. Keep every heading even when a part is empty, and say it is empty. See [mapping-and-template.md](references/mapping-and-template.md).
5. **Move by script, add by hand.** Never retype existing text. Cut and place blocks with a script that reads the original bytes. Put text you cannot place yet in a clearly headed holding block, then merge it in a second pass. See [move-and-extend.md](references/move-and-extend.md).
6. **Extend honestly.** Mark what you added as distinct from what the author wrote. Label unsourced background as general background. Leave author-only facts as visible blanks. For disputed subjects, follow [balanced treatment](../balanced-treatment/SKILL.md). See [move-and-extend.md](references/move-and-extend.md).
7. **Verify, then report.** Run the checks in [lossless editing](../lossless-editing/SKILL.md). Report what was added, what moved, what is still open, and what was not checked. See [scope-and-protection.md](references/scope-and-protection.md).

## Scale and roles

For large sets, work file by file and verify each batch. Parallel agents are safe for reading and research; give each file only one writer. The typical pipeline is: [corpus-mapper](../roles/corpus-mapper.md) → [source-researcher](../roles/source-researcher.md) → [section-writer](../roles/section-writer.md) → [fidelity-verifier](../roles/fidelity-verifier.md) → [balance-reviewer](../roles/balance-reviewer.md). Each role is a focused prompt; the skill above is the workflow any agent can follow.

## Progressive disclosure

Load only the reference the current step needs:

| Step | Read |
| --- | --- |
| Scope questions, protecting originals, verification and report | [scope-and-protection.md](references/scope-and-protection.md) |
| Mapping, contradictions, template design | [mapping-and-template.md](references/mapping-and-template.md) |
| Moving text by script, extending honestly, blanks | [move-and-extend.md](references/move-and-extend.md) |

For workspace defaults on evidence, reviewability, and private data, see [workspace collaboration defaults](../workspace-collaboration-defaults.md).

Source: generalized from a reusable agent and skill kit supplied for integration; examples use synthetic values and no project-specific paths.
