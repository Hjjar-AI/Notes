---
name: arabic-a5-pdf
description: Create or revise Arabic A5 review PDFs using the cream, teal, and navy style of the neurology review, with connected Arabic typography, correct bidirectional text, measured pagination, and PDF quality checks. Use for this document style and close variants.
---

# Arabic A5 review PDF: design and compilation

Use this file as a self-contained design skill and PDF tools guide. It captures the style of **«خلاصة الأمراض العصبية للأطباء النفسيين في دقائق»**. The subject and title may change; preserve the user's wording and requested scope. These are project defaults, not requirements for unrelated documents.

## Design intent

Make a compact booklet that is calm, readable, and easy to scan. Give the reader a useful first-page recap, descriptive section titles, short clinical patterns, and a few shaded conclusions. Spend space on meaning, not decoration. Do not add a decorative cover that delays the review.

When editing, preserve the accepted title, Arabic terminology, citations, and content hierarchy. A layout change must not silently remove clinical qualifications, alter doses, or turn uncertain evidence into a firm recommendation. Content research is a separate task; this skill does not require a new literature search for typography changes.

## Page geometry

| Element | Default |
|---|---|
| Paper | A5 portrait, **148 × 210 mm** |
| PDF coordinates | **419.528 × 595.276 pt**; 72 pt = 1 inch |
| Left/right content inset | 31 pt, approximately 10.9 mm |
| Text width | 357.528 pt |
| Top of running header | 22 pt |
| Body bottom limit | 549 pt |
| Footer separator | y = 557 pt; 0.6 pt stroke |
| Footer text top | Approximately 563–566 pt |
| Right decorative stripe | 11 pt wide; outside the text area |

Use fixed page geometry for this booklet. Measure content after shaping and wrapping; never estimate fit from character or word counts. Leave clearance above the footer. Allow an additional page when necessary rather than forcing a page count.

## Palette

| Role | Hex | Use |
|---|---|---|
| Warm cream | `#FAF9F4` | Page background |
| Dark navy | `#1F3040` | Body and page titles |
| Deep teal | `#056366` | Subheadings, links, stripe, emphasis |
| Muted grey | `#637075` | Subtitles, running furniture |
| Pale mint | `#E6F0EC` | Summary cards |
| Muted gold | `#B58238` | Small decorative accent only |
| Separator | `#C9CFC4` | Footer rule |

The original renderer used normalized RGB values close to these colors; small rounding differences are acceptable. Use navy for continuous reading. Avoid large areas of saturated color, gradients, shadows, and low-contrast grey body text.

Decorations are optional: one solid stripe on the right and a pale gold circle, partly outside the upper-left corner, are sufficient. Keep the circle away from readable text. For duplex binding, adapt inner margins and decoration to the binding edge instead of assuming every page has the same spine.

## Typography

Prefer **IBM Plex Sans Arabic**, with regular body text and semibold headings. Fall back to **Noto Sans Arabic**. **Noto Naskh Arabic** is an acceptable alternative, but its metrics differ: repaginate and inspect the result. Verify font availability and embedding instead of assuming a family name resolves correctly.

| Text role | Default size |
|---|---|
| Main document title | 18 pt; wrap naturally if necessary |
| Section/page title | 22 pt; 17–19 pt for a long title |
| Running header | 8.3 pt semibold |
| Page subtitle | 9.2 pt |
| Subheading | 12 pt semibold |
| Body | 10.7 pt regular |
| Shaded conclusion | 10.5 pt semibold |
| Bibliography | 8.1–8.5 pt |
| Footer | 7.5–9 pt |

Body text should stay at least 10 pt at A5. Use smaller sizes only for secondary references and furniture. Never make clinical qualifications into tiny footnotes just to fit a page.

For the Pango renderer, use approximately 2.2 pt extra interline spacing, 5 pt after body paragraphs, and 3 pt after subheadings. Treat these as starting values: the font's native ascent and descent already contribute to line height. Do not apply a second full line-height multiplier on top without measuring it.

