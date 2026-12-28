# Bilingual RTL/LTR guidance

Use this reference when implementing MIYAAR in Arabic, English, or mixed-language interfaces. The preset supports both directions; it does not make one direction a universal layout rule.

## Language and direction

- Set `lang` on the document or section and `dir="rtl"` or `dir="ltr"` on the appropriate container. Do not rely on CSS alone to communicate language to assistive technology.
- Keep English sections explicitly LTR inside an Arabic RTL page when that improves reading. Use the same rule for any other mixed-language content.
- Use logical CSS properties such as `margin-inline`, `padding-inline`, `inset-inline`, `border-inline-start`, and `text-align: start` or `end`. Avoid left/right properties when the layout should mirror.
- Check reading order, action placement, tab order, icon direction, and toast placement in the rendered direction. The Arabic source's right/start convention is a preset rule, not a reason to hardcode every screen.

## Mixed content and bidi

- Isolate phone numbers, URLs, card codes, dates with mixed scripts, and other LTR identifiers inside RTL text with `<bdi>` or an appropriate `unicode-bidi: isolate` rule.
- Do not reverse numbers or punctuation merely to make them look aligned. Check the actual rendered string with the chosen font.
- Avoid letter-spacing on Arabic text; it can disrupt shaping and readability. Recheck line breaks when switching font families.

## Fonts

The source uses itf Qomra Arabic and names IBM Plex Sans Arabic as a free fallback. No font binary is bundled. Load a licensed font through the target project's normal mechanism, wait for it to load, and test Arabic shaping and wrapping with that exact font. The `[data-font="ibm"]` CSS rule changes only the font-family variable; it does not activate the anomalous IBM color mode.

## Responsive and accessibility checks

Test Arabic and English strings of different lengths at mobile, tablet, and desktop widths. Check 200% zoom, keyboard-only operation, visible focus, contrast in both themes, field errors, tabs, buttons, and notices. The 1023px and 639px CSS thresholds are implementation defaults, not extracted source breakpoints.

Static token validation cannot prove correct shaping, wrapping, focus behavior, or screen-reader output. Record browser, device, font, and assistive-technology checks separately from checks that were only inspected in source.

See [verification.md](verification.md) for the review checklist and [source.md](source.md) for font and extraction limitations.
