# Digital Arabic font catalogue and licensing

Which Arabic-script fonts exist, what they are good for, what they cost, and what their licence lets you do. Font lists age quickly; treat the licensing section as the durable part.

[Arabic typography and calligraphy](README.md)

- [Open-licence fonts](#open-licence-fonts)
- [Styles you will not find as open fonts](#styles-you-will-not-find-as-open-fonts)
- [Commercial foundries](#commercial-foundries)
- [Project pages, galleries and generators](#project-pages-galleries-and-generators)
- [What the licences allow](#what-the-licences-allow)
- [Choosing by job](#choosing-by-job)
- [Downloading safely](#downloading-safely)

## Open-licence fonts

All of these are on [Google Fonts (Arabic subset)](https://fonts.google.com/?subset=arabic) or published by SIL International, under the SIL Open Font License 1.1 unless noted. Weights and coverage differ; the note column is the part that decides the choice.

### Naskh (reading text)

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Amiri](https://fonts.google.com/specimen/Amiri) | Khaled Hosny | Revival of the Bulaq Press metal type; excellent Quranic diacritics; regular, bold, slanted |
| [Amiri Quran](https://fonts.google.com/specimen/Amiri+Quran) | Khaled Hosny | Variant tuned for Quranic text and its annotation marks |
| [Noto Naskh Arabic](https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic) | Google / Monotype | Neutral, even colour; the safest default for user interfaces and body text |
| [Scheherazade New](https://fonts.google.com/specimen/Scheherazade+New) | SIL International | Wide character coverage for Arabic-script minority languages (Sindhi, Uyghur, …); release 4.500 of 15 April 2026, downloadable from [its project page](https://software.sil.org/scheherazade/) |
| [Lateef](https://fonts.google.com/specimen/Lateef) | SIL International | Larger x-height and open forms; good for small sizes |
| [Harmattan](https://fonts.google.com/specimen/Harmattan) | SIL International | Condensed Naskh for West African orthographies |

### Kufic

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Noto Kufi Arabic](https://fonts.google.com/noto/specimen/Noto+Kufi+Arabic) | Google / Monotype | Simplified geometric Kufic, weights 100–900; the workhorse for bilingual UI |
| [Reem Kufi](https://fonts.google.com/specimen/Reem+Kufi) | Khaled Hosny | Angular Kufic with strong historical feel |
| [Reem Kufi Fun](https://fonts.google.com/specimen/Reem+Kufi+Fun), [Reem Kufi Ink](https://fonts.google.com/specimen/Reem+Kufi+Ink) | Khaled Hosny | The same skeleton with rounded terminals (Fun) and layered colour glyphs (Ink); Ink follows the text colour you set |
| [Kufam](https://fonts.google.com/specimen/Kufam) | Google Fonts | Variable geometric Kufic with diagonal cuts; contemporary branding |
| [Qahiri](https://fonts.google.com/specimen/Qahiri) | Khaled Hosny | Manuscript Kufic, single weight; display and titles only |

### Ruq'ah and display

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Aref Ruqaa](https://fonts.google.com/specimen/Aref+Ruqaa) | Abdullah Aref, Khaled Hosny | Faithful Ruq'ah with authentic contextual alternates and stacked ligatures; regular and bold |
| [Aref Ruqaa Ink](https://fonts.google.com/specimen/Aref+Ruqaa+Ink) | Abdullah Aref, Khaled Hosny | Colour version of the same design: layered glyphs for headings, posters and stickers. Use it at large sizes; at body size the colour layers read as noise |
| [Rakkas](https://fonts.google.com/specimen/Rakkas) | Zeynep Akay | Heavy display Ruq'ah with poster impact |
| [Katibeh](https://fonts.google.com/specimen/Katibeh) | Google Fonts | Thuluth-influenced display, not a Thuluth text face |
| [Lalezar](https://fonts.google.com/specimen/Lalezar), [Jomhuria](https://fonts.google.com/specimen/Jomhuria), [El Messiri](https://fonts.google.com/specimen/El-Messiri) | various | Contemporary display faces for headlines and posters |

### Nasta'liq

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Noto Nastaliq Urdu](https://fonts.google.com/noto/specimen/Noto+Nastaliq+Urdu) | Google / Monotype | The reference for cascading Nasta'liq; needs large line height |
| [Gulzar](https://fonts.google.com/specimen/Gulzar) | Borna Izadpanah, Alice Savoie | Multi-script Nasta'liq with a harmonising Latin companion |

### Sans and hybrid

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Cairo](https://fonts.google.com/specimen/Cairo) | Mohamed Gaber | Naskh/Kufic hybrid sans; very common in bilingual products |
| [IBM Plex Sans Arabic](https://fonts.google.com/specimen/IBM+Plex+Sans+Arabic) | IBM | Metrics matched to IBM Plex Latin for dashboards and enterprise UI |
| [Tajawal](https://fonts.google.com/specimen/Tajawal), [Almarai](https://fonts.google.com/specimen/Almarai) | Google Fonts | Neutral modern sans faces for product UI |

### Maghrebi and West African

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Alkalami](https://fonts.google.com/specimen/Alkalami) | SIL International | Rubutun Kano style of northern Nigeria and Niger, drawn from market-edition manuscripts: very thick baseline, narrow ascenders, small diacritics, and it needs a generous line height. Release 3.000, [project page](https://software.sil.org/alkalami/) |

Check the character set before committing, especially if you need Urdu or Persian letters (پ چ ژ گ), Quranic annotation marks, or the Maghrebi *fa*/*qaf* variants. A font can look right and still lack the letters you need.

## Styles you will not find as open fonts

This is the correction most font round-ups get wrong. Read the claim precisely: these styles have **no family on Google Fonts and none in SIL's catalogue**, so there is nothing you can ship under the OFL without a separate licence negotiation. That is not the same as "no font exists" — commercial foundries sell them, and free-to-download in-house faces do exist (see [project pages, galleries and generators](#project-pages-galleries-and-generators)); their licences are the question, not their existence.

- **Thuluth, Jali Thuluth, Diwani, Jali Diwani, Ijaza** are not available as open-licence fonts. A survey of the Arabic-subset families on Google Fonts finds none. Faces sold as "Thuluth" are usually Ruq'ah or display designs with Thuluth mannerisms; [Aref Ruqaa](https://fonts.google.com/specimen/Aref+Ruqaa) is a Ruq'ah face and is often mislabelled that way. The genuinely Thuluth-flavoured open options are approximations: [Katibeh](https://fonts.google.com/specimen/Katibeh) for a display line, or a Thuluth setting converted to outlines by hand (the [software guide](arabic-typography-in-software.md#from-type-to-vector-lettering) covers that path).
- **Square Kufic is not a typeface.** It is a grid construction: each letter fits into cells of an n×n square, so it needs a layout or drawing process, not a font file.
- **DecoType Tasmeem**, long the reference for rule-based Thuluth, Naskh, Ruq'ah and Diwani composition in InDesign, was **discontinued by WinSoft in April 2021**. The last release targets InDesign CC 2021; existing subscribers can migrate to a perpetual licence but there are no new sales or upgrades. DecoType's own site reads as an archive. Do not plan a new project around it.
- Newer generative tools advertise Arabic calligraphy output, and some are made by people who worked on Tasmeem. Treat their output as a draft: letterform, dot placement and word order still need a human check, and the licence terms of the generated artwork are separate from any font licence.

For these styles the honest options are: commission a calligrapher, license a commercial font, or draw the lettering yourself. The [software guide](arabic-typography-in-software.md#from-type-to-vector-lettering) covers the drawing path.

## Commercial foundries

| Foundry | What they do well |
| --- | --- |
| [29LT](https://www.29lt.com/) | Contemporary Arabic display and text families, strong bilingual systems |
| [TPTQ Arabic](https://www.tptq-arabic.com/) | Editorial and corporate families engineered to pair with Latin counterparts |
| [Boutros Fonts](https://www.boutrosfonts.com/) | Long-established library across classical and modern styles |
| Arabic type designers and calligraphers directly | Bespoke lettering, the only honest route for true Thuluth or Jali compositions |

Commercial licenses are usually split by medium: a desktop licence counts seats for print and logos, while a webfont licence is priced by page views or domain. Both are separate purchases, and neither covers app embedding unless stated.

## Project pages, galleries and generators

Google Fonts is a distributor, not the source of record. When you need the licence file, a source build or a release history, go to the project that makes the font:

| Project | What it gives you | Why it matters |
| --- | --- | --- |
| [SIL Scheherazade New](https://software.sil.org/scheherazade/) | Downloads, release notes, character-set list, feature documentation | Release 4.500 landed on 15 April 2026; the project page carries the OFL text and the changelog that Google's copy hides |
| [SIL Alkalami](https://software.sil.org/alkalami/) | Downloads and samples for the Rubutun Kano style | Release 3.000, 22 February 2023 — a single-purpose face whose page explains the line-height problem before you hit it |
| [SIL font software](https://software.sil.org/fonts/) | The full SIL catalogue: Lateef, Harmattan, Scheherazade New, Alkalami and others | One place with the OFL files and the language coverage statements |
| [alif-type](https://github.com/aliftype) | Source repositories for Amiri, Qahiri, Aref Ruqaa and Aref Ruqaa Ink | Issue tracker and unreleased fixes; useful when a shaping bug is not your fault |
| [CalligArab](https://calligarab.com/fonts) | 56 styles with live samples, histories and a free-download page | Its in-house families — *Kufi Murabba* in four cuts, *Layla Thuluth*, *Layla Diwani* — are the closest thing to free Thuluth and Diwani lettering; the licence of each cut is a separate question and is not stated as OFL |
| [Arabic Calligraphy Fonts](https://arabiccalligraphyfonts.com/) | A live previewer over 288 styles from about 56 families, with PNG, SVG and TTF export | Genuinely useful for choosing by eye: type your own phrase and compare. Most of what it serves is Google Fonts under the OFL, and the export inherits the source family's licence — an exported TTF is not free of the original terms |
| [Font Library](https://fontlibrary.org/) | A general open-licence font collection | Not Arabic-specific, but a legitimate catalogue to search when Google Fonts has nothing; check each family's licence label |

Two habits keep this list safe:

1. **A generator is a previewer, not a licence grant.** Picking a style in a browser tool and exporting a file does not change the terms of the font underneath. Identify the family, then read that family's page.
2. **Screenshots of beautiful calligraphy are not evidence of a font.** Much of what circulates as a "Thuluth font" is a logo, a scanned inscription or hand lettering. If the source does not name a family and a licence, treat it as an image.

## What the licences allow

**SIL Open Font License 1.1** (most of the fonts above) — [full official text](https://openfontlicense.org/open-font-license-official-text/), [OFL-FAQ](https://openfontlicense.org/ofl-faq/) (version 1.1-update8, November 2026). The old canonical address `scripts.sil.org/OFL` now redirects to [openfontlicense.org](https://openfontlicense.org/); the licence itself has been unchanged since 2007, and the FAQ is where the edge cases are answered:

- Use in commercial work: yes, including logos, books, packaging and paid products.
- Embed in a website or application: yes.
- Modify: yes, but a modified version must stay under the OFL and may not use a Reserved Font Name.
- Sell the font files on their own: **no**.
- Keep the copyright notice and licence text when redistributing the font software.
- No visible credit is required on the artwork itself.

**Apache 2.0** (some newer families): a permissive software licence; commercial use, modification and redistribution are allowed with attribution and a patent grant. It is not designed for fonts and has no reserved-name concept, so state clearly which files you modified.

Practical rules:

- A font being free to download is not the same as being licensed for commercial use. "Free for personal use" means exactly that.
- A font licence does not clear trademarks, and it does not grant exclusivity for a letterform.
- If you hand font files to a client or a printer, pass the licence with them.
- Keep a record of every font used in a deliverable, with its licence and source. That list is what answers a client's question a year later.

## Choosing by job

| Job | Start with | Fallback |
| --- | --- | --- |
| Long body text on screen | Noto Naskh Arabic, Cairo | Amiri, Almarai |
| Printed book or report | Amiri | Scheherazade New, Lateef |
| Bilingual interface | Noto Kufi Arabic, IBM Plex Sans Arabic | Cairo, Tajawal |
| Modern logo or heading | Reem Kufi, Kufam | Katibeh for a calligraphic flavour |
| Handwritten or informal | Aref Ruqaa, Rakkas | — |
| Persian or Urdu literature | Gulzar, Noto Nastaliq Urdu | — |
| North African identity | Alkalami | licensed Maghrebi faces |
| Certificate or ceremonial title | commercial Thuluth, or commissioned lettering | Katibeh as an approximation |

## Downloading safely

- Download from the font's own project (Google Fonts, SIL, the foundry) rather than from an aggregator. Aggregators range from good to useless: [CalligArab](https://calligarab.com/fonts) and [Arabic Calligraphy Fonts](https://arabiccalligraphyfonts.com/) are live, well-labelled previewers that mostly re-serve OFL families, while a check of one other popular Arabic font download site found that none of a 20-file sample actually downloaded and that the files it offered had been copied from elsewhere. Judge each by whether it names the family and the licence.
- Prefer a generator's PNG or SVG export when you need artwork rather than type, and re-download the actual font file from its project when you need to install it. Export formats carry different obligations, and an SVG of a letterform is not a font licence.
- Record the SHA-256 of any font file you ship, so a later replacement is detectable.
- Install a font locally by copying it to `~/.local/share/fonts` (Linux) and running `fc-cache -f -v`. Use `fc-list :lang=ar` to see which Arabic-capable families the system can actually see.

Sources and checks: distilled in January 2027 from an external draft guide, with its font list re-checked against Google Fonts' Arabic subset and the projects' own pages — openfontlicense.org (OFL 1.1 text and FAQ update8 of November 2026, and the redirect from `scripts.sil.org/OFL`), software.sil.org/scheherazade (release 4.500, 15 April 2026) and software.sil.org/alkalami (release 3.000, 22 February 2023) were read directly on 1 January 2027, and the two font galleries were opened to confirm they are live and to check what they offer (Amiri, Qahiri and Aref Ruqaa sit under the alif-type project; Scheherazade New, Lateef, Harmattan and Alkalami under SIL). Corrections applied: Thuluth and Diwani have no Google Fonts or SIL family and no open licence, though commercial and in-house faces exist (CalligArab's Layla cuts) whose terms must be checked separately; Tasmeem was discontinued in 2021 per WinSoft's own notice. Source-only review: no font was downloaded or rendered for this guide, so confirm the licence on the page you actually download from.
