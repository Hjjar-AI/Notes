# Taxonomy and naming

Use this reference when inferring the folder hierarchy and the filename pattern for a document collection. It is domain-agnostic: the same method applies to personal, research, business, administrative, or mixed collections.

## Inferring a taxonomy

1. Sample varied paths across the collection, not just the first folder. Note the functions, subjects, and document types that actually occur.
2. For files whose names and folders are weak clues, read a small excerpt (see [extraction-and-classification.md](extraction-and-classification.md)) and note what function the document serves.
3. Build a small number of top-level categories around those functions. Add a second level only where it makes retrieval materially easier. Add a third level only for a large, genuinely subdivided category.
4. Keep folder depth controlled. Avoid one folder per client, person, or project unless that is a real retrieval need the user confirms.
5. Use the same terms for the same function everywhere. Prefer short, professional, stable names over descriptive sentences.
6. Keep a generic review folder as a last resort for files that cannot be read or classified, and explain the reason for each entry in the plan.

A taxonomy that fits one collection may not fit another. Do not copy folder names from an example or a previous collection without checking them against the current sample.

## Naming patterns

Use the user's requested language and a stable shape. The full form is:

```text
YYYY-MM-DD_Source_Subject_DocumentType.ext
```

Each slot is optional except subject or a descriptive core, and each slot must come from evidence:

| Slot | Meaning | Evidence |
| --- | --- | --- |
| `YYYY-MM-DD` | Document date | Path, filename, metadata, or document content |
| `Source` | Issuing body, author, or origin | Explicit in the document or its path |
| `Subject` | What the document is about | Filename, headings, or excerpt |
| `DocumentType` | Contract, invoice, report, letter, and so on | Document form or explicit label |

When a collection has no authority or no reliable date, drop those slots rather than filling them with guesses. For example, a personal collection might use `YYYY-MM-DD_Subject_DocumentType.ext`, and an undated collection might use `Subject_DocumentType.ext`. Keep proper names and standard codes when they aid retrieval.

Normalize whitespace and filesystem-reserved characters. Avoid generic replacement labels when the original name provides a valid subject. Preserve original extensions unless conversion is explicitly requested.

## Date evidence

- Include a date only when it is supported by the path, filename, metadata, or document content.
- Never infer a precise day from a year alone unless the user explicitly accepts that convention. A year-only date may be recorded as `YYYY` or omitted, with the limitation noted in the plan.
- When two dates conflict (for example, filename versus metadata), prefer the date stated in the document content, then metadata, then filename, and record the choice in the plan.
- Keep the date format consistent across the collection so sorting by name matches chronological order.

## Collisions and stability

- If two files map to the same target, keep both in their proper category and append `_1`, `_2`, and so on to the later file's name. Never overwrite a target.
- Do not discard a file based only on matching names or sizes. Duplicate detection is a separate report; deletion needs explicit instruction.
- Once a plan is approved, keep names stable across reruns. A rerun must produce the same targets for unchanged sources so it stays idempotent.
