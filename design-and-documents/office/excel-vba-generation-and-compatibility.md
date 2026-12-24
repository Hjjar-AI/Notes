---
title: Excel VBA - Generation, Compatibility, and Protection Errors
---

# Excel VBA - Generation, Compatibility, and Protection Errors

[Office index](README.md) · [VBA extraction reference](excel-vba-extraction-with-python.md)

## Workbook generation and native execution

An `.xlsx` workbook cannot retain VBA. An `.xlsm` container can carry a VBA project, but a generated workbook with sheets, buttons, or a macro-enabled extension does not prove executable macros were embedded. The ShiftReport source workflow generates the workbook and then imports the reviewed VBA modules in Excel; these are separate delivery steps. Renaming OOXML to `.xls` does not create the legacy binary format.

OOXML `.xlsx`/`.xlsm` files use ZIP packaging; an embedded `vbaProject.bin` is an OLE compound binary. Legacy `.xls` has a different container. Distinguish file-open encryption, sheet/workbook protection and VBA-editor project locking before choosing an extraction or repair tool. Read the older extraction guide with this container distinction in mind.

Keep generated sheet names, named ranges, table/column contracts, button callbacks and imported module names aligned. Store nonsecret configuration separately from per-machine credentials. A Python generator/source check does not establish that buttons, dialogs, printer settings, Telegram delivery, or macros work in Windows Excel. Record Excel version, Office bitness, Windows version and file format separately. Pointer-sized declarations and conditional VBA7/Win64 handling matter for native API calls; an old-PC requirement does not make every dependency compatible or supported.

## Password/Caps Lock messages during VBA

The recovered note reports a working backup restoring operation after a newer machine saved a workbook. That observation supports comparing the files; it does **not** establish a particular hash-corruption or byte-alignment cause. There is no preserved failing specimen or Office-version reproduction proving that diagnosis.

1. Preserve the failing file and last working backup before opening/resaving copies. Disable macros through Excel's supported security controls while inspecting an unfamiliar file; Shift-opening alone is not a general macro-security guarantee.
2. Record the exact error number/message, failing VBA line, workbook/sheet identity and action. A generic 1004 has many causes. No visible password input does not prove the password is hardcoded; it may come from configuration, a variable or another component.
3. If the failing call is `Unprotect`, check the actual target and case-sensitive password source privately. Use explicit workbook/sheet references instead of assuming the active sheet is correct. Named-argument syntax is `Password:=...`.
4. Compare working and failing copies on the same Excel version, using copies for every controlled save/reopen experiment. Compare protection settings, macro code and format; do not overwrite the only working backup. A backup working narrows the problem to the differing file/environment, without proving the code or password handling universally correct.
5. Restore an approved known-good copy when appropriate, preserving any newer data separately. Changing/removing protection requires a deliberate workflow change and review of matching Protect/Unprotect behavior.

Omitting the password argument does not bypass password protection: a protected worksheet can prompt, and a protected workbook can fail. Do not replace a password-bearing call with a bare call as a purported repair. Worksheet protection helps prevent edits; it is not encryption of confidential contents.

## References and provenance

[Microsoft Worksheet.Unprotect](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.unprotect), [worksheet protection](https://support.microsoft.com/en-us/excel/protect-a-worksheet), [XlsxWriter macro containers](https://xlsxwriter.readthedocs.io/working_with_macros.html). Source: ShiftReport Excel README/logic/setup/work records and the additional technical Joplin note. [Extraction coverage](../../library/guide-sources-and-checks.md#historical-project-extraction).
