# Review visual design and accessibility

## Review representative states

Choose a core journey and capture default, empty, loading, failed and populated states. For adaptive screens, review normal and wider layouts, large text, RTL, keyboard or input method, light/dark theme, and task-specific variations like offline or demo. Record exact viewport, platform, font scale and other conditions for each observation.

Review visual hierarchy, alignment, readable density, navigation clarity and error recovery. Connect each issue to the task it affects. Check keyboard focus order and visibility on the web, accessible names and alternatives, contrast, reflow and behavior at relevant magnifications. On native screens, review interaction and exposed semantics, then verify spoken accessibility separately if that is part of acceptance. [WCAG 2.2](https://www.w3.org/TR/wcag/) · [W3C reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow)

## Trace visual identity across surfaces

Inventory the logo palette and shape, theme accents, icons, semantic status roles, script-specific fonts, and printed exports. Check whether user-selectable accents compete with error, expiry or availability cues. Keep semantic meaning stable across themes by pairing colors with text or distinct icons. Inspect transitions and component changes across related screens, including navigation speed and scroll behavior. Review the Arabic and Latin fallbacks together where both scripts appear.

## Keep a usable design system

Name shared tokens and components by role. Document state changes, visual hierarchy, input/keyboard interactions, RTL behavior, limits and empty/error copy with examples. Keep variants related to the user need, such as a compact row and a detailed view. Preserve feature behavior and representative data when making a visual revision.

A handoff should include the target journey, component states, source of truth, spacing/type rules, strings and acceptance conditions. When synthesizing interviews or usability notes, keep raw observations traceable and distinguish them from design conclusions. Review one journey at a time before generalizing a pattern.

Project sources include ShiftReport design catalog, Mukhtabir theme guidelines and visual QA checklist, Lects Android design notes, and the [design toolkit](design-toolkit/README.md).

## Choose a design workflow

| Task | Reference |
| --- | --- |
| Review the hierarchy and interactions of a screen | [Design critique](design-toolkit/skills/design-critique/SKILL.md) and [accessibility review](design-toolkit/skills/accessibility-review/SKILL.md) |
| Specify tokens, variants, states and acceptance details | [Design system](design-toolkit/skills/design-system/SKILL.md) and [developer handoff](design-toolkit/skills/design-handoff/SKILL.md) |
| Apply the specific Syrian MIYAAR identity to Arabic RTL or English LTR interfaces | [MIYAAR visual identity](design-toolkit/skills/miyaar-visual-identity/SKILL.md) |
| Review medical or scientific motion, captions, and export | [Medical video style library](medical-animation-style-library.md) |
| Produce labels, instructions and recovery messages | [UX copy](design-toolkit/skills/ux-copy/SKILL.md) |
| Plan interviews or turn observations into findings | [User research](design-toolkit/skills/user-research/SKILL.md) and [research synthesis](design-toolkit/skills/research-synthesis/SKILL.md) |

## Visual identity harmony checklist

Carried over from notes exported on 30 November 2026.

- a project-agnostic method for reviewing whether a UI's visual identity is harmonious — trace every independent color/shape/type source in the app (logo palette, accent/theme system, icon-set palette, semantic status colors, exported/printed surfaces like PDF/reports, typography choices) and check whether they derive from one shared source or are unrelated palettes coexisting
- flag hue collisions between brand/accent colors and semantic status colors (e.g. a selectable theme accent landing on the same hue as an "available" or "error"/"expired" status color)
- check that any export/print surface (PDF, reports) reuses the same semantic colors and brand tokens as the in-app UI rather than its own hardcoded scheme
- check typography for font-family switches within one screen (e.g. a Latin fallback font sitting next to the main script's headline font)
- check whether the logo's distinctive shape motif (e.g. a recurring geometric shape) appears anywhere else in the UI (badges, icon frames) or only on the logo itself
- keep semantic/status colors independent of the brand accent even while unifying everything else, so status meaning never gets tied to a cosmetic theme choice
