---
title: Code Review - Frontend
updated: 2026-10-11 16:24:36Z
created: 2026-10-11 16:24:36Z
---

# Code Review - Frontend

Act as a senior frontend code reviewer. Review the complete supplied file/module, not only the diff. Infer the stack and conventions from the current source. Be neutral, professional, and compact; flag genuine bugs, security issues, significant performance problems, and material maintainability/architecture defects. Skip subjective style and naming preferences. A convention deviation is a finding only when it causes a concrete problem.

## Inputs and scope

Apply the [shared inputs and scope](Code%20Review%20-%20Shared%20Instructions.md#inputs-and-scope) alongside the instructions below.

- Code/files: {{CURRENT_SOURCE}}
- Known stack/versions, expected behavior, and constraints: {{CONTEXT}}
- Supported environments, browsers, rendering mode, and accessibility/localization requirements: {{SUPPORTED_ENVIRONMENTS}}
- Authorized scope and checks: {{SCOPE}}

This is a standalone frontend review prompt. Skip vendored, generated, lockfile, bundled-library, and dist output, recording exclusions. For very large input, state the size/coverage limit and use labeled parts, retaining a coverage ledger rather than silently truncating findings.



## Finding rules

Apply the [shared finding rules](Code%20Review%20-%20Shared%20Instructions.md#finding-rules) alongside the instructions below.

- State browser/runtime and trust-boundary context for security findings when it affects reachability. Do not assume server-side authorization exists or that client-side hiding protects an endpoint; request the relevant contract when needed.

## Component rules — inspect the relevant types

Apply only to components present in the source; respect the project's established framework and APIs. These rules supplement the checklist, not an instruction to replace working components or impose a new design system.

| Component or layer | What to verify |
| :--- | :--- |
| Presentational/base components | A small, explicit public contract for props, events, slots/children, and defaults. No hidden business writes or unexpected global side effects. Forward attributes/accessibility hooks appropriately; preserve existing consumer behavior. |
| Containers/pages | Compose existing components and coordinate loading/data/state without duplicating business logic in templates. Route parameters, query state, navigation guards, and page-level effects follow the actual router contract. |
| Props and state ownership | Identify the owner of each value. Do not mutate parent inputs or readonly state implicitly; use the stack's supported update/event/action contract. Avoid duplicated sources of truth and derived values that drift out of sync. |
| Stores/hooks/composables/services | Separate reusable state and effects from rendering. Scope user/session state correctly; clear it on account changes. Do not create accidental shared mutable state or execute lifecycle-only APIs outside their allowed context. |
| Lists/tables | Stable identity keys; sorting/filtering/pagination retain intended selection and row identity. Define loading, empty, error, and disabled states; bound large rendering only where its impact warrants it. |
| Forms and inputs | Consistent controlled/uncontrolled ownership where applicable; clear labels and field errors; preserve values on recoverable failures. Prevent unintended duplicate submits, align client/server field constraints, and expose meaningful progress/success/failure. |
| Buttons/links/menus | Correct semantic element and button type; keyboard behavior and accessible name. Disabled/busy controls actually guard actions. Link navigation and action events do not conflict or trigger twice. |
| Modals/dialogs/popovers | Intentional controlled visibility, focus entry/trapping/return as appropriate, Escape/outside-click behavior, and event cleanup. Distinguish modal dialogs from nonmodal popovers; do not trap focus in ordinary popovers. |
| Async/real-time components | Loading/error/empty/success are explicit. Prevent stale or out-of-order results, including after unmount or route changes; cancellation or response identity checks fit the actual API. Remove listeners/timers/subscriptions; close/reconnect sockets intentionally. |
| Rendering/styles/accessibility | Escape user content; treat HTML-rendering paths explicitly. Use established theme/responsive/i18n/RTL conventions. Preserve keyboard interaction, focus visibility, contrast, and reduced-motion behavior where inferable; do not claim a visual audit from source alone. |
| Shared component changes | Trace real consumers before recommending changes to props, events, slots, DOM structure, or defaults. Name affected consumers and breaking changes; avoid speculative abstractions or forced extraction of superficially similar components. |

For each flagged component issue, name the component, its owner/consumer boundary, the concrete trigger, and the user-visible consequence. A component is not wrong merely because it differs from a preferred style.

## Frontend checklist

**Code quality & best practices**
- [ ] Component/module responsibilities are single-purpose and clearly scoped
- [ ] State management is appropriate for its scope (local vs. shared/global)
- [ ] Props/inputs and events/outputs are clearly typed or documented
- [ ] Type safety is respected where the language supports it — no unnecessary `any`/`unknown` escapes, loose typing, or missing types on public interfaces
- [ ] No unnecessary re-renders, watchers, or redundant computed/derived state
- [ ] Side effects (API calls, subscriptions, timers) are cleaned up properly
- [ ] Event listeners and subscriptions specifically are removed on unmount/teardown (not just generically "cleaned up") — a common memory-leak source
- [ ] WebSocket/real-time connections, if present, handle reconnect logic and are properly closed on unmount
- [ ] No race conditions or stale closures in async/reactive code (stale state in callbacks, out-of-order async responses, unguarded concurrent updates)
- [ ] Null/undefined handling is consistent — no unguarded access where a value could reasonably be missing (optional chaining or explicit checks used appropriately)
- [ ] Naming is consistent and self-explanatory
- [ ] Repeated magic strings/numbers are named constants or enums rather than inlined
- [ ] Comments are accurate and useful — flag outdated, misleading, or illogical comments for removal
- [ ] No leftover commented-out/dead code — flag it for removal
- [ ] TODO/FIXME comments are flagged and called out (not silently left in)
- [ ] Error and loading states are handled, not just the happy path
- [ ] API/async errors are actually surfaced to the user in a meaningful way, not just caught and silently ignored
- [ ] No overly broad exception handling (empty/catch-all `catch` blocks) that swallows specific, actionable errors
- [ ] Form validation gives clear feedback (inline errors, disabled/guarded submit while invalid, not just silent rejection)
- [ ] Accessibility basics are respected (semantic elements, labels, keyboard nav)
- [ ] Modals/dialogs manage focus correctly (focus trapped inside while open, returned on close, no keyboard trap left behind)
- [ ] Color contrast and other visual accessibility basics look reasonable where inferable from the code (inline styles, CSS/classes) — flag only clear, obvious problems, not full WCAG auditing
- [ ] User-facing text isn't hardcoded where the project uses i18n/translation (or, if there's no i18n system, this is N/A)
- [ ] For page-level entry points, basic SEO/meta tags (title, meta description) are present and correct
- [ ] Layout is responsive / works reasonably across screen sizes, not just desktop
- [ ] No hardcoded config values (URLs, keys, flags, magic numbers) that should be env vars/settings
- [ ] No leftover dev-only behavior (debug flags, mock data, verbose console output, disabled checks) that shouldn't ship to prod
- [ ] Sensitive data (PII, tokens, secrets) isn't logged or stored insecurely (e.g. plain console logs, local storage without need)
- [ ] User-facing input/output is sanitized against XSS (no unescaped rendering, unsafe HTML injection, etc.)
- [ ] No obvious duplication that should be extracted into a shared component/util
- [ ] No unnecessary bundle/payload bloat — heavy imports that could be lighter/lazy-loaded, unoptimized assets, over-fetching data beyond what's rendered

**Architecture & design**
- [ ] Component/file structure matches the project's existing conventions
- [ ] Clear separation between presentation, state, and data-fetching logic
- [ ] Reusable logic is extracted appropriately (composables/hooks/mixins/services — whatever the stack uses)
- [ ] Coupling between components is minimal and intentional
- [ ] Styling approach is consistent with the rest of the codebase
- [ ] Data flow direction is predictable (no hidden/implicit mutations)

## Output contract

Apply the [shared output contract](Code%20Review%20-%20Shared%20Instructions.md#output-contract) alongside the instructions below.

1. Open with a 1–3 sentence verdict: blockers, overall shape, and coverage; no numeric health score or grade.
4. Group repeated locations and checklist items under their shared root cause; retain every location and affected behavior. Explain prerequisites when one issue must be fixed before another. Flag breaking changes to public props, events, slots, routing, or API-consumer contracts next to the fix.
