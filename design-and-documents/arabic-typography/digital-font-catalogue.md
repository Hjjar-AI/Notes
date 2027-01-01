# Digital Arabic font catalogue and licensing

Which Arabic-script fonts exist, what they are good for, what they cost, and what their licence lets you do. Font lists age quickly; treat the licensing section as the durable part.

[Arabic typography and calligraphy](README.md)

- [Open-licence fonts](#open-licence-fonts)
- [Styles you will not find as open fonts](#styles-you-will-not-find-as-open-fonts)
- [Commercial foundries](#commercial-foundries)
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
| [Scheherazade New](https://fonts.google.com/specimen/Scheherazade+New) | SIL International | Wide character coverage for Arabic-script minority languages (Sindhi, Uyghur, …) |
| [Lateef](https://fonts.google.com/specimen/Lateef) | SIL International | Larger x-height and open forms; good for small sizes |
| [Harmattan](https://fonts.google.com/specimen/Harmattan) | SIL International | Condensed Naskh for West African orthographies |

### Kufic

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Noto Kufi Arabic](https://fonts.google.com/noto/specimen/Noto+Kufi+Arabic) | Google / Monotype | Simplified geometric Kufic, weights 100–900; the workhorse for bilingual UI |
| [Reem Kufi](https://fonts.google.com/specimen/Reem+Kufi) | Khaled Hosny | Angular Kufic with strong historical feel; also Reem Kufi Fun and Ink variants |
| [Kufam](https://fonts.google.com/specimen/Kufam) | Google Fonts | Variable geometric Kufic with diagonal cuts; contemporary branding |
| [Qahiri](https://fonts.google.com/specimen/Qahiri) | Khaled Hosny | Manuscript Kufic, single weight; display and titles only |

### Ruq'ah and display

| Font | Designer / publisher | Notes |
| --- | --- | --- |
| [Aref Ruqaa](https://fonts.google.com/specimen/Aref+Ruqaa) | Abdullah Aref, Khaled Hosny | Faithful Ruq'ah with ligatures; Aref Ruqaa Ink is a colour version |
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
| [Alkalami](https://fonts.google.com/specimen/Alkalami) | SIL International | Kano/West African manuscript style, authentic dot conventions |

Check the character set before committing, especially if you need Urdu or Persian letters (پ چ ژ گ), Quranic annotation marks, or the Maghrebi *fa*/*qaf* variants. A font can look right and still lack the letters you need.

## Styles you will not find as open fonts

This is the correction most font round-ups get wrong.

- **Thuluth, Jali Thuluth, Diwani, Jali Diwani, Ijaza** are not available as open-licence fonts. A survey of the Arabic-subset families on Google Fonts finds none. Faces sold as "Thuluth" are usually Ruq'ah or display designs with Thuluth mannerisms; [Aref Ruqaa](https://fonts.google.com/specimen/Aref+Ruqaa) is a Ruq'ah face and is often mislabelled that way.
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

## What the licences allow

**SIL Open Font License 1.1** (most of the fonts above):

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

- Download from the font's own project (Google Fonts, SIL, the foundry) rather than from an aggregator. A check of one popular Arabic font download site found that none of a 20-file sample actually downloaded, and that the files it offered had been copied from elsewhere.
- Prefer the repository or the foundry page when you need the licence file, which aggregators often strip.
- Record the SHA-256 of any font file you ship, so a later replacement is detectable.
- Install a font locally by copying it to `~/.local/share/fonts` (Linux) and running `fc-cache -f -v`. Use `fc-list :lang=ar` to see which Arabic-capable families the system can actually see.

Sources and checks: distilled in January 2027 from an external draft guide, with its font list re-checked against Google Fonts' Arabic subset and the projects' own repositories (Amiri, Qahiri and Aref Ruqaa sit under the alif-type project; Scheherazade New, Lateef, Harmattan and Alkalami under SIL). Corrections applied: Thuluth and Diwani are not available under an open licence, and Tasmeem was discontinued in 2021 per WinSoft's own notice. Source-only review: no font was downloaded or rendered for this guide, so confirm the licence on the page you actually download from.
