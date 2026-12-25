# Native UI consolidation, hierarchy and visual elegance

Project-independent guidance for reviewing and tidying an Android (Jetpack Compose) interface, distilled from a three-round design critique of one Arabic/English learner app. Use it as a checklist and a pattern library when consolidating a screen set, not as a verdict on any specific project. The source critique was source-based (no rendered screenshots), so every visual claim below is a hypothesis to confirm on a device.

[Native UI and device checks](native-ui-and-device-checks.md) covers the screen-ownership and adaptive-layout method that frames this review. The [visual-review guide](../../design-and-documents/visual-review.md) covers identity, accessibility and handoff.

<!-- Original source metadata
title: Native UI consolidation, hierarchy and visual elegance
source: distilled from a 3-round Android Compose design critique (Mukhtabir-style learner UI), December 2026; not re-tested on a device here.
-->

## When to use this guide

- You are about to consolidate a screen set that has grown "one more card" per request.
- A reviewer says the screens feel flat, busy, or that "everything looks the same and nothing looks tappable."
- You want reusable components and tokens before another feature is added on top.

## Review method (carry this into every round)

- **Source-based first, device-confirmed second.** Read the theme, shared components and each screen. Mark every visual claim as a hypothesis; confirm on a device before acting on depth, contrast or wrapping.
- **Round it.** Do a first pass (hierarchy, consolidation, consistency, accessibility), then ask for "more items" twice. Each round widens the surface (first the home and shared chrome, then a screen family, then the launch and long-tail screens).
- **Record each decision as applied or deferred, with the reason.** A deferred item should not be reopened in the next round. Keep a one-line log of "owner's call" decisions.
- **Separate the token/component work from the screen work.** Fix spacing scale and selection colour once, in shared components, so every screen improves without being touched.
- **Distinguish computed claims from measured ones.** A light-palette depth observation derived from colour tokens is not a measurement; label it and verify on hardware.
- **One journey at a time.** Review a core journey end to end before generalizing a pattern to the rest of the app.

## Visual hierarchy

- **One H1 per screen.** If the greeting and the hero title use the same size, demote the greeting to a one-line secondary label beside the refresh/action icon. Keep the hero as the page's owner.
- **Mind a flat small-end type scale.** When the default font reports `supportsAppFontWeights = false` (as Amiri does), every heading and label renders Normal weight, so size and colour do the work. Either ship a real bold for `title*`/`headline*` only (keeping `FontSynthesis.None` and the old-Android fallback intact), or widen the title steps and lean on colour roles (`onSurface` for primary, `onSurfaceVariant` for secondary).
- **Don't use the accent colour for neutral numbers.** Plain counts use `onSurface`; reserve the accent for actionable values. A page of accent-coloured tiles reads as "everything is a button."
- **Give grouping a ratio.** If the between-block gap equals the in-block gap, borders do all the grouping. Add a page-level gap roughly twice the in-block gap so proximity carries meaning. This is independent of a tight "Default/Compact" density rule — it adds rhythm without loosening cards.

## Consolidation

- **Collapse duplicate routes.** If a destination is reachable from the hero, a tab, a drawer row and three text buttons, keep one primary path and delete the rest. A drawer should hold *secondary* destinations, not duplicate the tab bar.
- **Show each fact once.** Filter selection, mode label or question count repeated in a card title, a subtitle, chips and a start-panel line is echoed state. Prefer chips plus a single start-panel summary.
- **Replace loose text buttons with one strip.** A row of streak / due / mistakes / fragile is more scannable as tappable stat chips (a "Today strip") than as sentences and a separate card.
- **Cut operator/vanity tiles.** Metrics that describe the catalog/bank rather than help the learner (totals, verified/unverified counts) belong in an admin or library header, not on the learner home. Keep actionable tiles (mistakes, fragile, seen, bookmarks).
- **Prefer accordions over a wall of cards.** Six identical bordered cards compress to two or three with a one-line summary. Move the most useful accordion (e.g. exams when present) above the rest.
- **Collapse setup into stages.** Mode + Count → Scope (book/categories/tags as label-value-chevron rows) → Refine → pinned Start. Present scope as rows, not outlined buttons.
- **Lead results with the headline.** Score → insights → actions → review list. Reuse one progress ring as the headline instead of four same-weight tiles; accuracy and score usually say the same thing.
- **Make breakdowns the action.** A per-category breakdown list is the same data as a category button stack; make each row tappable ("Practice this category") and delete the duplicate buttons.

