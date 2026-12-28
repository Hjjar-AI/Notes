---
name: document-archiving
description: Inventory and organize document collections using path, filename, metadata, and selective local text extraction. Use for bulk document classification, filing in any language, and review plans. Do not use for general media sorting, code organization, or single-file renaming.
---

# Document Archiving

Produce a useful, reviewable archive while preserving the meaning and provenance of every file. The workflow is folder-agnostic: it works for personal, research, business, administrative, or mixed collections, in any language, without assuming a particular folder layout or domain vocabulary.

## When to use

- A mixed folder or several source roots need a predictable filing system.
- Files need consistent names, a controlled taxonomy, or a review plan before anything moves.
- Classification needs filename and path clues first, with bounded local extraction only where those clues are weak.

## When not to use

- Sorting photos, video, audio, or other media by content rather than by document function.
- Organizing source code, build outputs, or a repository's own structure.
- Renaming one file, or answering a question about one document's contents.

## Inputs to confirm first

Confirm before inventorying: all source roots and whether nested folders are included; supported formats; the output location; the naming language; and whether the task is copy, move, or copy-then-remove. Exclude the output tree, virtual environments, generated reports, and active Office lock files from classification unless the user explicitly includes them.

## Workflow

1. **Discover scope.** Record the roots, exclusions, output location, and copy/move decision. See [archive-workflow.md](references/archive-workflow.md).
2. **Inventory.** Count files by extension and source root. Identify unreadable formats, broken files, shortcuts, and likely duplicates. Preserve each source's relative path in the plan.
3. **Infer a taxonomy.** Sample varied paths and a small content excerpt from files whose names and folders are weak clues. Build a practical hierarchy around the collection's actual functions. See [taxonomy-and-naming.md](references/taxonomy-and-naming.md).
4. **Classify conservatively.** Pass both the original relative path and a short text excerpt when content is needed. Prefer the path and filename when already descriptive. Use local parsers for office documents and OCR for scanned PDFs or images only when necessary. Mark genuinely uncertain files for review rather than inventing a subject. See [extraction-and-classification.md](references/extraction-and-classification.md).
5. **Name consistently.** Use the requested language and a stable pattern such as `YYYY-MM-DD_Source_Subject_DocumentType.ext`. Include a date only when it is supported by evidence. See [taxonomy-and-naming.md](references/taxonomy-and-naming.md).
6. **Resolve collisions.** Keep files in their proper category. If two files map to the same target, append `_1`, `_2`, and so on. Do not discard a file based only on matching names or sizes.
7. **Create a review plan.** Write a UTF-8 CSV with a BOM when spreadsheet compatibility with non-Latin text is needed. Include original path, extraction method, proposed folder, proposed filename, and full target path. Summarize counts by destination and show representative renames. See [plan-and-verification.md](references/plan-and-verification.md).
8. **Apply in stages.** Start with a dry run. After the user authorizes application, copy to a temporary target name, verify the copy, and atomically rename it into place. Keep source files unless deletion was explicitly authorized. See [plan-and-verification.md](references/plan-and-verification.md).
9. **Close out.** Report copied, verified, removed, skipped, and review-needed counts. Rescan source roots while excluding the destination and disclose any unsupported formats that remain.

## Decision rules

- Keep personal, medical, financial, and client data local unless the user explicitly approves a suitable external service.
- Use a separate review area only for material that truly cannot be read or classified; explain the reason in the plan.
- Keep folder names short, professional, and stable. Use the same terms for the same function across the collection.
- Preserve original extensions unless conversion is explicitly requested.
- Keep classification separate from duplicate detection. Duplicate bytes may be reported, but never deleted without explicit instruction.
- A skill describes a plan; it cannot grant future permission to delete, publish, or transmit data. Check authorization at execution time.

## Progressive disclosure

Load only the reference the current step needs:

| Step | Read |
| --- | --- |
| Scope, extraction order, copy and verification | [archive-workflow.md](references/archive-workflow.md) |
| Taxonomy, naming patterns, date evidence, collisions | [taxonomy-and-naming.md](references/taxonomy-and-naming.md) |
| Per-format extraction, OCR, confidence, review queue | [extraction-and-classification.md](references/extraction-and-classification.md) |
| Plan CSV schema, staged apply, hashes, resume, close-out | [plan-and-verification.md](references/plan-and-verification.md) |

For a focused role prompt that plans and executes this workflow, see [document-archivist](../roles/document-archivist.md). For workspace defaults on evidence, reviewability, and private data, see [workspace collaboration defaults](../workspace-collaboration-defaults.md).

Source: generalized from a reusable agent and skill kit supplied for integration; examples use synthetic values and no project-specific paths.
