# Contributor CSV preflight

[Tools](../README.md) · [Import design and provenance](../../operations/data-and-reliability/data-imports-and-editorial-provenance.md)

Use the [CSV checker](check-csv.py), [sample column contract](columns.example.json) and [synthetic contributor file](contributions.example.csv) to give contributors early feedback. From the Notes root, run:

```sh
python3 tools/data-import/check-csv.py tools/data-import/contributions.example.csv \
  --schema tools/data-import/columns.example.json
```

Copy the contract and sample into the adopting project and revise both together. Columns are case-sensitive after trimming surrounding whitespace and applying Unicode NFC normalization. Set `required` for a mandatory column with nonblank values. Use `choices` for case-sensitive allowed values after trimming. Other declared columns can be absent or blank. Every populated record must have the header's width. Headers can appear in any order. The input is comma-separated UTF-8 with an optional BOM and standard quoted fields, including multiline cells. The Python CSV parser's field-length limit also applies.

The defaults are 2,000,000 bytes and 1,000 records. Override them with `--max-bytes` and `--max-records` to match your importer. Empty physical lines outside quoted cells are skipped. Diagnostics identify the record, ending physical line and column without printing cell contents. Exit 0 means the configured checks passed, 1 means row errors, and 2 means invalid input, structure or configuration.

Keep conditional requirements, duplicate decisions, date and time-zone rules, and permission checks in the importer. When reporting a possible duplicate, show the fields that help a human resolve it and preserve both rows pending that decision. For spreadsheet input, review the actual worksheet and its hidden-row policy. Keep identifiers as text, and show formulas with missing cached values in the review list. Any CSV intended to be opened in a spreadsheet needs the export format's formula-handling policy before delivery.

Source metadata — distilled from a source-only review of the Munassiq contributor templates and Muarrif workbook preflight. The CLI and examples were exercised with synthetic CSV files.
