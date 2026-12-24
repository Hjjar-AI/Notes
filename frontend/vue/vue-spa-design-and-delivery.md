---
title: Vue SPA - Design and Delivery
---

# Vue SPA - Design and Delivery

[Frontend index](../README.md) · [Reusable design prompt](../../agent-workflows/prompts/programming/vue-spa-design-prompt.md)

A reusable workflow distilled from the supplied VueSPA prompt and the Clinic/Mukhtabir UI guides. Adapt it to the existing project's architecture and user decisions; it does not require changing every app to one routing, font, library, or output policy.

## Set a compact design brief

Resolve unanswered choices about mood, audience/device priority, and desired polish. The source prompt asks about polish explicitly and offers calm/editorial, utilitarian, playful, and dark/technical directions. Do not repeat choices the user already supplied. Ask once which capabilities matter: charts, mock authentication, search/filtering, drag/drop, localization, and offline persistence.

Record five decisions: visual direction, typography, color, layout, and one signature detail. Honor project colors/fonts/CSS/library/naming constraints and explicit exclusions. Choose real fallback font stacks and realistic synthetic domain data. Do not imply mock authentication is real access control.

## Choose a delivery shape

| Request | Suitable shape |
| --- | --- |
| One screen, small tool, quick prototype | A small self-contained HTML prototype if its dependencies/security fit |
| Multiple routes, real data flow, existing Vite app | Normal Vue source modules, components, views, services and stores |
| Existing application | Reuse its controls, routing, state and API ownership |

The original prompt prefers code in chat unless files are requested; preserve that as a prompt preference, not a universal implementation requirement. A delivery request for files takes precedence. Explain the result at the user's requested depth.

Vue 3 Composition API, Vue Router, Pinia, and Chart.js are the source prompt's suggested stack. Add charts only if needed. For CDN prototypes, verify the exact pinned distributions and loading order; not every package provides a compatible global/IIFE artifact. Do not assume `vue-demi` or a particular CDN path is always required or available.

Hash routing avoids server history-fallback configuration; history routing needs a correct fallback that excludes API/static paths. A local `file:` URL can still face storage/module/fetch restrictions. Use a local HTTP origin when the actual browser/dependencies require it; do not promise all SPA features work without a server.

Use guarded storage reads/writes with empty/corrupt/quota/private-mode handling. Store only data allowed by the app's privacy policy. A prototype's `localStorage` convenience is not authorization to persist tokens, private responses, records, or sensitive drafts.

## Match layout to the app

- Dashboards/admin: navigation rail, meaningful KPI summary, detailed tables, sticky filters where useful, tabular numbers, skeletons, and labelled deltas rather than color alone.
- Trackers/productivity: obvious primary action, quick add, suitable undo for reversible deletion, and empty states that teach the next action.
- Landing plus app: distinct marketing and application shells sharing tokens; the prototype may use `#/` and `#/app`, with no app sidebar on marketing routes.
- Portfolio/content: readable measure around 65 characters, purposeful type pairing, detail routes, and useful About/contact pages.

The prompt's style cues include Swiss Utility/Dark Instrument, Soft Pastel Tool/Warm Craft, and Editorial Quiet/Botanical Calm. Treat them as directions to interpret, not selectable bundled themes or mandatory labels in the product.

## Build shared controls and states first

Start with tokens and a small component kit: Button, Input, Select, Card, Badge, Modal/Sheet, Toast, EmptyState and Tabs. Include hover/focus-visible/active/disabled behavior where applicable. Keep one primary action per page/section; destructive meaning needs explicit labels and semantic styling.

Use a coherent spacing scale; the prototype suggests a 4px base, body text 15–17px with 1.5 line height, and hierarchy through size/weight before color. Existing app typography and Arabic line-height requirements take precedence over blindly copying numbers.

Represent loading, empty, error, long text, zero, one and many states. Distinguish first use, filtering/no results, unavailable data and failed requests. A failed read is not an empty list. Preserve forms, selections and confirmed success through subsequent read failure. Keep drafts tied to their account/resource and guard late responses.

## Themes, motion, accessibility and RTL

Follow system theme with an explicit Auto/Light/Dark override when the product uses that model. Keep one owner for stored theme preference, pre-paint choice, runtime state, root attribute and body background. Use semantic tokens; coordinate screen/print/PDF/native palettes only where the project shares them.

The source prompt suggests roughly 180ms transitions; respect reduced motion and avoid compulsory animation. Component visibility, hydration and focus must not depend on animation finishing.

Use semantic controls/headings, visible focus, labels, correct active navigation (`aria-current="page"`), and meaningful status/alert feedback. Modal Escape/Tab handling belongs to the top active overlay and must restore focus and scroll locks correctly. Avoid making nested buttons/links trigger a whole interactive card.

For normal text, use the source project's 4.5:1 contrast target and assess focus/control boundaries too. Color calculations alone do not prove a readable rendered result. Preserve Arabic joining, avoid letter-spacing Arabic labels, isolate machine values in LTR, use logical CSS properties, and inspect icons/drawers/transforms rather than assuming automatic mirroring.

## Review the actual result

Verify every route and the unknown-route fallback; assess at least the prompt's 360px and 1280px targets plus the actual project's tablets, short screens, large text, RTL/LTR and input/keyboard conditions. Check both light and dark, overflow, meaningful focus, modal behavior, no unintended requests, and browser errors under authorized runtime scope.

A prototype aiming for only pinned scripts and optional fonts must not silently add analytics, external images, or service calls. SVG/CSS artwork and inline icons are the source prompt's default. Functional apps may need approved APIs; make those requirements explicit instead of disguising them as a self-contained offline artifact.

No Vue app, dependency installation, build, browser session, or test suite was run during extraction. The [source map](../../library/guide-sources-and-checks.md#historical-project-extraction) records source coverage and technical limits.

## Decisions for a Vue SPA design skill

Carried over from notes exported on 30 November 2026.

- building a skill for designing Vue single-page apps; main app types: dashboards/admin panels, productivity tools/trackers, landing page + app combos, portfolios/content sites
- skill should ask 2-3 style questions before designing, then ask which extras apply per build
- code structure follows what the request implies (single file vs project); code shown in chat, not files
- stack: Vue Router, Pinia, Chart.js; custom brand and tooling conventions to be supplied by user (not yet given)
- device priority depends on the app; polish level asked each time; sample data realistic and domain-specific
- fonts decided per project; imagery as inline SVG and CSS shapes only; accessibility at good-practice level (semantic HTML, focus, contrast)
- subtle motion (page and modal transitions); theming follows system setting with manual toggle
- after delivering code: code only plus one line of context
