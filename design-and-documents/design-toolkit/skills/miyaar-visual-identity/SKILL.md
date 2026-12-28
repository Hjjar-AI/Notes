---
name: miyaar-visual-identity
description: Apply the MIYAAR (معيار) Syrian digital design system to Arabic RTL and English LTR interfaces, service portals, dashboards, and HTML prototypes. Use when the user requests معيار, MIYAAR, or this specific Syrian visual identity. Use the extracted Figma tokens, component variants, and usage rules to build or review consistent interfaces; not for a generic or government-endorsed design standard.
---

# MIYAAR — معيار

MIYAAR is a specific Syrian visual identity preset, not a generic design system or a government-issued standard. Use its source-backed values only when that identity is the requested brief. For a neutral design system, use the [design-system skill](../design-system/SKILL.md) instead.

Read [source.md](references/source.md) before first use for provenance, extraction scope, source anomalies, attribution, and the unresolved license evidence. Do not claim government endorsement or invent missing assets.

## Confirm the brief

Identify the artifact, framework, languages and directions, theme, and whether the exact MIYAAR identity is required. Default Arabic sections to `lang="ar" dir="rtl"` and English sections to `lang="en" dir="ltr"`; use light theme unless the brief requests dark mode. Reuse the target project's architecture rather than assuming this library's folder layout.

## Workflow

1. **Load the preset, not the whole extract.** Copy or embed [miyaar-tokens.css](assets/miyaar-tokens.css) through the target project's normal CSS mechanism. Select `data-theme="dark"` for dark mode and `data-font="ibm"` for the free fallback font. The CSS does not bundle or fetch fonts.
2. **Find only the needed reference.** Search [components.json](references/components.json) by component name and read its description, variants, and usage notes. Use [button-geometry.json](references/button-geometry.json) for button measurements. Avoid loading all token JSON when a focused CSS search is enough.
3. **Choose the right token layer.** Use component tokens for component states, semantic tokens for page surfaces and text, and primitives for foundations. Never infer colors from screenshots. Examples: `--miyaar-semantic-background-page`, `--miyaar-semantic-text-primary`, and `--miyaar-semantic-border-default`.
4. **Apply typography and effects.** Use [styles.json](references/styles.json) for 36 text styles and 10 named effects. Use the Typography variables for device-aware size and line-height. Match Regular 400, Medium 500, and Bold 700. Keep brand accents restrained and hierarchy clear.
5. **Implement real interactions.** A Figma variant is a visual specification, not executable behavior. Use semantic HTML and keyboard support: links navigate, buttons perform actions, and labelled fields expose errors and helper text. Use logical CSS properties for RTL/LTR. See [bilingual.md](references/bilingual.md).
6. **Review components and accessibility.** Follow [components.md](references/components.md), then check mobile and desktop layouts, theme contrast, focus visibility, Arabic shaping and wrapping with the actual font, buttons, tabs, field errors, and notices. Use [accessibility-review](../accessibility-review/SKILL.md) for the broader audit.
7. **Verify and report.** Run [verification.md](references/verification.md). Distinguish static token checks from browser, device, font, and assistive-technology checks that were not run. Preserve attribution in project source notes.

## Source component rules

- **Buttons:** one primary action per group/view. In the Arabic MIYAAR pattern, place the primary action at the right/start and pair it with secondary, outlined, or link actions; implement direction with logical properties and verify the actual layout. Respect Default, Hover, Focused, and Disabled states. Standard text-button heights are XL 60, LG 48, MD 44, SM 32, and XS 26px. Small variants may need a larger invisible hit area; distinguish accessibility adjustments from source measurements.
- **Cards:** one topic, a clear title, a short description, and one main action. Keep equal-height grids. Use Border/subtle for static cards and shadow-300 for clickable cards. Avoid nested interactive targets.
- **Service cards:** show duration, fee, and application channel; use one primary action and a secondary details link. Use three columns on large screens and one on mobile where appropriate, adapting breakpoints to the target project.
- **Inputs:** use a concise visible label and helper text for requirements or the specific error. Respect Default, Focused, Typing, Active, Disabled, and Destructive states. Keep phone numbers, URLs, and codes LTR inside RTL forms where appropriate.
- **Tabs:** use 2–6 short labels, with the first tab at the right in Arabic. Line or Pill styles are for related views, not sequential steps. Implement tab semantics and keyboard navigation.
- **Tags:** use at most two words and consistent semantic meanings for Gray, Green, Primary, Red, Yellow, Gold, and Blue. Do not convey status only with color.
- **Toast:** use after an action at the reading-start edge, with a 2–4 word title and one-sentence description. Dismiss ordinary notices after about six seconds; retain errors until closed. Use a persistent alert or modal for information that must be read.
- **Private masters:** dot-prefixed or marked-private components are implementation internals, not recommended end-user components.

## Missing components and assets

The verified inventory covers accessible pages, not all 36 advertised components. For a missing component, inspect an original Figma node with appropriate tools or explicitly label a compatible adaptation. Never claim invented layouts, breakpoints, or behavior were extracted. Retrieve original icons/logos only when needed for the requested artifact; do not substitute unrelated emoji. The icon page has 1,247 component sets; the detailed inventory samples its first 50, not the full library. No font binaries, logos, icons, illustrations, or original Figma file are bundled.

## Regenerate and verify

From this skill folder, run the read-only check:

```bash
python3 scripts/build_tokens.py --check
```

To review generated output without changing the package, choose temporary paths:

```bash
python3 scripts/build_tokens.py --css-output /tmp/miyaar.css --json-output /tmp/miyaar-resolved.json
```

The default command regenerates `assets/miyaar-tokens.css` and `references/tokens-resolved.json`. Read [token-model.md](references/token-model.md) before changing modes or aliases. Preserve variables, aliases, IDs, and mode names. Raw evidence is [tokens.json](references/tokens.json); resolved output is [tokens-resolved.json](references/tokens-resolved.json). Keep the Qomra palette when changing font family as described in source.md; do not activate the anomalous IBM color mode blindly.

See [verification.md](references/verification.md) for checks and limits, and [design-handoff](../design-handoff/SKILL.md) when producing an implementation specification.

Source: MIYAAR by obeida amin; extracted 2026-10-18. See [source.md](references/source.md) for attribution, license evidence, and extraction limits.
