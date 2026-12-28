# Component rules

Use this reference with the [skill entrypoint](../SKILL.md). The structured source inventory is [components.json](components.json); extracted button measurements are in [button-geometry.json](button-geometry.json). A variant in the inventory is a visual specification, not executable behavior.

## Inventory coverage

The accessible copy contains nine inventoried pages and detailed material for Button (480 variants), Card, Service Card, Input, Input / Label, Tabs, Tag, Toast, private masters, flags, and payments. The icon page has 1,247 component sets, but only its first 50 have detailed inventory in `components.json`. Do not claim all 36 advertised components or all icons were extracted as implementation-ready assets.

## Buttons

- Use one primary action per group or view; pair it with secondary, outlined, or link actions when needed.
- The Arabic source pattern places the primary action at the right/start. Implement direction with logical CSS properties and verify the rendered order rather than hardcoding left/right.
- Respect Default, Hover, Focused, and Disabled states. Icon-only and RTL variants need accessible names and explicit behavior.
- Extracted text-button heights are XL 60, LG 48, MD 44, SM 32, and XS 26px. Widths depend on content; do not copy the sample widths as fixed layout rules.
- Small visual variants may need a larger invisible hit area. An accessibility adjustment is not a source measurement.

## Cards and service cards

- A card covers one topic with a clear title, short description, and one main action. Keep equal-height grids and consistent internal order.
- Use Border/subtle for static cards and shadow-300 for clickable cards. Avoid nested interactive targets and more than the intended links or buttons.
- A service card shows duration, fee, and application channel, with one primary action and a secondary details link. Use a responsive grid appropriate to the target project.

## Inputs and labels

- Use a concise visible label; helper text explains requirements or the specific error.
- Respect Default, Focused, Typing, Active, Disabled, and Destructive states. Associate labels, helper text, and errors programmatically.
- Keep phone numbers, URLs, card codes, and similar identifiers LTR inside RTL forms where appropriate.
- Private base layouts and label masters are implementation internals, not end-user components.

## Tabs, tags, and feedback

- Tabs switch related views, not sequential steps. Line and Pill are visual styles; implement tab semantics, focus order, and keyboard navigation. In Arabic, the first tab starts at the right.
- Tags are short status or category labels. Use consistent semantic meanings for Gray, Green, Primary, Red, Yellow, Gold, and Blue, and never convey status only with color.
- Toasts appear after an action at the reading-start edge. Ordinary notices may dismiss after about six seconds; errors remain until closed. Use a persistent alert or modal for information that must be read.

## Missing or private material

For a missing component, inspect the original Figma node with appropriate tools or label a compatible adaptation. Do not invent layouts, breakpoints, icons, logos, or behavior and present them as extracted. Dot-prefixed or marked-private masters are not recommended end-user components.

See [bilingual.md](bilingual.md) for direction and font behavior and [verification.md](verification.md) for review checks.