## Consistency

- **Selection must not look like action.** A selected chip or segment uses a tonal fill (e.g. `secondaryContainer`) with a check icon; a solid primary fill is reserved for CTAs (Start/Next). Active-filter chips should be quiet, input-style tonal chips with a remove icon, not rows of solid pills.
- **Status is not plain text.** Plan state, exam status, save state, "acknowledgement required", "resume" — render these with a tonal status chip (kind + optional icon), not recoloured `Text`. Add a small `AppStatusChip` and use it everywhere; bare live-region `Text` belongs in `AppStatus`-style components too.
- **One depth language.** Pick flat-plus-border for static cards, reserve fill for the hero and the pinned action panel, and let ripple + chevron signal tappability. Don't give every list card a full-strength outline.
- **Route shapes through the design system.** Components that call `MaterialTheme.shapes.*` directly bypass the app's `AppShapes`. Route them back so radius changes stay consistent.
- **Unique glyph per row in a section.** Within one drawer/list section, distinct rows should not share an icon. Give each destination its own glyph, especially a "downloads"-style row that currently borrows another's.
- **Unify metadata display.** Don't repeat "Verified" on every card or separate values with bare whitespace; use chips or "·" separators and show only the exception (e.g. the unverified case).
- **Titles in the bar, brand on home only.** Pushed/tab screens should put their own title in the top bar and drop the duplicate 26sp heading below. That reclaims vertical space and removes the double-up.
- **One dismiss affordance on sheets.** A sheet that shows ✕ *and* a "Done" button only needs ✕ when nothing needs confirming.
- **Consistent refresh.** Standardize on an icon plus pull-to-refresh; don't mix a filled "Refresh" button on one screen, an icon on another, and a text button on a third.
- **Consistent type scale across launch screens.** First-launch, setup and login should share one scale; a setup title at 30sp next to a 19sp login title reads as inconsistency.

## Accessibility baseline

- Keep ≥48dp touch targets, a 13sp metadata floor, RTL mirroring and wrapping at 200% text.
- Real heading semantics on titles; content descriptions on map previews and glyph buttons; TalkBack order on cards once they become tappable.
- If you weaken a clickable-card border, keep a chevron so the boundary isn't the only affordance.
- Directional icons must mirror in RTL.

## Proposed shared components (extract by divergence, not line count)

Extract a reusable piece when two or more screens have already drifted, not merely to save lines. The guide's own rule is "avoid abstractions justified only by line counts" — a slot-based reader is justified by three readers that have already diverged in behavior.

| Component | Purpose | Replaces |
| --- | --- | --- |
| `AppStatusChip` | Read-only tonal status (INFO/SUCCESS/WARNING/ERROR/NEUTRAL) | Plain status `Text` on exams, packs, history, planner |
| `AppNavRow` / `AppNavGroup` | Clickable list row with chevron and dividers | Three private copies of the same row (home link, profile row, admin rows) |
| `AppSelectRow` | Label, current value, chevron that opens a picker | Outlined picker buttons in setup, planner, server setup |
| `AppConflictPanel` | Local-vs-server conflict with a comparison, one recommended action, destructive in danger tone | Three equal outlined buttons (Refresh / Keep draft / Use server) |
| `AppSegmented` | Two-to-four mutually exclusive modes | Manual/File toggle, download-path choice |
| `TodayStrip` | Tappable stat chips on home | Loose buttons and count sentences |
| `EmptyState` v2 | 48dp icon in a tinted circle, title, message, optional action; purposeful first-run copy | Generic inbox empties |
| `AppProgressHeadline` | Ring + one summary line + secondary stats | Four same-weight result tiles |
| `QuestionReader` | One reader with slots (header, language, case, stem, media, choices, confidence, explanation) | Three hand-built readers that have already drifted |

`QuestionReader` must keep caller-owned rules: case before question, frozen/withheld results, exam/recall reveal rules, no correctness animation, announced outcomes. A shared reader also fixes drift such as a full bottom-sheet question map in one place and an `AlertDialog` in another, or confidence chosen after answering in one flow and before answering with a hidden preset in another. Whether a silent default confidence value is acceptable is a product decision, not a layout one.

## Charts

