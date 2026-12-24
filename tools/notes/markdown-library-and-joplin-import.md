---
title: Library Guide - Organization and Joplin
---

# Library Guide - Organization and Joplin

[Library index](../../README.md)

## Where things belong

| Material | Location |
| --- | --- |
| Reusable technical explanation or procedure | Its topic folder, such as `Git`, `Systems`, or `Programming` |
| Ready-to-copy utility or script | `Scripts`, grouped by purpose |
| Reusable AI instruction | `أوامر للذكاء`, grouped by task |
| Project backlog, decisions, schemas, or extraction contract | `مشاريع`, under the project |
| Short mixed references | `Quick References.md`; promote a growing topic to its own note |
| Unanswered research question | `learning/README.md` (open questions) |
| Previous wording and editorial records | `.notes-organization`; exclude from normal browsing/import |

Preserve Arabic content in Arabic. Use descriptive titles without “ultimate”, “complete”, or similar filler. Keep hardware, operating system, framework, and version constraints when they affect the instructions. Distinguish practical guides, saved references, historical transcripts, and project plans.

## Keep notes focused

- Give a reusable procedure one primary home and link to it from related notes.
- Split a long note when readers need independent tasks; merge genuine duplication only after preserving unique details.
- Keep prerequisites, the intended result, necessary steps, verification, and recovery where relevant. Trim repeated introductions and obsolete copy-paste sequences.
- Use placeholder credentials and paths. Mark historical observations as historical; record what was actually checked separately from intended behavior.
- Keep code examples intact during title/layout edits. Technical revisions need source review and validation appropriate to their impact.

The Git guides received a technical editorial revision in this pass, including reusable material from the incoming local Git guide. Its ShiftReport-specific content remains a separate, explicitly historical project reference. The later [project-document extraction](../../library/guide-sources-and-checks.md#historical-project-extraction) adds focused Android, accounts, UI, backend operations, deployment, document and desktop guides. Earlier references retain their own historical limitations; this is not a comprehensive runtime review of the library. Migration and test-related reference notes were left untouched under the working rules.

## Links and Joplin

Local navigation uses relative, URL-encoded Markdown paths. When moving a note, update links relative to both its old and new locations. Joplin `:/NOTE_ID` links depend on the destination note existing in that Joplin database; do not invent IDs or infer them from filenames.

Joplin supports importing a Markdown directory and preserving its folder hierarchy as notebooks and subnotebooks. Use **File → Import → MD - Markdown (directory)** for a directory import. [Joplin import documentation](https://joplinapp.org/help/apps/import_export/).

These changes affect the Markdown folder. They do not rename or update existing notes inside your live Joplin database. Before importing, preserve a Joplin backup and use a staging copy containing only the notes you want: exclude `.notes-organization` and other hidden workspace folders. Do not rely on the importer to skip recovery copies. Check representative titles, Arabic text, links, and code blocks in a separate notebook before replacing an existing collection. Metadata and relative-link handling in the chosen importer have not been exercised here.

## Recovery and edit history

The local [recovery index](../../library/guide-sources-and-checks.md#technology-export-source-limits) explains originals and the rename map. [Completed work and verification limits](../../library/guide-sources-and-checks.md#technology-export-source-limits) are separate from [remaining work](../../library/guide-sources-and-checks.md#technology-export-source-limits). Original timestamps remain historical metadata; the log dates this editorial pass.
