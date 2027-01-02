# Arabic calligraphy: anatomy and the main styles

Arabic script is written with a reed pen (*qalam*) cut at an oblique angle, and the shape of every letter follows from that cut. Knowing the system explains why a Naskh and a Thuluth word look related but behave differently, and why some styles cannot be convincingly typeset.

[Arabic typography and calligraphy](README.md)

- [The proportion system](#the-proportion-system)
- [Anatomy of the script](#anatomy-of-the-script)
- [The styles](#the-styles)
- [Nib angles and proportions at a glance](#nib-angles-and-proportions-at-a-glance)
- [Which style for which job](#which-style-for-which-job)

## The proportion system

In the 10th century the Abbasid vizier **Ibn Muqla** replaced freehand proportion with a measured system, *al-khatt al-mansub* (proportioned writing), refined by **Ibn al-Bawwab** and **Yaqut al-Musta'simi**. Three units define everything:

1. **The rhomboid dot (*nuqta*).** Made by pressing the nib once. Its width comes from the nib width, so the dot is the unit of measure for the whole script.
2. **The alif.** A vertical stroke measured in dots: five in Naskh, seven to nine in Thuluth, three in Ruq'ah.
3. **The circle.** A circle whose diameter equals the alif height. Every bowl and curve (*nun*, *sad*, *qaf*, *lam*) is a segment of that circle.

Change the pen angle and the dot changes, so the proportions of the whole page change with it. That is why calligraphy is taught as a system of measurement rather than as drawing.

## Anatomy of the script

| Feature | What it means | Practical consequence |
| --- | --- | --- |
| **Baseline (*kursi*)** | Where letters sit or hang | Not always horizontal: Nasta'liq and Diwani cascade downward |
| **Contextual forms** | A letter may have isolated, initial, medial and final shapes | Up to four glyphs per character, chosen by the shaping engine |
| **Non-connecting letters** | Six letters (*alif*, *dal*, *dhal*, *ra*, *zay*, *waw*) never join to the following letter | They create natural breaks inside a word |
| **Diacritics (*tashkeel*)** | Short vowels, nunation, *shadda*, *sukun* | Need anchor points; they collide in poorly made fonts |
| **Ornamental fillers (*tazyin*)** | Non-phonetic marks that balance space | Characteristic of Thuluth and Jali Diwani; not something to type |
| **Kashida (*tatweel*)** | Elongation of a connecting stroke for justification | A grammatical tool, not arbitrary stretching |
| **Unicase** | No upper and lower case | Emphasis must come from size, weight or colour, never capitalisation |

Arabic has 28 letters; 22 connect on both sides. There is no italic in the Latin sense, because the script is already cursive.

## The styles

### Kufic (classical) · كوفي

The oldest formal style, from 7th-century Kufa: heavy, monumental, horizontal. Used for early Qur'ans, architecture and coinage. Early Kufic lacked dots and vowel marks; red or green dots were added later as reading aids. Variants include Eastern (bent) Kufic, foliated Kufic with leaf terminals, and floriated Kufic woven with vines.

**Use it for:** heritage branding, titles, anything that should look carved. Not for body text.

### Modern Kufic · كوفي حديث

A 20th-century abstraction: geometric, often monolinear, built on a grid or with compass construction. Legible at small sizes, which is why it dominates signage, interfaces and bilingual headings.

**Use it for:** interfaces, wayfinding, corporate identity, headlines next to geometric Latin sans-serifs.

### Square Kufic (*kufi murabba'*, *bannai*) · كوفي مربع

Developed for brick and tile on Seljuk and Central Asian buildings. Every stroke is horizontal or vertical on a square grid, with strokes and counters often equal in width. Compositions form mazes, spirals and friezes.

**Use it for:** monograms, logos, patterns. Note that this is a **grid construction, not a typeface**: each letter is fitted into cells, so serious work is drawn in a vector editor rather than typed.

### Naskh · نسخ

The book hand, standardised by Ibn Muqla and Ibn al-Bawwab and named from *nasakha*, "to copy". Balanced proportions (alif of five dots), open bowls, consistent baseline, unambiguous diacritic placement. It replaced Kufic for copying and remains the default for print and screens.

**Use it for:** body text, long reading, anything under about 20 points, religious text.

### Thuluth · ثلث

The monumental style, perfected by Ottoman calligraphers such as Sheikh Hamdullah and Hafiz Osman. Tall shafts with hooked serifs (*zulf*), dramatic curves, deep descenders, extensive use of alternates and ornamental fillers. Traditionally a calligrapher needed Thuluth and Naskh to earn an *ijaza*.

**Use it for:** mosque inscriptions, titles, certificates, ceremonial identity. **No Thuluth family exists on Google Fonts or in SIL's catalogue**, so there is no OFL face to ship. Commercial foundries sell Thuluth, and [CalligArab](https://calligarab.com/fonts) offers an in-house *Layla Thuluth* whose licence must be checked separately. See the [font catalogue](digital-font-catalogue.md#styles-you-will-not-find-as-open-fonts).

### Jali Thuluth · ثلث جلي

Thuluth written with a broad nib for large architectural panels, words stacked in two to four tiers inside a geometric frame, every gap filled with diacritics and fillers. This is composed artwork; no ordinary font stacks words vertically by itself.

**Use it for:** medallions, plaques, emblems. Commission or draw it.

### Ruq'ah · رقعة

Codified in the 19th century by Mumtaz Efendi for fast everyday writing and administration. Short verticals (three-dot alif), clipped curves, closed heads, words sloping slightly down to the left, dots merged into dashes. It is the handwriting taught in schools across the Arab world.

**Use it for:** informal headings, menus, packaging, personal stationery.

### Diwani · ديواني

Created in the Ottoman imperial chancery by Husam Rumi and kept as a state secret for decrees and treaties. Sinuous, flowing, with unexpected joins within and between words, which makes it deliberately hard to read. Its richness comes from the strokes themselves, not from added ornament.

**Use it for:** invitations, luxury packaging, ceremonial titles. Legibility is not the goal. Like Thuluth, it has no open-licence family; CalligArab's *Layla Diwani* is the closest free-download option and its terms need checking before it ships.

### Jali Diwani · ديواني جلي

An elaboration from the court of Shahla Pasha: Diwani set in tight horizontal bands or shapes (circles, crescents, boats), encrusted with dots and delicate fillers. Tapestry-like.

**Use it for:** certificates, commemorative work, decorative borders.

### Nasta'liq (Farsi) · نستعليق

Created in 14th–15th century Iran by Mir Ali Tabrizi, combining Naskh's legibility with *ta'liq*'s sweep. Words hang from the upper right and cascade down to the left at roughly 30–45°, with razor-thin connectors and lush horizontals. The supreme script for Persian and Urdu literature.

**Use it for:** Persian and Urdu poetry, literary covers, film titles. Requires generous line height, as words descend below the baseline.

### Maghrebi · مغربي

Evolved independently from Kufic in North Africa and Andalusia, bypassing the eastern reforms. Written with a rounded or pointed nib, giving even stroke width and sweeping circular descenders. Its dot conventions differ: *fa* has one dot below (ڢ) and *qaf* one dot above (ٯ). Sub-styles include *mabsut* (book hand), *mujawhar* (chancery) and Thuluth Maghribi (architectural).

**Use it for:** Moroccan and Andalusian heritage work, regional identity, food packaging.

### Ijaza and Tawqi · إجازة / توقيع

A hybrid between Thuluth's grandeur and Naskh's readability, used for diplomas (*ijaza*) and signatures; *tawqi* means endorsement. Curved shafts and fluid ligatures, but compact and quick to write.

**Use it for:** certificates, colophons, formal endorsements. Rarely a standalone typeface; usually approximated by pairing a Naskh text face with a Thuluth-flavoured display face.

## Nib angles and proportions at a glance

Useful when drawing lettering by hand or with a calligraphic brush, and when judging whether a typeface is faithful to its source.

| Style | Nib angle | Alif height (dots) | Baseline | Stroke character |
| --- | --- | --- | --- | --- |
| Classical Kufic | 0–15° (flat) | 4–5 | Rigid, horizontal | Angular terminals, long horizontals |
| Naskh | 30–35° | 5 | Consistent | Balanced curves, open counters |
| Thuluth | 35–40° | 7–9 | Dynamic, deep bowls | Sweeping verticals, hooked serifs |
| Ruq'ah | 30–35° | 3 | Gentle downward slope | Short, crisp, closed heads |
| Diwani | 40–45° | 5–6 | Sub-baseline sweeps | Continuous loops, unusual joins |
| Nasta'liq | 45–55° | 3.5–4 | Steep 30–45° cascade | Hairlines against rich horizontals |
| Maghrebi | Rounded or pointed nib | 5–6 | Horizontal with deep descenders | Uniform width, large bowls |

## Which style for which job

| Job | First choice | Acceptable | Avoid |
| --- | --- | --- | --- |
| Body text, books, screens | Naskh | modern Naskh with good diacritics | Thuluth, Diwani, square Kufic |
| Interface labels, navigation | Modern Kufic, or a Naskh/Kufic hybrid | Naskh at a larger size | Nasta'liq, Diwani |
| Logo or monogram | Drawn square Kufic, or a licensed display face | modern Kufic | anything typed and hoped for |
| Certificate or diploma | Thuluth or Ijaza lettering, licensed | Katibeh-style display with a Naskh body | Ruq'ah for formal text |
| Poetry in Persian or Urdu | Nasta'liq | — | Naskh, which loses the cascade |
| Informal menu or invitation | Ruq'ah, Diwani for effect | display Ruq'ah | Kufic, which reads as official |

Sources and checks: distilled in January 2027 from an external draft guide; the historical and anatomical material is standard and was not re-derived. The Thuluth and Diwani availability statements were re-checked against Google Fonts' Arabic subset, SIL's catalogue and the CalligArab gallery, which serves in-house Layla Thuluth and Layla Diwani cuts, and the wider availability question is kept in [the catalogue](digital-font-catalogue.md) after checking what is actually published under an open licence. Source-only review: no calligraphy was executed or scanned for this guide.
