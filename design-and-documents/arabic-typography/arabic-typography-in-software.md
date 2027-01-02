# Arabic typography in software and on the web

Make Arabic text join, flow right to left, and keep its diacritics in place. Covers the web, Adobe applications, Microsoft Office, Figma and Canva, plus the font-pairing and troubleshooting rules that save the most time.

[Arabic typography and calligraphy](README.md)

- [Why it breaks](#why-it-breaks)
- [The web](#the-web)
- [Adobe Illustrator, Photoshop and InDesign](#adobe-illustrator-photoshop-and-indesign)
- [Microsoft Word and PowerPoint](#microsoft-word-and-powerpoint)
- [Figma and Canva](#figma-and-canva)
- [Pairing and hierarchy](#pairing-and-hierarchy)
- [Troubleshooting table](#troubleshooting-table)
- [Unicode ranges and subsetting](#unicode-ranges-and-subsetting)
- [From type to vector lettering](#from-type-to-vector-lettering)

## Why it breaks

Arabic needs three things at once:

1. **A shaping engine** that picks the right contextual glyph for each letter, so the word joins.
2. **A direction** set to right-to-left, so the cursor, punctuation and mixed numbers land in the right order.
3. **A font with the right tables**, so diacritics attach above letters that already carry two or three dots.

When any of the three is missing, you get disconnected letters (`م ر ح ب ا` instead of `مرحبا`), reversed word order, or vowel marks sitting on top of dots. All three are configuration, not aesthetics.

## The web

### Direction and language

Set both, on the root or on the block:

```html
<html lang="ar" dir="rtl">
```

```html
<p lang="ar" dir="rtl" class="arabic-body">الخط العربي فن يجمع بين الهندسة والروح.</p>
```

`dir="rtl"` sets direction; `lang="ar"` tells the browser which shaping and font fallback rules to use. Setting only one is a common half-fix.

For mixed content, use `dir="auto"` on user-generated blocks, and keep Latin runs in their own element so the bidi algorithm does not reorder punctuation unexpectedly.

### CSS that works

```css
.arabic-body {
  font-family: "Noto Naskh Arabic", "Amiri", serif;
  font-size: 1.15rem;      /* Arabic looks smaller than Latin at equal size */
  line-height: 1.85;       /* room for ascenders, descenders and diacritics */
  letter-spacing: 0;       /* critical: any tracking breaks the joins */
  text-align: right;
}

.arabic-heading-kufic {
  font-family: "Noto Kufi Arabic", "Kufam", sans-serif;
  font-weight: 700;
  line-height: 1.4;
  letter-spacing: 0;
}

.arabic-nastaliq {
  font-family: "Gulzar", "Noto Nastaliq Urdu", serif;
  line-height: 2.3;        /* cascading words need vertical space */
  letter-spacing: 0;
}
```

| Property | Rule | Why |
| --- | --- | --- |
| `letter-spacing` | Always `0` | Positive tracking breaks cursive joins; the word shatters into isolated glyphs |
| `line-height` | 1.7–2.0 for Naskh, 2.2+ for Nasta'liq | Diacritics and descenders collide otherwise |
| `font-size` | ~10–15 % larger than the paired Latin size | Arabic has a smaller visual x-height inside the same em box |
| `text-align` | `right`, or `start` with `dir="rtl"` | Prefer logical properties |
| Margin and padding | Logical properties: `margin-inline-start`, `padding-inline-end` | Physical left/right properties break in RTL |
| `font-feature-settings` | Leave defaults; enable `"liga"`, `"calt"` only if the font needs it | Shaping features are on by default in browsers |
| Icons and chevrons | Mirror directional ones | A right-pointing arrow means "forward" in RTL too, but a "back" chevron must flip |

Use logical CSS properties throughout: `margin-inline`, `padding-inline`, `inset-inline-start`, `border-start-start-radius`. That is the difference between a layout that mirrors cleanly and one that needs a second stylesheet.

Fonts: load with `font-display: swap`, and self-host WOFF2 if privacy or offline use matters. See [offline HTML to PDF](../offline-html-to-pdf/SKILL.md) for subsetting, and note that Latin-first font stacks silently fall back to whatever Arabic face the system has.

## Adobe Illustrator, Photoshop and InDesign

Western installations often ship with the Middle Eastern text engine disabled, which is why Arabic arrives disconnected and left-to-right.

**Illustrator**

1. Edit → Preferences → Type. Enable **Show Indic Options** (older versions) or **Middle Eastern and South Asian options**.
2. Paragraph panel menu → **Middle Eastern and South Asian Single-line Composer** (or **Every-line Composer**).
3. Set the paragraph direction to right-to-left with the paragraph direction buttons.

**Photoshop**

1. Edit → Preferences → Type → Text Engine Options → **World-Ready Layout**, then restart.
2. Paragraph panel menu → **World-Ready Layout**, then the right-to-left paragraph direction button.

**InDesign**

1. Paragraph panel menu → **Adobe World-Ready Paragraph Composer**.
2. Character panel → OpenType: enable **Contextual Alternates**, **Discretionary Ligatures**, **Diacritic Positioning**.
3. Use paragraph styles with the RTL direction stored in the style, not applied by hand per frame.

A note on composition: Tasmeem, the plug-in that could stack Thuluth and Diwani properly, was discontinued in 2021. Plan composed calligraphy as artwork, not as live text.

## Microsoft Word and PowerPoint

1. File → Options → Language → add **Arabic** under Office authoring languages.
2. Restart Office. Two direction buttons appear in the Paragraph group.
3. Use **Right-to-Left Text Direction**, not right alignment. Alignment moves the text block; direction changes the logical order, so a full stop or a bracket lands at the correct end.
4. Set the complex-script font separately: the Latin font field does not apply to Arabic runs. In Word this is under Font → Advanced, or via the **Complex scripts** font in a style.
5. For numbers inside Arabic text, check how they render: Word may use Western digits where the document expects Eastern Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩).

## Figma and Canva

- **Figma:** set `dir` per text layer in Type settings, and prefer styles for repeated RTL text. Automatic layout mirrors when the frame direction is RTL; check each auto-layout child, since a nested LTR frame will not flip.
- **Canva:** switches to RTL when Arabic is typed, and its font list includes several Arabic-capable families. Uploads via Brand Kit must be `.ttf` or `.otf`, and the licence must allow the use.

Both tools shape text with the same engines as browsers, so a font that renders correctly in a browser generally renders correctly here. If it does not, suspect the font's OpenType tables rather than the tool.

## Pairing and hierarchy

Pair Arabic and Latin faces that share stroke contrast and skeleton, not faces that are both popular.

| Look | Arabic | Latin companion |
| --- | --- | --- |
| Modern product UI | Noto Kufi Arabic, IBM Plex Sans Arabic | Inter, IBM Plex Sans, Roboto |
| Geometric brand | Kufam, Cairo | Poppins, Montserrat, Futura |
| Editorial and literature | Amiri, Noto Naskh Arabic | Georgia, Merriweather, Crimson Pro |
| Cultural poster | Reem Kufi, Katibeh | Playfair Display, Cinzel |
| Informal or culinary | Aref Ruqaa, Rakkas | Lora, and a script face used sparingly |

Sizes:

- **Display, 28 px and up:** Kufic or calligraphic display faces.
- **Subheads and navigation, 16–24 px:** Kufi, or a Naskh/Kufi hybrid.
- **Body, 15–18 px:** Naskh only. Diwani, Thuluth and heavy Kufic fail beyond two lines.

## Troubleshooting table

| Symptom | Cause | Fix |
| --- | --- | --- |
| Letters disconnected and in reverse order | No RTL shaping: wrong composer, or `dir` missing | Enable the world-ready composer in Adobe; set `dir="rtl"` and `lang="ar"` on the web |
| Empty boxes or tofu | The font lacks those characters | Switch to a wide-coverage face (Noto Naskh Arabic, Scheherazade New) |
| Vowel marks overlap dots | Missing `mark`/`mkmk` anchors, or tight line height | Enable diacritic positioning; raise `line-height` to 1.8 or more |
| Words break apart on hover or animation | A transition applies `letter-spacing` | Force `letter-spacing: 0` on Arabic selectors |
| Arabic looks smaller than the Latin next to it | Different vertical proportions inside the em box | Raise the Arabic size by 10–15 % |
| Numbers appear in the wrong order in mixed text | Bidi resolution of digits and punctuation | Wrap the number in its own element, or use `dir="ltr"` on numeric runs |
| Text renders correctly in the browser, wrongly in a PDF | The PDF was generated without embedding a shaping-capable font | Embed the font, and generate with a tool that shapes Arabic; see [Arabic and offline PDF](../arabic-and-offline-pdf.md) |
| Justified text has huge gaps | Justification by word spacing | Use kashida-aware justification or left-align (right-align) instead |

## Unicode ranges and subsetting

For `@font-face` `unicode-range`, the blocks that matter. The authoritative lists are the [Unicode code charts](https://www.unicode.org/charts/) — the [Arabic chart, U+0600–U+06FF](https://www.unicode.org/charts/PDF/U0600.pdf) is the one you will open most — and the [Unicode Character Database](https://www.unicode.org/Public/UCD/latest/). For bidirectional text, the rules the browser follows are in [UAX #9](https://www.unicode.org/reports/tr9/), which is why an unmarked number inside an Arabic sentence can end up on the wrong side:

| Block | Range | Contains |
| --- | --- | --- |
| Arabic | `U+0600–U+06FF` | The 28 letters, diacritics, Arabic-Indic digits, `،` `؛` `؟` |
| Arabic Supplement | `U+0750–U+077F` | Extended letters for African and Asian languages |
| Arabic Extended-A | `U+08A0–U+08FF` | Quranic annotation marks and regional orthographies |
| Arabic Extended-B | `U+0870–U+089F` | Additional Quranic and African letters |
| Arabic Presentation Forms-A/B | `U+FB50–U+FDFF`, `U+FE70–U+FEFF` | Legacy positional forms; modern engines shape dynamically and rarely need them |
| Arabic Mathematical Alphabetic Symbols | `U+1EE00–U+1EEFF` | Rare; skip unless required |

Subset to what the document uses, but include the diacritics, or the text loses its vowel marks. Subsetting tools and a worked example are in [offline HTML to PDF](../offline-html-to-pdf/SKILL.md) and its `subset_font.sh`.

Three practical notes on ranges:

- Cover `U+0600–U+06FF` in full rather than picking characters: the block also holds the Arabic-Indic digits, the comma, semicolon and question mark, and the tatweel used for kashida.
- Add `U+0750–U+077F` and `U+0870–U+08FF` if the text is Qur'anic, African or South Asian; missing marks there render as boxes rather than as "slightly wrong".
- Do not subset a Nasta'liq face by codepoint alone. Its shaping pulls in glyphs through OpenType lookups, so a codepoint-complete subset can still break a word; test with the words the page actually contains.

## From type to vector lettering

When the job needs Jali Thuluth, interlocking square Kufic or an exact architectural shape, no font will do it. The workflow that produces good results:

1. **Set a base.** Type the phrase in a structurally accurate face: Amiri for a Naskh or Thuluth base, Aref Ruqaa for Ruq'ah, Noto Kufi Arabic for Kufic. Enable stylistic alternates and contextual ligatures.
2. **Convert to outlines** (`Ctrl+Shift+O` / `Cmd+Shift+O`) and keep a copy of the live text layer for later edits.
3. **Ungroup and stack.** Words can be raised or lowered (*tarkib*) to build tiers, matching the way a calligrapher fills a frame.
4. **Extend kashidas by moving points**, never by scaling horizontally: horizontal scaling thins every vertical stroke and instantly looks wrong.
5. **Place diacritics and fillers** to balance counters, without covering the letter skeleton. This is the step that separates convincing work from pasted ornament.
6. **Check the reading order** with someone who reads the script. Composed lettering fails most often on legibility, not on beauty.

For square Kufic, draw on a grid: define the cell size, keep strokes and gaps equal, and construct each letter inside whole cells. An algorithm or a grid template beats eyeballing.

Sources and checks: distilled in January 2027 from an external draft guide, with the software paths and CSS rules kept as the draft states them and the composition notes corrected (Tasmeem discontinued in 2021; no Thuluth or Diwani family on Google Fonts or in SIL's catalogue). The Unicode block table, the charts and UAX #9 references were checked against the Unicode Consortium's published pages in January 2027; the chart PDFs themselves were not opened here. Source-only review: no application was configured and no page was rendered here, so menu names in particular may differ slightly by version — the behaviour described is the part that is stable.