Use weight and whitespace for hierarchy. Avoid excessive bold, underlining, full justification, artificial Arabic stretching, and letter spacing in Arabic. Keep a heading with at least two lines of its following paragraph.

## Arabic, English, and numbers

- Store normal UTF-8 Arabic in logical order. Use a shaping engine such as Pango/HarfBuzz; right alignment alone does not connect letters correctly.
- Set Arabic paragraphs to RTL and align them right. Keep Latin names, acronyms, identifiers, and URLs internally LTR.
- Never reverse strings manually or combine pre-shaped Arabic presentation forms with a renderer that already shapes text.
- In HTML, use `lang="ar" dir="rtl"` on the document and `<bdi dir="ltr">…</bdi>` around mixed Latin fragments. In Pango plain text, isolate Latin fragments with U+2066 LEFT-TO-RIGHT ISOLATE and U+2069 POP DIRECTIONAL ISOLATE when needed.
- Choose one numeral convention for prose. Preserve exact Latin digits in PMID, DOI, URLs, and other machine identifiers. Inspect decimal separators, ranges, units, parentheses, and clinical symbols visually.
- Format the footer as **«٤ من ١٥»** or **«4 من 15»**. Avoid a bare slash that can visually reverse the intended page order.
- Make reference names clickable while keeping displayed URLs out of the reading flow. Give PMID records their own readable identifier.
- Check mixed examples explicitly: `NMDA`, `NMS`, `EEG`, `MRI`, `B12`, `anti-dsDNA`, `P24`, and `PMID 37436735`.

Use plain, understandable Arabic. For example, explain fluctuating symptoms as **«قد تتحسّن الأعراض وتسوء خلال اليوم»** rather than relying on **«تذبذب»** alone. Prefer a precise short explanation when a specialist term is ambiguous. Keep important English acronyms alongside their first Arabic expansion.

## Content blocks and pagination

Use a small set of reusable blocks:

1. Running header: short series name and document purpose.
2. Page title and one restrained subtitle.
3. Topic blocks: semibold teal heading followed by a short navy paragraph.
4. Summary card: pale mint, 8 pt corner radius, approximately 10–12 pt padding, and a 3 pt teal accent on the right.
5. Footer: separator, short label, and page number.

Prefer short stacked topic blocks to wide tables on A5. Use a table only when a true comparison becomes easier to read. Do not split a short summary card or strand a heading at the bottom of a page. Long sections may span pages; do not keep an entire long section together and create large empty gaps.

On overflow, first remove repetition and shorten editorial phrasing while preserving meaning. Then redistribute blocks, adjust paragraph gaps modestly, or add a page. Reduce an unusually long title before reducing body type. Do not stretch or vertically squash the page, clip content, or ignore an overflow assertion.

Keep references adjacent to the claims where practical. A bibliography alone must not imply that every sentence was independently verified. Clearly distinguish the review text from research notes and references. When revisions add pages, regenerate all footer totals, page-count statements, and internal page references.

## PDF tools: inspect before selecting a compiler

Use the tools already available. Do not repeatedly attempt package downloads in an offline environment. A missing Python package does not prove that the native library is missing.

```bash
command -v python3
command -v weasyprint
command -v libreoffice
command -v pdfinfo
command -v pdftotext
command -v pdftoppm
command -v pdffonts
fc-match 'IBM Plex Sans Arabic'
fc-match 'Noto Sans Arabic'
python3 -c "import importlib.util; print({m: bool(importlib.util.find_spec(m)) for m in ('cairo', 'gi', 'weasyprint')})"
```

For an existing PDF, inspect it with `pdfinfo`, then extract using `pdftotext -layout input.pdf extracted.txt`. Extraction is for content review; it is not proof of correct visual RTL. If extraction is empty, inspect page images before choosing an OCR workflow.

## Compiler A: Cairo + Pango for precise reproduction

This booklet was generated with Cairo PDF surfaces and Pango text layout. Cairo handles shapes and PDF output; Pango handles Arabic shaping, bidi, wrapping, and measurement. Do not use Cairo's simple `show_text()` for Arabic paragraphs.

