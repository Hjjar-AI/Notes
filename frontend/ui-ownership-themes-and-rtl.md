---
title: UI Ownership - Themes, RTL, and Async State
---

# UI Ownership - Themes, RTL, and Async State

[Frontend index](README.md) · [Vue design workflow](vue/vue-spa-design-and-delivery.md)

Reusable implementation rules from the Clinic and Mukhtabir UI/review guides. Reuse a working kit and existing API services before introducing another abstraction. File size, repeated selectors or a styling preference alone do not establish a defect.

## Layout and CSS owners

Give the shell ownership of viewport/safe-area budgets, drawers and outer gutters. Let a page/container own its standard/wide/form width; avoid duplicated max-width and padding. Let flex/grid children shrink (`min-width: 0` where appropriate), wrap actions, and give tables/tabs their own local horizontal scroller. A global overflow-hiding rule conceals symptoms rather than fixing the actual oversized child.

Keep global CSS imports in deliberate cascade order: tokens/themes, base, layout, components/features, utilities/motion/print, including the established third-party order. Scoped component CSS must remain scoped; if externalized with `<style src scoped>`, preserve relative imports and deep selectors. Do not globally import it and assume ownership is unchanged.

Externalize static style, retaining runtime geometry/data-driven bindings for floating coordinates, chart/progress height, columns, colors, textarea resizing and scroll locks. Split by coherent ownership rather than arbitrary counts. One source prefers 50–200-line modules and reviews files above 250 lines/12 KiB, explicitly allowing small owned files and larger coherent tokens/themes.

Keep media-query breakpoints literal when custom properties cannot express their context. Ensure semantic token references have no cycles. Tokenizing ordinary unit values can change property parsing, inheritance and fallback; verify the resulting rule and all consumers, not merely matching numeric text.

## Controls and interaction contracts

Use one page heading and clear section/card hierarchy. Standard controls should forward native attributes, events, number-step behavior and disabled state correctly. Reuse deliberate size/width APIs rather than feature-local heights. A small visual control still needs a suitable pointer target; source web conventions use at least 44px on coarse pointers, while native Android uses 48dp.

Only an intentionally interactive card should activate as a whole. Nested buttons/links retain independent behavior; Enter/Space handling must respect input/editable targets and modifiers. Passive badges differ from removable/interactive chips. Put one owner in charge of confirmation; stacking a page confirmation and a row-control confirmation can submit twice or confuse consent.

Validate a field after first blur, then on input; Submit validates all. Protect expensive drafts with route/dialog guards, mark clean only after confirmed save, and require successful hydration plus an opening resource version before editing. Preserve pending files and explicit empty/null values. Collapse/disclosure should retain the form, not discard it.

## Async ownership and feedback

Give loading, empty, failure and content separate states. First-use creation CTA is inappropriate for filtered-empty, unavailable or failed data. A failed refresh must not claim new success; confirmed prior success stays visible independently. Missing totals are not zero.

Debounced search must invalidate the old request immediately when input/dismissal changes, not only when the next request starts. Guard route/account/resource/query generations and disposal. Follow actual cursors/offsets to completion, coalesce shared loads and invalidate reactive selector caches after writes. Keep filter/page state in route queries when Back/Forward should restore it; query-only changes need not remount/cancel unrelated same-page reads.

Use one deduplicated notification poll with clear lifecycle/account ownership. Cancel timers/animation frames/listeners on disposal and session change. A persistent error toast, a zero-duration toast, and a short success toast need distinct lifetime policies. Announce outcomes without continuously announcing clocks.

## Overlays, popovers and charts

Only the top overlay owns Tab/Escape. Recompute visible enabled focus targets, retain nested scroll-lock ownership, restore connected focus safely and handle out-of-order disposal. A skip link should focus main content without shifting app chrome.

Constrain a floating panel's width before measuring; clamp it to the visual viewport, hide the first unpositioned frame, and observe content growth, scrolling and resizing. Restore its trigger appropriately. Search lists need bounded loading/empty/result height and real keyboard navigation.

Chart instances belong to their consumer. Create/update after DOM availability, reject late async work after teardown, and destroy safely. Update palette, direction and labels with theme/locale; respect responsive canvas bounds and RTL legends. Animated counters must round at target precision, clamp progress, honor reduced motion and clean up frames. Data/axes/text summaries must remain useful without color, animation or canvas interaction.

## Keyboard, route context and announcements

Group related radios with shared names and labels; arrow navigation should select without unexpectedly committing an irreversible answer. Separate selection and explicit submission when locking is part of the workflow. Scope character shortcuts to the intended focused area, ignore editable/native controls and modifiers/repeats, and suspend them under overlays. Escape must not accidentally finish work.

