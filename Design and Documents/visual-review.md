# Review visual design and accessibility

## Review representative states

Choose a core journey and capture default, empty, loading, failed and populated states. For adaptive screens, review normal and wider layouts, large text, RTL, keyboard or input method, light/dark theme, and task-specific variations like offline or demo. Record exact viewport, platform, font scale and other conditions for each observation.

Review visual hierarchy, alignment, readable density, navigation clarity and error recovery. Connect each issue to the task it affects. Check keyboard focus order and visibility on the web, accessible names and alternatives, contrast, reflow and behavior at relevant magnifications. On native screens, review interaction and exposed semantics, then verify spoken accessibility separately if that is part of acceptance. [WCAG 2.2](https://www.w3.org/TR/wcag/) · [W3C reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow)

## Trace visual identity across surfaces

Inventory the logo palette and shape, theme accents, icons, semantic status roles, script-specific fonts, and printed exports. Check whether user-selectable accents compete with error, expiry or availability cues. Keep semantic meaning stable across themes by pairing colors with text or distinct icons. Inspect transitions and component changes across related screens, including navigation speed and scroll behavior. Review the Arabic and Latin fallbacks together where both scripts appear.

## Keep a usable design system

Name shared tokens and components by role. Document state changes, visual hierarchy, input/keyboard interactions, RTL behavior, limits and empty/error copy with examples. Keep variants related to the user need, such as a compact row and a detailed view. Preserve feature behavior and representative data when making a visual revision.

A handoff should include the target journey, component states, source of truth, spacing/type rules, strings and acceptance conditions. When synthesizing interviews or usability notes, keep raw observations traceable and distinguish them from design conclusions. Review one journey at a time before generalizing a pattern.

Project sources include [ShiftReport design catalog](../../IT%20Projects/ShiftReport/docs/reference/design-catalog.md), [Mukhtabir theme guidelines](../../IT%20Projects/Mukhtabir/frontend/docs/guides/theme-guidelines.md) and [visual QA checklist](../../IT%20Projects/Mukhtabir/frontend/docs/verification/visual-qa-checklist.md), [Lects Android design notes](../../IT%20Projects/Lects/docs/android-design.md), and the [design toolkit](Design%20Toolkit/README.md).

## Choose a design workflow

| Task | Reference |
| --- | --- |
| Review the hierarchy and interactions of a screen | [Design critique](Design%20Toolkit/skills/design-critique/SKILL.md) and [accessibility review](Design%20Toolkit/skills/accessibility-review/SKILL.md) |
| Specify tokens, variants, states and acceptance details | [Design system](Design%20Toolkit/skills/design-system/SKILL.md) and [developer handoff](Design%20Toolkit/skills/design-handoff/SKILL.md) |
| Produce labels, instructions and recovery messages | [UX copy](Design%20Toolkit/skills/ux-copy/SKILL.md) |
| Plan interviews or turn observations into findings | [User research](Design%20Toolkit/skills/user-research/SKILL.md) and [research synthesis](Design%20Toolkit/skills/research-synthesis/SKILL.md) |