Prefer supported PyGObject/Pycairo interoperability. Check the bridge with `gi.require_foreign('cairo')`; importing both `gi` and `cairo` is not sufficient. Missing `gi._gi_cairo` or “could not find foreign type Context” means the interoperability bridge is unavailable, not that Arabic text is unsupported. Use another compiler, or install the matching bridge in an authorized environment. Do not recover native pointers through CPython object-memory offsets; those depend on implementation details and are not a portable compilation method.

The following is a **minimal text-layout building block**, not a complete document renderer. Add page furniture and cards using the design rules above. A Cairo PDF context uses points here, with no scale transformation.

```python
import cairo
import gi

gi.require_foreign('cairo')
gi.require_version('Pango', '1.0')
gi.require_version('PangoCairo', '1.0')
from gi.repository import Pango, PangoCairo

PAGE_W, PAGE_H = 148 / 25.4 * 72, 210 / 25.4 * 72
MARGIN = 31
BODY_BOTTOM = 549

def make_layout(ctx, text, width, size=10.7, bold=False):
    block = PangoCairo.create_layout(ctx)
    block.get_context().set_base_dir(Pango.Direction.RTL)
    block.set_auto_dir(False)
    block.set_alignment(Pango.Alignment.RIGHT)
    block.set_width(round(width * Pango.SCALE))
    block.set_wrap(Pango.WrapMode.WORD_CHAR)
    block.set_spacing(round(2.2 * Pango.SCALE))
    face = Pango.FontDescription('IBM Plex Sans Arabic')
    face.set_absolute_size(size * Pango.SCALE)
    if bold:
        face.set_weight(Pango.Weight.SEMIBOLD)
    block.set_font_description(face)
    block.set_text(text, -1)
    return block

def put_text(ctx, text, x, y, width, size=10.7, bold=False, gap=5):
    block = make_layout(ctx, text, width, size, bold)
    _, measured_height = block.get_size()
    height = measured_height / Pango.SCALE
    if y + height > BODY_BOTTOM:
        raise ValueError('Move this block to the next page')
    ctx.set_source_rgb(0.12, 0.19, 0.25)
    ctx.move_to(x, y)
    PangoCairo.show_layout(ctx, block)
    return y + height + gap

with cairo.PDFSurface('review.pdf', PAGE_W, PAGE_H) as surface:
    surface.set_metadata(cairo.PDF_METADATA_TITLE, 'عنوان المراجعة')
    ctx = cairo.Context(surface)
    ctx.set_source_rgb(0.98, 0.975, 0.955)
    ctx.paint()
    y = put_text(ctx, 'مراجعة عربية واضحة', MARGIN, 100,
                 PAGE_W - 2 * MARGIN, size=18, bold=True)
    put_text(ctx, 'اختبر اتصال الحروف واتجاه المصطلح \u2066MRI\u2069.',
             MARGIN, y, PAGE_W - 2 * MARGIN)
    ctx.show_page()
```

Use the same configured layout for measuring and drawing. Re-measure after a font, width, weight, or text change. If changing the Cairo transformation or surface after creating a layout, update that layout with `PangoCairo.update_layout`. For clickable references, Cairo PDF link tags can wrap the corresponding text drawing; verify links in the resulting file.

For many pages, determine pagination before finalizing page totals, or run the renderer twice: first to count pages, then to draw correct footers. Close the surface before validating the final file.

## Compiler B: HTML/CSS + WeasyPrint

Use this when available and maintainable HTML is preferable. WeasyPrint uses a shaping-capable text stack and supports paged output. Font metrics and line breaking can differ from Cairo, so match the visual result rather than assuming identical pagination.

