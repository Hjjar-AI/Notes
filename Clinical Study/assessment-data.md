# Build and verify a study question bank

## Establish provenance and scope

Identify the edition, physical PDF pages, printed page numbers, chapters and source availability. Record a source identifier or public hash where appropriate. A manifest can preserve an original path and point to a retained copy. Verify the copy and record when the original is unavailable. Define whether the delivery is source-faithful, translated, edited for study, or a combination.

Inspect the importing app's schema before exporting. Learn required field types and limits, answer index conventions, question-to-case links and repeated-ID behavior. If the importer is unavailable, label the schema proposed. Keep raw extraction and edited values individually traceable.

## Recover complete assessment units

Use embedded PDF text when accurate and OCR when needed for scans. Read columns, tables, question/answer sections and page continuations in their physical context. Inspect the image for ambiguous negation, units, decimals, subscripts, inequality signs and answer letters. Check Arabic ligatures and reading order manually when the extraction is uncertain. Apply reviewed fixes through the actual extraction pipeline so regeneration preserves them.

For a question bank, retain each question, option ordering, answer key and explanation together. Maintain shared case/stem links. Verify that source numbering, printed counts, repeated appearances and answer sections reconcile. Record gaps or source contradictions explicitly. Convert matching or multiple-response items only using a documented mapping that preserves the intended assessment. Keep recalled/incomplete items visibly incomplete.

## Export, then verify the export

Use stable source IDs and deterministic output. A source text correction should preserve existing identities and relationships unless the adopter explicitly changes them. Keep review notes and source evidence outside the importer files. A synthetic record may look like this before mapping to an actual schema.

```json
{
  "source_id": "sample-chapter-02-q03",
  "pdf_page": 12,
  "printed_page": "8",
  "case_id": "sample-case-01",
  "source_answer_label": "B",
  "status": "source-checked"
}
```

When a consumer supports several export contracts, validate each version against its own schema. Freeze identity and ordering rules across reruns. Compare the set of source items, questions, and case links before and after serialization. An integrity report can include the source hash, covered pages, counts by item type, unresolved fields, and rejected records. Keep the importer payload and editorial receipt separate. The [earlier Quiz prompts](../Project%20References/Quiz/%D8%A7%D8%B3%D8%AA%D8%AE%D8%B1%D8%A7%D8%AC%20%D8%A7%D9%84%D8%A3%D8%B3%D8%A6%D9%84%D8%A9/README.md) are examples of two different delivery contracts.

Validate coverage, field constraints, encodings, answer indexes, repeated cases and stable IDs. Review a representative export/import round trip with synthetic data. Use the [source and translation guide](source-and-translation-review.md) for editorial decisions and clinical source checks.

Derived from Mukhtabir's [book extraction skill](../../IT%20Projects/Mukhtabir/backend/docs/reusable-skills/book-data-extraction/SKILL.md) and [assessment data reference](../../IT%20Projects/Mukhtabir/backend/docs/reusable-skills/book-data-extraction/references/assessment-data.md).
