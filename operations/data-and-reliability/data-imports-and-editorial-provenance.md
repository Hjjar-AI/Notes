---
title: Data Imports - Identity, Review, and Editorial Provenance
---

# Data Imports - Identity, Review, and Editorial Provenance

[Backend index](../../backend/README.md)

Distinguish editing exports, import packages, full portable state and operational backups. Their schemas, permissions, replacement behavior and information loss differ. Re-uploading an existing UUID may skip it rather than update it; verify the actual importer before promising a correction reaches the running app.

## Preserve identity and meaning

Keep stable UUIDs and relationship identities independent of display order, row sequence, names and filenames. Preserve full tag values using arrays/JSON when commas are valid content. Do not compare answer indexes across reordered choices without mapping the actual options. Store source document, printed page, source question identifier and translation/review provenance separately from inferred organizational fields.

Omission, explicit clearing and fill-missing semantics differ. Some imports add missing translations while retaining existing local ones; a normal revisioned edit may be the only supported clearing surface. Exported revisions must not lower a locally locked revision. Retain immutable assessed/signed snapshots instead of substituting current live text into historical records.

For approximate ages, record year precision/unknown explicitly rather than inventing a full birth date. Preserve account/doctor IDs as strings where required, negative identifiers, leading zeros and long integers. Normalize for search/matching without silently changing authoritative identity.

## Parse safely and bind review

Enforce file and total expanded-byte limits, accepted formats/encoding, bounded rows/options/text/images and required references before applying changes. Validate image structure and re-encode/strip metadata where appropriate; basic PDF parse/type checking is not a malware scan. Random private filenames and permission-checked downloads are separate from format validation.

CSV UTF-8 BOM policy is importer-specific; quote multiline fields and delimiters correctly. Use explicit column maps. Protect spreadsheet text cells and metadata sheets against formula injection. An `.xls` extension does not establish legacy BIFF, nor does a ZIP/OOXML structure establish safe VBA.

Use an [offline CSV preflight](../../tools/data-import/README.md) to check data shape before opening an application. For an update spreadsheet, distinguish blank or unmapped cells, explicit clears, and numeric zero. Preview proposed creates and updates against stable record IDs, recheck those matches at commit, and keep ambiguous external IDs in the review list until someone resolves them. Use the same value contract across CSV and workbook templates, with one synthetic example for each row type.

A replacement preview should bind file digest, map/options, selected scope, actor and relevant current content/revisions. Reject stale/empty/invalid replacements rather than accidentally retiring entire lists. Explain access broadening and deletion scope before confirmation. Import permissions, replacement passwords, byte limits and throttles remain independent safeguards.

Neutralize formulas in exports meant for reading in a spreadsheet, but keep raw text in import templates, retry files and backups so a round trip does not alter values.

Loosen matching for Arabic search only: ignore diacritics and tatweel, fold hamza forms and ta marbuta, and ignore a standalone ء. Do not reuse that folding for uniqueness or identity rules, where distinct names could collide. *From project documents supplied on 23 December 2026; not re-tested here.*

## Partial imports and temporary limits

Track confirmed successes, rejected rows/files, unattempted items and unknown responses separately. Keep the queue/drafts across tab or route changes as the product permits. Do not resend a confirmed success because a later stage failed.

A temporary privileged throttle bypass should reauthenticate, bind current account/session, expire server-side, preserve ordinary quota history and leave format/ownership/size/replacement protections intact. Wrong-password throttling and audit must remain. Recover a lost unlock response through supported status reads rather than replaying password POSTs automatically. Never store the entered password in a grant or client draft.

Rate windows are product policy; the source's ten-minute bypass and ten imports/hour are examples, not universal limits.

## Bilingual source review

Keep the source language alongside reviewed translations where the format supports it. Validate choice count/order and matching answer positions in every language, normalized locale uniqueness, independent title/stem fallback and field-size bounds. Structural validity does not establish translation quality or source correctness.

Distinguish original source text, editorial override, imported artifact, cache, automated candidate and human-reviewed match. Re-export from the reviewed current inputs; an older translation script/cache can overwrite later corrections. Counts of cache entries do not measure unreviewed content.

When source text or keys conflict, retain a visible uncertainty note and source evidence. Do not invent a replacement key, number, diagnosis or newer claim to make a package look complete. A user's transcription is evidence of that transcription, not direct inspection of the original scan. Technical extraction here does not provide medical review.

## Duplicate analysis

Search all actual workbook rows, not only a stale filter range. Use Arabic/English normalization and word/option similarity to shortlist candidates, then compare complete context, question intent and option sets. Sharing a case/topic is not automatically a duplicate question; paraphrase can hide real duplication even when exact normalized text never matches.

Label automated candidates separately from reviewed matches, record source row/IDs/page/classification/rationale, and disclose a lower-bound search result rather than claiming exhaustive semantic detection. A similarity score is not permission to merge or delete. Retain distinct identities and originals until an explicit content decision authorizes changes.

## Provenance and licensing

For external lookup seeds, keep stable upstream IDs, retrieval date, source hashes/counts, inclusion/exclusion rules, missing-language fallback and required attribution. Same-named places are not necessarily one location; a country/name uniqueness rule can discard real distinct entries. Place centroids are not a user's GPS or a business's actual entrance.

Preserve manually corrected IDs/names/active flags on repeat seed loads. A prepared JSON seed does not establish database import or source completeness, and a selected country extract is not a claim that every real place is present/up to date. Map tiles and location datasets can have different attribution/provider policies.

## Evidence

Local JSON/CSV parity, UUID/length/count checks and a fully reviewed editorial set do not establish running-app import, bilingual display, semantic completeness or clinical correctness. Keep artifact/field coverage distinct from runtime acceptance. [Source map](../../library/guide-sources-and-checks.md#historical-project-extraction).
