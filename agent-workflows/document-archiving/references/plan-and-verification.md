# Plan and verification

Use this reference for the review plan file and the staged apply. The plan is the contract between classification and copying: nothing is applied that is not in an approved plan.

## Plan columns

Recommended columns:

```text
Original Path, Extraction Method, Proposed Folder, Proposed Filename, Full Target Path
```

Add columns only when they help review, such as a confidence or review-reason column for uncertain files. Keep the source-relative path exactly as discovered so each row can be traced back to the inventory.

Use UTF-8 with a BOM when the CSV will be opened in spreadsheet tools that may mishandle non-Latin text. Keep one row per source file, including files routed to the review area and files skipped as unsupported.

## Review summary

Before applying, summarize:

- Counts by destination folder, so an unexpected concentration is visible.
- Representative renames: a few before-and-after examples per category.
- Counts by extraction method, so the reviewer sees how much content reading was needed.
- Review-needed and unsupported entries with their reasons.

## Staged apply

1. Start with a dry run that writes the plan and changes nothing.
2. After the user authorizes application, copy each file to a temporary target name, verify the copy (size, and hash when practical), then atomically rename it into place.
3. Keep source files unless deletion was explicitly authorized. Before any removal, confirm every planned source has a matching verified destination and has not changed since planning.
4. Record partial failures per file. Make reruns idempotent: already-verified targets are skipped, not overwritten or duplicated.

## Close-out

Report copied, verified, removed, skipped, and review-needed counts. Rescan source roots while excluding the destination and disclose any unsupported formats that remain. Keep the plan file with the archive so the mapping from original to filed path stays auditable.
