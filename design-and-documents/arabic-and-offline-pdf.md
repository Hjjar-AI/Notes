# Produce offline HTML and Arabic PDFs

## Choose the deliverable and renderer

For a downloadable guide, use self-contained HTML when the reader needs search, screen reflow and printing. Use a fixed PDF when page geometry, repeated elements or print fidelity are required. Keep a source HTML/template when supplying both. Select a renderer with shaping, bidirectional layout and font embedding appropriate for the content. Use the [Arabic A5 style recipe](arabic-a5-pdf-style.md) for the existing booklet geometry, typography, palette, and Cairo/Pango, WeasyPrint and LibreOffice procedures.

Do not rely on a remote font or script for offline output. Package the right font license, verify shaping tables survive subsetting, embed or inline required resources, and check that the product opens without a network connection. The [offline HTML-to-PDF workflow](offline-html-to-pdf/SKILL.md) includes pagination notes, self-containment and font-subsetting helpers.

## Set script direction and preserve the content

Set the document language and base direction in the markup. Use direction-aware logical spacing. Isolate mixed Latin identifiers, numeric ranges and example URLs where appropriate. Check punctuation around parentheses, mixed Arabic/Latin strings, and line breaks across number/unit combinations. Preserve the original spelling, numbers and citations. [W3C direction guidance](https://www.w3.org/International/questions/qa-html-dir)

```html
<!doctype html>
<html lang="ar" dir="rtl">
  <meta charset="utf-8">
  <title>دليل المراجعة</title>
  <main>
    <h1>دليل المراجعة</h1>
    <p>النسخة <bdi dir="ltr">A5-02</bdi> جاهزة للطباعة.</p>
  </main>
</html>
```

## Choose a document style deliberately

The existing A5 booklet recipe uses compact running furniture and a first-page recap. The exported memory notes (below) describe a separate A4 exam-memo style using a teal accent, an optional cover, numbered headings, PDF bookmarks and a page-linked table of contents. In an A4 renderer with page-counter support, test table-of-contents links and page numbers after the last layout change. Prefer one table per concept, verify repeated headers on continuation pages, and protect short rows from splitting where the engine supports it. Inspect mirrored punctuation in numbered Arabic lists and use a format with predictable direction.

## Measure the laid-out page and inspect the output

For A5 print, establish page size, running header/footer and writing area. Let cards split at reviewed boundaries when they exceed a page. Keep headings with the first lines that follow and test table/header repetition in the intended renderer. An attractive first page leaves continuation pages, long paragraphs and empty records to verify.

Check page geometry and count with `pdfinfo`, embedded fonts with `pdffonts`, and searchable/copyable text with `pdftotext`. Rasterize selected pages to inspect connected glyphs, order of mixed-script strings, clipping, line/page breaks and footer clearance. Inspect at least the first, last and densest pages and representative mixed-script content. Record whether a human checked physical print or assistive reading separately.

Additional source material comes from the memory export notes below and [Clinic PDF verification](../../IT%20Projects/Clinic/backend/docs/verification.md). These checks describe acceptance criteria and depend on the actual exported files.

<a id="source-arabic-pdf-layout-and-immutable-exports"></a>

<a id="source-arabic-pdf-layout-and-immutable-exports--arabic-pdfs---layout-fonts-and-immutable-exports"></a>

## Arabic PDFs - Layout, Fonts, and Immutable Exports

[Programming index](../software-design/README.md)

Reusable lessons from WeasyPrint, Android canvas, ReportLab, browser printing and Excel export. Rendering engines differ; matching fields and nominal dimensions do not guarantee identical glyph shaping, pagination or active links.

<a id="source-arabic-pdf-layout-and-immutable-exports--keep-logical-content-and-rendering-separate"></a>

### Keep logical content and rendering separate

Store logical Unicode and retain full source text, line boundaries, explicit absence and numeric precision. Arabic shaping/bidi presentation must not become the saved source or clipboard payload. Isolate Latin doses, IDs and mixed-script values where appropriate; display formatting must not change protocol data.

Embed the required Arabic font faces and retain their license. The source applications use different contracts: Cairo/Inter together, Noto Sans Arabic, or Tajawal Regular/Bold with OFL. Preserve the renderer's actual font search path when shipping only compiled frontend assets or a frozen desktop bundle. A font present in the developer checkout may be absent on the server/recipient machine.

Missing glyphs, shaping, word joining, extraction order, caret/selection and search are distinct problems. A nonblank raster or embedded-font object does not prove every Arabic glyph is correct. Type3 fonts in a browser-generated PDF are not automatically evidence of missing embedding.

<a id="source-arabic-pdf-layout-and-immutable-exports--native-dependencies-and-paths"></a>

### Native dependencies and paths

WeasyPrint needs its supported native stack for the chosen version/OS, not just a Python wheel. MIME checking may also need native libmagic and a `magic.mgc` database. On Windows match Python/native bitness and keep registered DLL-directory handles alive; service environments can differ from interactive PATH. Explicit MIME detectors may need thread-local ownership.

The Clinic source uses MSYS2 UCRT64 Pango/file packages, `WEASYPRINT_DLL_DIRECTORIES` and an application-specific DLL-path loader, plus `LIBMAGIC_DATABASE`. Its PDF font-directory override is an application setting, not a universal WeasyPrint variable. Read the installed-version [WeasyPrint setup documentation](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html).

For packaged apps distinguish source/module path, temporary one-file resource extraction, executable directory, chosen config directory, process working directory and user-data directory. Runtime records and private config must not be written into bundled resources or the distribution folder.

<a id="source-arabic-pdf-layout-and-immutable-exports--exact-issued-bytes-versus-working-copies"></a>

### Exact issued bytes versus working copies

An approved/signed document should retain its immutable snapshot, normalized options, actor/revision, issue-time facts, exact bytes and checksum. Reprint/download should reopen those bytes under **current** access checks, not rerender the latest live model or create another issuance.

A working draft is separate and visibly labelled. Later unsigned amendments must not rewrite old signed facts or make old approvals disappear. Preserve sign-time content independently of explicit issue-time details. Preview tokens can bind actor, resource revisions, selected paper/options and intended content; a stale preview must be refreshed rather than silently accepted.

Save/Share/Send can be bound to the exact opened artifact. Regeneration invalidates that opening/approval. If a network send is confirmed and local saving fails, retain confirmed delivery and report the local failure separately; do not offer a send retry as though delivery failed. Readable external PDF viewers may still copy/share the file: workflow gating is not document copy protection.

Keep private previews in memory or owned temporary storage, revoke object URLs on replacement/navigation/session change, reject late responses, and clean owned files best-effort. Crashes/open viewers can leave readable files; do not promise perfect cleanup.

<a id="source-arabic-pdf-layout-and-immutable-exports--pagination-and-paper-geometry"></a>

### Pagination and paper geometry

Use physical units intentionally and retain complete tails, repeated identification, headings, totals and page/total numbering. Long text must flow or explicitly reject unrepresentable content rather than silently truncate, clip, ellipsize, or shrink away important content. Avoid fixed-height containers for arbitrary narratives. Keep empty/zero/false/unknown distinct.

For preprinted forms, screen reference artwork need not enter the output. Calibrate on a synthetic sheet with a physical ruler and alignment crosses, choose actual paper dimensions, and print at 100%/actual size. Positive right/down offsets are physical directions, independent of RTL. PDF millimetre geometry alone does not verify printer feed or native print dialogs.

A source A5 card layout uses approximately 420×595pt; 4/12/8mm side/top/bottom margins; 11.5/12/15pt body/section/name; 5/4/2pt spacing; an RTL three-column index filling down then left. Whole-page destinations preserve headings. These are retained design examples, not recommended defaults for every renderer.

Its treatment optimization uses two RTL columns for four or more source lines only if narrower wrapping actually reduces height; an 8pt gutter, source-line/paragraph boundaries, right-then-left page reading order, continuation titles, and full remaining content are required. Compare measured pagination before drawing. Other engines use different geometry: do not impose Android/ReportLab margins on Excel or assume pixel parity.

A source names-only A4 layout uses three 56.7mm tables per row, continuous numbering, independent/empty/unassigned groups and repeated legends. Optional highlighting derives from an explicitly stored business date, not an inferred edit stamp or a changed export timestamp. Such fields and styling remain product decisions.

<a id="source-arabic-pdf-layout-and-immutable-exports--links-and-two-pass-rendering"></a>

### Links and two-pass rendering

Generate index/patient/Previous/Next destinations from stable logical IDs and verify every target, including continuation pages and page-top headings. The archived source diagnosis found WeasyPrint 70 omitted forward-link annotations when the anchor was a direct flex item, although destinations and return links existed. Wrapping that anchor in an inline span and moving row-spacing behavior to the wrapper restored the annotations in its 66/70 diagnostic outputs without changing destination IDs or Android transfer logic. Confirm current renderer behavior rather than assuming all cross-reference failures have the same cause.

Review object/link inventory and the actual output in intended viewers: first/last pages, whole text tails, Arabic joining, search/copy/selection, index/return links, headers/footers, page order, DEMO/DRAFT labels on every page, and printed output. Compare matching input/options/fonts/revisions across clients before claiming parity.

<a id="source-arabic-pdf-layout-and-immutable-exports--exports-and-safety-limits"></a>

### Exports and safety limits

Apply question/page/total-image-byte limits and split oversized synchronous exports. Keep structured titles/front matter in POST bodies rather than large/private query strings. CSV/XLSX have different text-cell/formula protections; an editing export is not a lossless state backup. See [data imports](../operations/data-and-reliability/data-imports-and-editorial-provenance.md).

A generator can produce `.xlsm` OOXML without embedding or compiling any VBA. `.xlsx` cannot retain macros, and renaming OOXML to `.xls` does not create BIFF. Excel/COM/VBA/PDF behavior needs its native environment. [Source map and evidence limits](../library/guide-sources-and-checks.md#historical-project-extraction).

<!-- Original source metadata
---
title: Arabic PDFs - Layout, Fonts, and Immutable Exports
---
-->

## Arabic RTL exam-memo design system (WeasyPrint)

Carried over from notes exported on 30 November 2026.

- build Arabic documents as HTML to PDF with WeasyPrint, A4, html dir=rtl, text-align right; font IBM Plex Sans Arabic (Arabic + Latin subsets, weights 400/600/700, converted from fontsource woff2 to TTF), font stack PlexArabic, PlexLatin, DejaVu Sans
- palette: teal #0f766e primary (h2 = filled teal banner, white text, 6px radius; h3 = teal text with a right border bar), table header cells #ccfbf1 with #5eead4 border, grid lines #cbd5e1, zebra rows #f8fafc, body text #111827/#0f172a, muted grey #6b7280, callouts/blockquotes #fef9c3 with #ca8a04 right border
- cover page: outlined teal pill badge on top, 30pt bold navy title, short teal rule, teal subtitle, credits line, small grey LTR reference list; no flexbox (it breaks RTL centering), use block layout and an inline-block rule
- auto-generated table of contents with dotted leaders and target-counter page numbers (h2 bold, h3 indented), PDF bookmarks, h2 numbered by CSS counter as "N – title", small grey running header, centered page number footer
- tables are full width RTL, first column at the right and bold, 9.6pt, rows never split across pages, header row repeats; write them as Markdown pipe tables; one table per concept; add a yellow "قل في الامتحان" callout at the end of clinical sections
- bidi rules: never write "1)" or "أ)" (parentheses mirror), use "1." or "أ –"; avoid headings that start with English terms mixed with Arabic; keep English drug names inline; arrows ← are fine in RTL
- check pages visually (render to PNG and view) before delivering; never send the file until the user asks
- asked for the notes PDF to be RTL-aware in direction and alignment, "advanced beautified", with a clickable index
