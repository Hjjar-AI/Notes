---
name: offline-html-pdf-tool
description: Build a single self-contained HTML file that works with no internet and lets a person tick/fill choices, then generates a downloadable or shareable PDF in the browser (A4 or A5, card design, Arabic/RTL supported). Use whenever the user wants an interactive checklist, order form, quote, survey, intake sheet or summary that customers fill on a phone or laptop and send back as PDF, wants a file that "works offline", or asks for "HTML that generates PDF", even if they only say "form" or "checklist".
---

# Offline HTML → PDF tool (project-agnostic)

One `.html` file, no network: libraries and font are inlined. The PDF is built from the person's current choices at click time, so nothing needs to be "saved" first and nothing is lost when sharing.

## Choose the approach

| Need | Use |
|---|---|
| Phone-friendly, works anywhere, Arabic/complex scripts must render correctly | **This skill**: html2canvas + jsPDF, each page rendered by the browser and added as an image |
| Selectable/searchable text, fillable AcroForm the customer saves | WeasyPrint with `--pdf-forms` (needs a reader that supports form filling; phone viewers often do not; shared-before-saved files lose ticks) |

Tradeoff of this skill: text inside the PDF is an image (not selectable). Say so.

## Build steps

1. **Write the interactive page** (data array → checkboxes/fields, counter, sticky action bar, `localStorage` for convenience wrapped in try/catch, light+dark tokens, RTL via `dir="rtl"` when needed). Develop with CDN script tags for `html2canvas@1.4.1` and `jspdf@2.5.1` and a Google Fonts link.
2. **Generate pages from state** with the pagination pattern in [the pagination reference](references/pagination.md): an off-screen holder, fixed page-size divs (A5 = 559×794 px, A4 = 794×1123 px at 96 dpi), blocks appended until height exceeds the limit, headings never left alone at a page bottom, page number added last.
3. **Render and assemble:** `html2canvas(page,{scale:3,backgroundColor:'#fff'})` per page, `jsPDF({unit:'mm',format:'a5'|'a4'})`, `addImage(jpeg,'JPEG',0,0,W,H)` with W×H = 148×210 (A5) or 210×297 (A4).
4. **Deliver the file:** try `navigator.share({files})` when `canShare`, else an `<a download>` click on a Blob URL. If published as a hosted page where plain downloads are inert, use the platform's downloads capability first and fall back to the above.
5. **Make it offline:** `python scripts/inline_offline.py src.html out.html --font font.woff2 --family Cairo` (installs the two libs from npm, inlines them, drops CDN and Google Fonts tags, injects a base64 `@font-face`). Subset the font first: `scripts/subset_font.sh Font.ttf font.woff2` (Arabic + Latin + digits + punctuation keeps ~100 KB).
6. **Test with the network blocked:** `python scripts/test_offline.py out.html --fill clinic="Name" --click "h2 button" --go "#go" --pdf test.pdf`, then `pdfinfo` the page size/count and rasterize pages (`pdftoppm -r 60 -png`) and look at them before delivering.

## Design defaults (card layout)

Teal accent, rounded cards with a 4 px accent bar on the reading-start side, two cards per row, section headings as underlined labels, cover band with title, a small details card, a count chip, a short "why this list" note. Keep one accent colour.

## RTL / Arabic gotchas

- Never print "3 / 5" for page numbers in RTL (it reads reversed); print the number only.
- Avoid `1)` / `أ)` list markers (parentheses mirror); use `1.` or an en dash.
- Use `Cairo` (or Noto Naskh Arabic) subset as woff2; wait for `document.fonts.ready` before rendering.
- No flexbox for centring inside the PDF page blocks if layout flips; block/inline-block is safer for pagination measurement.
- A glyph such as ✓ may not be in the subset and will fall back to a system font: acceptable offline.

## Delivery rules

- Deliver the offline `.html` as a file when the user needs to send or host it themselves; publish a hosted page only when they want a link.
- State what is not automatic: the file does not report back; the customer sends the generated PDF. Offer a shared-state option only if the platform supports it.
- Never claim it was tested on a device you did not test; the Playwright offline test proves generation, not every phone browser.