Move focus after a successful rendered route/parameter change to an appropriate heading/main region, without stealing it for query-only updates. Provide visible focus for hidden native inputs through their visible labels. Keep chart/heatmap summaries and equivalent tables/lists available to keyboard and touch users; hover titles alone are insufficient.

Use deduplicated meaningful countdown milestones rather than per-second announcements; resume establishes the current baseline rather than replaying all missed warnings. Pause toast expiration independently for hover and focus, retain actionable errors, and avoid nested duplicate live regions. Reduced-motion handling includes CSS precedence, scroll, JavaScript/Chart.js animation and cleanup timers.

Keep every navigation destination reachable at mobile breakpoints. Measure sticky navbar/banner/bottom-bar heights including safe areas once, and share offsets with anchors, toasts and content. Container-sticky table headers normally use their container's zero offset rather than an unrelated viewport navbar height. Apply disabled opacity once in composed controls. Font floors and 24px fine-pointer/44px coarse-pointer choices in source reviews are design policies, not universal accessibility certification.

## Arabic content and missing values

Use logical properties, `dir="auto"`/a bidi text primitive for user content, and LTR isolation for machine IDs, phones, contact/date/time values and mixed-script numbers. Inspect directional icons, transforms, drawer sides and local RTL scroll edges; browsers do not mirror every semantic element automatically.

Preserve Arabic joining and line-height; avoid direct letter spacing on Arabic labels. Use locale-specific Latin tracking only where intended. Distinguish unknown, not recorded, not applicable, false, zero and empty. Strict date parsing must reject calendar rollovers; year-only birth data is not a full date. Display-calendar/number preferences do not rewrite wire formats.

## Theme ownership and shared exports

Keep one preference owner, canonical registry, allowed names, pre-paint background/attribute resolution, runtime state, locale labels/icons and native-control dark-theme classification. Adding/renaming a theme must update every actual registry and any coordinated PDF/native palette. Preserve aliases for saved preferences and old export requests when compatibility is required.

Components consume semantic tokens instead of theme-name branches and local hex palettes. Separate brand primary from danger/warning/info/success, normal text from solid-fill foregrounds, chart series from status colors, and persisted user-category identity colors from theme-derived decoration. Pair chart colors with shapes/dashes and category colors with names/outlines.

The sources target 4.5:1 normal text/placeholders, 3:1 control boundaries, and 7:1 for a dedicated high-contrast theme. Check real compositing, alpha/tints/gradients and rendered focus states; arithmetic on base colors alone does not certify appearance. Missing font glyphs and fallback can also change layout/weight.

One source intentionally lazy-loads only the selected Google Fonts styles, never preloads text fonts, and makes device-font mode request no text fonts; another bundles fonts for PDFs. Treat those as separate web and export policies, not an invitation to add a hidden local-server fallback or eager downloads.

## Print and private documents

Reset shell offsets, widths, clipping, sticky/fixed elements, overlays and banners for print. A source theme-aware print design retains semantic hues on white paper, keeping original palette seeds separate from screen/print derivations to avoid variable cycles. Dark accents can need deliberate paper adjustments. Preserve the actual product's color/monochrome policy.

Server PDFs use their own renderer/font contract. Open exact retained bytes, keep preview blobs private/in memory, revoke URLs and reject late session/navigation responses. Paper preferences can be browser/account-owned normalized settings without storing document content. [PDF guide](../design-and-documents/arabic-and-offline-pdf.md#source-arabic-pdf-layout-and-immutable-exports).

## Validate the matrix actually used

Review narrow/short screens, boundary widths, large text/zoom, RTL/LTR, long mixed values, zero/one/many states, nested overlays, keyboard/IME, all intended themes/densities and reduced motion. Source examples include 320–390px phones, 768/769px boundaries and larger desktops, with badges crossing 0/1/99/100. These are useful cases, not proof of complete coverage.

DOM emulation/import smoke checks do not measure layout, real focus/native popups, font requests, browser print or actual accessibility. A set of focused reruns is not automatically one clean full run or new unique scenarios. Keep source, browser and device evidence separate. [Source coverage](../library/guide-sources-and-checks.md#historical-project-extraction).

## Details that are easy to miss

- Keep machine values (codes, numbers, identifiers) left-to-right inside RTL layouts.
- Parse dates strictly and reject rollovers. Treat only null, undefined and the empty string as missing: keep zero, "no", "unknown" and year-only birth.
- When recovering a saved edit whose server version has changed, show the server values and offer the saved fields for explicit review. Never take a new edit version from a later read.
- Only the top overlay handles Tab and Escape.
- On session change, clear drafts, stores, caches, previews and polls, and reject late responses.
- For preprinted paper, keep physical right and down offsets independent of RTL, print at 100% and check with a printed 50 mm ruler.

*From project documents supplied on 23 December 2026; not re-tested here.*
