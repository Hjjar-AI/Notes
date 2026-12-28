# Source and extraction scope

- Author: obeida amin, https://www.figma.com/@3be1da
- Original: https://www.figma.com/community/file/1693297347612092715/miyaar-design-system
- Inspected copy: https://www.figma.com/design/f8KrowXN13S01Cf7X3XgnJ/MIYAAR-Design-System--Community-
- Extracted: 2026-10-18 with the Figma connector. Values are source observations, not government endorsement.
- Community description advertises 36 components, RTL/LTR, light/dark, website sections and examples.
- Verified in accessible copy: 9 pages, 750 variables (219 Primitives, 24 Typography, 465 Component Colors, 7 Component Radius, 35 Semantic), 36 text styles, 10 effect styles.
- Inventoried UI: Button (480 variants), Card, Service Card, Input, Input / Label, Tabs, Tag, Toast; private masters; flags and payments. Icon page has 1,247 component sets; only the first 50 have detailed inventory in components.json. Do not claim all 36 advertised components or all icons were extracted as implementation-ready assets.
- No font binaries, logos, icons, illustrations or original Figma file are bundled. Retrieve specific nodes through Figma as needed. A copied design remains in the user's Figma account.

## Source anomalies and implementation choices

- Primitives modes: Qomra and IBM Arabic. Many color values differ in IBM mode, including colors becoming white. Preserve raw values in tokens.json. Generated CSS intentionally uses the Qomra palette and switches only font family to IBM Plex Sans Arabic. This mitigation is not an official source correction.
- Typography modes: Desktop, Tablet, Mobile. No numeric breakpoint thresholds were extracted. CSS thresholds 1023px and 639px are implementation defaults; adapt to the target project.
- Font: itf Qomra Arabic; author's stated free fallback: IBM Plex Sans Arabic. Do not bundle Qomra without its license. Recheck wrapping when using fallback.
- Raw tokens retain IDs and aliases. Resolved JSON and CSS cover six theme/device combinations. CSS names prefix collection names to avoid collisions. Numeric FLOAT tokens are emitted in px, which matches extracted sizing tokens; inspect semantic intent before using any numeric token in a unitless CSS property.

## Attribution and license evidence

Credit MIYAAR and obeida amin; link the original resource in project source notes.
At extraction time the page footer displayed CC BY 4.0, while the author's description said free use but prohibited sale, gifting and sale of modified parts. Preserve this discrepancy; do not describe the license as unambiguously permissive.

## Integration note

The supplied extract is retained in this folder as the requested source-specific MIYAAR preset, with attribution and the original source links. This integration does not resolve the license discrepancy or assert government endorsement. Review the terms with the author before commercial redistribution or sale of the library itself. The reusable workflow can be adapted without treating the preset as a universal design standard.