```html
<!doctype html>
<html lang="ar" dir="rtl">
<meta charset="utf-8">
<title>عنوان المراجعة</title>
<style>
  @page {
    size: A5 portrait;
    margin: 11mm 11mm 16mm;
    background: #faf9f4;
    @bottom-left {
      content: counter(page) " من " counter(pages);
      font-family: "IBM Plex Sans Arabic", sans-serif;
      font-size: 8pt;
      color: #056366;
    }
  }
  body {
    font-family: "IBM Plex Sans Arabic", "Noto Sans Arabic", sans-serif;
    font-size: 10.7pt;
    line-height: 1.55;
    color: #1f3040;
    text-align: right;
  }
  .page + .page { break-before: page; }
  h1 { font-size: 22pt; line-height: 1.35; margin: 0 0 6pt; }
  h2 { font-size: 12pt; color: #056366; margin: 8pt 0 3pt; }
  h1, h2 { break-after: avoid; }
  p { margin: 0 0 5pt; orphans: 2; widows: 2; }
  .summary {
    background: #e6f0ec;
    color: #056366;
    border-right: 3pt solid #056366;
    border-radius: 8pt;
    padding: 10pt 12pt;
    font-weight: 600;
    break-inside: avoid;
  }
  a { color: #056366; text-decoration: none; }
</style>
<section class="page">
  <h1>مراجعة مركّزة</h1>
  <h2>عنوان واضح</h2>
  <p>نص عربي مع اختصار <bdi dir="ltr">MRI</bdi> في موضعه الصحيح.</p>
  <p class="summary">خلاصة قصيرة وسهلة القراءة.</p>
</section>
</html>
```

Compile using a local HTML file, with local fonts and assets:

```bash
weasyprint review.html review.pdf
```

Do not assume browser-print CSS and WeasyPrint support exactly the same features. Set body-page breaks deliberately, inspect every added page, and check for unintentional blank pages. If the chosen renderer ignores a bidi-isolation element, use explicit isolated runs supported by that renderer and inspect their output.

## Compiler C: LibreOffice fallback

Use an ODT document with an explicit A5 page style, right-to-left paragraphs, the selected Arabic font, and deliberate page breaks. Exporting arbitrary HTML through LibreOffice may ignore parts of print CSS; do not assume that `@page` or CSS cards will reproduce correctly.

```bash
mkdir -p /tmp/arabic-a5-export
libreoffice -env:UserInstallation=file:///tmp/arabic-a5-lo-profile \
  --headless --convert-to pdf:writer_pdf_Export \
  --outdir /tmp/arabic-a5-export review.odt
```

Use a task-specific temporary profile when a running office instance would interfere. Check the exported path, page size, and exit output. A successful process exit alone is not a layout check.

## Compilation and visual acceptance

```bash
pdfinfo review.pdf
pdffonts review.pdf
pdftotext -layout review.pdf /tmp/arabic-a5-extracted.txt
mkdir -p /tmp/arabic-a5-preview
pdftoppm -r 150 -png review.pdf /tmp/arabic-a5-preview/page
```

Inspect the rendered pages visually at readable size. For a new renderer or substantial layout revision, inspect every page. For a small edit, inspect affected pages and confirm global page totals and references.

Accept the PDF only when:

- Page dimensions are approximately 419.53 × 595.28 pt, with the intended page count.
- Arabic letters connect, diacritics are not clipped, and English runs and numbers remain readable.
- Text stays within the body area; cards and headings do not collide with footers.
- Body type is comfortable at actual A5 size, with consistent whitespace and contrast.
- Fonts resolve correctly and are embedded where supported; there are no missing-glyph boxes.
- Text is selectable and meaningfully extractable. Extraction order may vary for RTL; compare with the visual page before diagnosing a failure.
- Reference links point to the intended sources, the PDF title is correct, and numbering matches the final output.

Keep an earlier accepted PDF while making a revision, render to a distinct filename, and supply the final file with a clickable download link. Do not claim PDF/UA, PDF/A, tagged accessibility, or print-production compliance unless specifically generated and checked for that standard.

## Official tool references

- [PangoCairo: creating and measuring a layout](https://docs.gtk.org/PangoCairo/func.create_layout.html)
- [WeasyPrint: installation and command-line compilation](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)
- [LibreOffice: PDF export command-line parameters](https://help.libreoffice.org/latest/en-US/text/shared/guide/pdf_params.html)

This file is the only required skill artifact. To make it discoverable as an installed skill, place it at `arabic-a5-pdf/SKILL.md` within the chosen skills directory. Creating this downloadable file does not itself install the skill or change application settings.
