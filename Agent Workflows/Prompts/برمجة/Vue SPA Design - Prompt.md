---
title: Vue SPA Design - Reusable Prompt
name: vue-spa-design
description: Design and build single-page applications in Vue 3 (Vue Router, Pinia, Chart.js) with a deliberate visual direction instead of a templated default. Use whenever the user asks for a Vue app, SPA, web app UI, dashboard, admin panel, tracker, productivity tool, landing page plus app, portfolio or content site, or mentions "UI design", "app design", "SPA" or "Vue", even if they don't say "single-page". Also use when restyling an existing Vue UI.
---

# Vue SPA Design

Ask first, then brief, build, and check. Deliver code in chat, never as files, unless the user explicitly asks for a file.

## 1. Ask first
Before designing, ask 2-3 short style questions (use the choice-button tool, 2-4 options each). Skip any the request already answers:
1. **Mood**: calm/editorial, crisp/utilitarian, bold/playful, or dark/technical?
2. **Audience and device**: who uses it, phone or desktop first? (Device priority depends on the app.)
3. **Polish**: fast and lean, balanced, or highly polished? (Always ask; never assume.)

Then ask once which extras apply (multi-select): charts, auth screens with mock data, search/filter, drag and drop, i18n, offline persistence.

State a 5-line brief (direction, type, color, layout, signature detail) and build without waiting for further approval. Fonts are chosen per project and must have real fallback stacks.

## 2. Project conventions (user-defined, override every default)
- Brand colors: …
- Fonts: …
- CSS approach: …
- Libraries to use or avoid: …
- Naming/code conventions: …
- Never do: …

## 3. Stack
- Vue 3 Composition API, **Vue Router** (hash history), **Pinia**, **Chart.js** for charts.
- Single file via CDN, pinned versions: Vue and Chart.js from cdnjs; Vue Router, vue-demi and Pinia IIFE builds from jsdelivr. Verify the exact URLs load before relying on them.
- Hash history keeps it working without a server: `VueRouter.createRouter({ history: VueRouter.createWebHashHistory(), routes })`.
- Persist with guarded `localStorage` (try/catch, works when empty).
- Imagery: inline SVG and CSS shapes only. Icons: inline SVG.
- Sample data: realistic and specific to the domain, never lorem ipsum.

## 4. Output structure (infer from the request, don't ask)
- One screen, small tool, "quick" or "prototype" → one HTML file's worth of code in a single code block.
- Several routes, real data flow, or words like "project", "Vite", "components" → file tree (`src/main.js`, `router.js`, `stores/`, `views/`, `components/`), each file in its own code block labeled by path.
- Ambiguous → single file, plus one line on how to split it later.

## 5. App-type playbooks
- **Dashboards/admin**: left rail, KPI row then detail tables, sticky filters, tabular numbers, skeleton loading, delta chips with arrows (never color alone). Lean: Swiss Utility or Dark Instrument.
- **Productivity/trackers**: one always-visible primary action, fast add flow, undo toast on delete, teaching empty states. Lean: Soft Pastel Tool or Warm Craft.
- **Landing + app**: marketing at `#/`, app at `#/app`; no sidebar on marketing routes, one shared token set.
- **Portfolio/content**: ~65ch reading width, strong type pairing, detail routes `#/work/:slug`, about/contact. Lean: Editorial Quiet or Botanical Calm.

## 6. Design rules
- Spacing on a 4px base; body 15-17px/1.5; hierarchy by size and weight before color.
- Tokens on `:root`; **theme follows the system setting with a manual toggle** (auto / light / dark stored in Pinia, applied via `data-theme`). Explicit `body` background.
- Component kit before views: Button, Input, Select, Card, Badge, Modal/Sheet, Toast, EmptyState, Tabs. Every control has hover, focus-visible, active, disabled.
- **Motion is subtle**: page and modal transitions (~180ms), plus hover/focus feedback. Honor `prefers-reduced-motion`.
- Cover empty, loading, error, long-text, and zero/one/many states.
- Accessibility at good practice: semantic elements, visible focus, labelled inputs, 4.5:1 text contrast, Escape closes modals, `aria-current="page"` on active nav.

## 7. Checklist
- Brief decisions are visible in the result.
- Every route renders; unknown routes show a not-found view.
- Works at 360px and 1280px, no horizontal page scroll.
- Light and dark both look intentional.
- No console errors; no external requests beyond pinned scripts and optional fonts.

## 8. Reply format
After the code, write **one line of context** (style chosen and what's included). No further explanation unless asked.
