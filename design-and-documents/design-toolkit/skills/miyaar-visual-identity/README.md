# MIYAAR visual identity

A self-contained, source-specific preset for the Syrian MIYAAR (معيار) digital design system. It supports Arabic RTL and English LTR interfaces with extracted tokens, component variants, and an offline token compiler. It is not a generic design system or a government-endorsed standard.

[Design toolkit index](../../README.md) · [Main library index](../../../../README.md)

## Start here

- [Skill entrypoint](SKILL.md)
- [Source, extraction scope, attribution, and license evidence](references/source.md)
- [Token model](references/token-model.md)
- [Component rules](references/components.md)
- [Bilingual RTL/LTR guidance](references/bilingual.md)
- [Verification and limits](references/verification.md)

## Package contents

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Skill routing and end-to-end workflow |
| `assets/miyaar-tokens.css` | Generated light/dark and responsive CSS variables |
| `references/tokens.json` | Raw Figma variable extract; 750 variables |
| `references/styles.json` | Collections, 36 text styles, and 10 effects |
| `references/tokens-resolved.json` | Resolved values for six theme/device combinations |
| `references/components.json` | Accessible component inventory and variant notes |
| `references/button-geometry.json` | Extracted button measurements |
| `scripts/build_tokens.py` | Standard-library token validator and CSS/JSON generator |
| `openai.yaml` | Optional platform manifest; review its product and invocation policy before adoption |
| `assets/icon.svg` | Neutral placeholder required by the manifest, not an official MIYAAR logo |

The manifest is not activated by this library. Replace the placeholder icon with an authorized asset and review `allow_implicit_invocation` before using the manifest in a target product.

## Use without assuming a local installation

Copy this folder into the target workspace's skill location, or reference it from this library. Preserve the YAML frontmatter and the relative paths between `SKILL.md`, `assets/`, `references/`, and `scripts/`. Do not overwrite an existing skill with the same name. Adapt only the target project's framework, font-loading mechanism, breakpoints, and source notes; do not present extracted values as universal rules.

The role of this package is the specific MIYAAR identity. For a project-neutral design-system audit, use the sibling [design-system skill](../design-system/SKILL.md).

## Source and license boundary

Credit MIYAAR and obeida amin and link the original resource in project source notes. The supplied source record contains a footer/description license discrepancy; this package preserves that evidence rather than claiming an unambiguous license. Review the terms before commercial redistribution or sale of the library itself. No font binaries, logos, icons, illustrations, or original Figma file are included.

The token builder uses only the Python standard library. Run `python3 scripts/build_tokens.py --check` from this folder, and test generated output on synthetic or authorized project data before using it on a live interface.
