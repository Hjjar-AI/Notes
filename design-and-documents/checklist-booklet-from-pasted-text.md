---
title: Turn pasted portal text into a printable checklist
---

# Turn pasted portal text into a printable checklist

A workflow for consolidating text copied from a task portal into one checklist, then exporting it as an Arabic A5 PDF and an editable Word file. Generalized from a project instruction file supplied on 23 December 2026.

[Design and documents](README.md)

## Collect

- If the user will paste in batches and end with `done`, acknowledge each batch briefly and wait.
- Treat task cards, notifications and training guides as separate sources. Keep the source text so later corrections can be resolved.
- Identify tasks by the ID in their link. Without one, match on procedure number plus site and program. Merge repeats, keep extra details, and record conflicts that stay unresolved.

## Convert

- One top-level checkbox per task; nested checkboxes for each piece of evidence with accepted formats on the same line. Mark optional or conditional items.
- Before-and-after evidence gets two items with the same matching rule (same spot, angle or route).
- Task cards decide due dates and status. Keep historical alerts with their own date and time, and show both sources when they disagree.
- Drop navigation, greetings and empty-history messages that add no action.

## Organize

- Start with a linked due-date table with counts, then group by date and order by procedure number.
- Put the due date inside each card, with progress, link and a blank assignee field, so a card still makes sense when cut out.
- Leave the site name as a blank field and omit personal names and internal IDs.
- When restyling, preserve wording, dates, times, formats, conditions, links and checked states.
- Verify that each task appears once, totals match the details, and links resolve. Record a count baseline (tasks, evidence items, alerts, checkboxes) and recalculate when the source changes.

## Export

Use the Markdown as the single source. A5 portrait with 5 mm sides, 6.5 mm top and 9 mm bottom worked; set `lang="ar" dir="rtl"`, wrap IDs, extensions and fractions in `<bdi dir="ltr">`, keep short cards whole, and use editable checkboxes in Word.

Render and check with `pdfinfo` (size, pages, `-url`, `-dests`), `pdffonts`, `pdftotext -layout` and page images from `pdftoppm`. Fonts, colours and renderers are covered in [the A5 style recipe](arabic-a5-pdf-style.md) and [offline and Arabic PDFs](arabic-and-offline-pdf.md).

## Style prompt

> Create a right-to-left Arabic checklist booklet in A5 portrait (148 × 210 mm), with 5 mm side margins, 6.5 mm top and 9 mm bottom. Use IBM Plex Sans Arabic in dark navy (`#1F3040`), teal headings and links (`#056366`), pale mint panels (`#E6F0EC`) and thin grey-green borders (`#C9D6D1`); a 23 pt title and 10–11 pt body. Start with a title panel, a blank site-name field, navigation links and a linked due-date table. Give each task a thin-bordered white card that can be cut out: title and bold due date on the right, a small mint assignee box (about 25 mm) on the left, any historical alert in a muted amber strip, then evidence on the right and review and submission on the left. Box the guidance and training sections at the end. Put the warning, credit and page number in the footer. Keep cards intact across pages and links active. Check the first page, a dense page and the guide pages in print preview.