- Label axes. Draw min/max at the left edge and first/last dates under the plot; a line chart with five unlabeled gridlines and a dot at every point looks "beaded" over 90 days.
- Draw markers only for the last and the selected point once there are more than ~14 points; keep tap-to-inspect and a daily-values table as the accessible equivalent.
- Pad the line y-range (~5%) and clamp to 0–100 for percentages; bars keep a zero baseline. A 55–70% accuracy trend flattened to start at 0 hides the signal.
- Size the primary trend chart taller (≈160dp) than secondary charts (90–120dp).

## Cross-cutting patterns to apply

- Use one component for loading, error-with-Retry, and content. A failed load must never look like an empty list.
- Show one notice at a time; keep progress indicators from shifting layout; keep the main action in reach.
- Say why an action is unavailable instead of hiding it or ignoring taps.
- Make a whole card/row the tap target; replace per-row "open details" text buttons with one tappable surface.
- One conflict panel with a recommended action and a danger-tone destructive choice; never three equal buttons where one overwrites the server and another discards the draft.
- Standardize multi-select on one searchable picker; a wall of chips becomes unusable with a large taxonomy.
- Purposeful empty states: "Tap the bookmark on any question" plus a Browse action, not a generic inbox.
- Leading icon + ring/percent + mode chip + date as secondary text + chevron makes history rows scannable; open the same Results screen for detail rather than expanding inline.
- Reclaim vertical space: drop the duplicate top-bar title; inline profile details instead of hiding them behind a collapsed accordion.
- Regroup settings to match contents (Lists / Practice / Feedback) and merge a spread-out Appearance section; show a live sample question so reading-width changes are visible.
- Merge overlapping lists (weak categories *is* mastery sorted by accuracy) into one weakest-first list with an inline action per row.

## Phased plan template

Batch changes so you run as few builds as possible. Order by dependency: tokens/components first, screens second, the larger reader consolidation third, launch screens and palette last.

| Phase | Scope | Why first/now |
| --- | --- | --- |
| 0 | Spacing token, selection/action colour, status chip, nav row, empty-state v2 | Touches every screen through shared components; no screen changes yet except chip colours |
| 1 | Home (hero, Today strip, ≤3 accordions), Results (ring headline), Bookmarks cleanup | Largest day-to-day improvement, mostly shared components |
| 2 | Practice setup, session header, Library toolbar, Analytics grouping + chart axes, Settings, drawer | Small, independent, screen-level |
| 3 | Planner reorder, History scannable rows, Offline slim cards, Master-exam chips | Needs device testing |
| 4 | Shared `QuestionReader` + one map/finish container | Consistency and fewer divergent bugs |
| 5 | Launch-screen consistency, palette warmth, reading-surface depth | Re-audit contrast after |

## Verification checklist (device evidence)

Capture, where execution is authorized, for each observation: exact viewport, platform/API, font scale, locale, theme.

- Themes: System light, Dark, Contrast, one accent.
- Locales: Arabic (RTL) and English.
- Text scale: 1.0, 1.3, 2.0.
- Spacing: Default and Compact.
- Widths: phone, and wide layouts above 600dp and 900dp.
- Screens: home, setup, a question in each mode, results, library, bookmarks, analytics, planner, history, downloads, a master-exam list and attempt, login, server setup.

Confirm specifically: light-mode reading surfaces are darker than the page (computed claim); the back-bar title duplicates the page heading; static intro copy; a "Sign in" heading equals its button label; history expansion does not already open a sheet at narrow widths; learners can see content/coverage metrics under their role.

## Open decisions to raise with the owner

- Accept a page-gap token alongside "Default/Compact stay tight," or evaluate a Comfortable profile first?
- Ship a real bold for headings (APK-size cost) or keep hierarchy through size/colour only?
- Should offline/master modes keep a silent default confidence, and should ordinary exam mode hide confidence while master shows it?
- Should verified/unverified and coverage metrics be visible to learners at all?
- Remove home/library/practice/bookmarks from the drawer now that the tab bar carries them?
- Keep all 18 themes, group them, or retire novelty themes?
- Warm the light `outlineVariant` (needs web/PDF agreement)?
- Merge "mistakes" and "fragile" into one review notebook, or keep separate?
- Is three diverged readers enough to justify a shared `QuestionReader`?
- Set a version cutoff for removing a legacy restored-navigation route?
