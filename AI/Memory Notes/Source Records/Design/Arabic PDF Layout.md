# Arabic PDF Layout

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Arabic rtl pdf skill · Base export</summary>

Source file `base-engineering-and-project-notes/areas/arabic-rtl-pdf-skill.md`.

````markdown
---
name: "arabic-rtl-pdf-skill"
description: "Custom skill arabic-rtl-pdf (Markdown to beautified RTL Arabic PDF with clickable index) saved from the forensic psychiatry notes PDF"
---

- asked for the notes PDF to be RTL-aware in direction and alignment, "advanced beautified", with a clickable index
- asked to save that PDF workflow as a skill ("save the pdf skill"); packaged as arabic-rtl-pdf.skill
````

</details>

<details>
<summary>Arabic pdf design · Export 2</summary>

Source file `02-projects-documents-and-study/topics/arabic-pdf-design.md`.

````markdown
---
name: arabic-pdf-design
description: Arabic RTL PDF design system used for the psychiatry exam memo: fonts, teal palette, badges, cover, TOC, tables, bidi rules.
aliases: [Arabic design principles, RTL PDF style, golden paper design]
---

- asked to remember: build Arabic documents as HTML to PDF with WeasyPrint, A4, html dir=rtl, text-align right; font IBM Plex Sans Arabic (Arabic + Latin subsets, weights 400/600/700, converted from fontsource woff2 to TTF), font stack PlexArabic, PlexLatin, DejaVu Sans
- asked to remember: palette: teal #0f766e primary (h2 = filled teal banner, white text, 6px radius; h3 = teal text with a right border bar), table header cells #ccfbf1 with #5eead4 border, grid lines #cbd5e1, zebra rows #f8fafc, body text #111827/#0f172a, muted grey #6b7280, callouts/blockquotes #fef9c3 with #ca8a04 right border
- asked to remember: cover page: outlined teal pill badge on top, 30pt bold navy title, short teal rule, teal subtitle, credits line, small grey LTR reference list; no flexbox (it breaks RTL centering), use block layout and an inline-block rule
- asked to remember: auto-generated table of contents with dotted leaders and target-counter page numbers (h2 bold, h3 indented), PDF bookmarks, h2 numbered by CSS counter as "N – title", small grey running header, centered page number footer
- asked to remember: tables are full width RTL, first column at the right and bold, 9.6pt, rows never split across pages, header row repeats; write them as Markdown pipe tables; one table per concept; add a yellow "قل في الامتحان" callout at the end of clinical sections
- asked to remember: bidi rules: never write "1)" or "أ)" (parentheses mirror), use "1." or "أ –"; avoid headings that start with English terms mixed with Arabic; keep English drug names inline; arrows ← are fine in RTL
- asked to remember: check pages visually (render to PNG and view) before delivering; never send the file until the user asks
````

</details>
