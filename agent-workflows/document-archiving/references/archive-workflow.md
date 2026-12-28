# Archive workflow reference

Use this reference for a bulk filing task when the main skill needs orchestration detail. For taxonomy and naming, read [taxonomy-and-naming.md](taxonomy-and-naming.md). For per-format extraction and classification confidence, read [extraction-and-classification.md](extraction-and-classification.md). For the plan file and staged apply, read [plan-and-verification.md](plan-and-verification.md).

## Extraction order

Extract in this order, stopping as soon as classification is confident:

1. File path and filename.
2. File metadata such as dates and document properties.
3. A short local text excerpt from the document when classification remains uncertain.
4. OCR for scanned pages or image documents when needed.

Prefer bounded extraction: first pages, headings, tables, or a small number of representative cells. Do not extract entire archives merely because a parser can. Record which step produced the classification in the plan's extraction-method column so a reviewer can see how much reading each decision needed.

## Scope and exclusions

- List every source root explicitly, including whether nested folders are in scope.
- Exclude the output tree from classification so already-filed files are not reclassified.
- Exclude virtual environments, generated reports, caches, and active Office lock files (basenames beginning with `~$`) unless the user explicitly includes them.
- Treat shortcuts (`.lnk` and similar pointers) as pointers, not as the target document. Classify the target only if it is inside the approved roots.
- Do not follow symlinks or mounts that were not part of the requested scope.

## Copy and verification

- Check source size and modification time immediately before copying.
- Copy to a temporary target and rename only after the copy completes.
- Compare size and, when practical or before source deletion, SHA-256 hashes.
- Re-check the full plan before source deletion; skip any changed or missing source.
- Record partial failures and make reruns idempotent: a rerun must not create duplicate targets or overwrite verified copies.

## What this reference does not decide

This file covers order and verification. It does not define the folder hierarchy, the filename pattern, or the per-format extraction method. Those decisions live in the companion references so each can be loaded only when needed.
