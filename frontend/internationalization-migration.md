---
title: i18n migration protocol
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# i18n migration protocol (project-agnostic)

## Rules (every reply)

1. **One layer per reply.** Split as `L4a`, `L4b` if needed; declare the split in the plan first.
2. **Complete files only.** Path on first line, full file. No diffs, no truncation, **no stub markers** (`…`, `// ...unchanged...`) inside a "complete" file. Too big to print → split the layer.
3. **Preserve comments.** Update a comment only when the string it describes changed form, and only enough to name the key. Never delete.
4. **Never invent keys.** Every key referenced in code must appear in section 3 as JSON per locale.
5. **Never delete locale keys.** Add and reorder only. Removals belong in a later cleanup.
6. **Third-party strings out of scope.** If the library has an explicit locale prop/hook, wire it in the layer that owns the view. If not, note it in Manual follow-ups. Do not fork or patch.
7. **No behavior changes.** Bugs go to Manual follow-ups.
8. **No unrequested infrastructure.** Propose new loaders/hooks/deps in the reply and wait for approval.
9. **Cannot read the repo → say so and stop.** No improvised discovery.
10. **End with one line naming the next layer.**

## Triggers

`discovery` → Reply 1. `start L0`…`start L6` → begin layer. `parity audit` → before/after manifest for the last layer.

## Reply 1 — discovery, no code

Cover, in order:

1. **Infra** — framework, router, i18n library, locale persistence (cookie/localStorage/URL/profile/none), when locale is applied to the document. Exists / partial / missing.
2. **Conventions** — key scheme, interpolation syntax, pluralization, default + fallback, RTL locales.
3. **Locale files** — list every locale. For each vs. base: keys-only-in-base, keys-only-in-locale, untranslated (both directions). Too large to diff by hand → propose a CI check.
4. **File classification** — migrated / partial / not migrated, with the rule used.
5. **Locale-sensitive utilities** — every module calling `Intl.*`, `toLocaleString`, `toLocaleDateString`, `toLocaleTimeString`, `PluralRules`, `RelativeTimeFormat`, or hardcoding a locale code, without reading the active locale.
6. **Non-component text emitters** — stores, services, composables, utilities producing user-visible text; flag every `t()` outside setup.
7. **Backend-sourced strings** — server-supplied labels, errors, ranks, statuses, tags; state whether the server also sends a stable key.
8. **Third-party surfaces** — every library rendering user-visible text; locale prop/hook present or not.

Then propose: **layer plan** with dependencies + one-line DoD per layer, and a list of **blocking questions** (required before L0's first line; suggestions belong in Manual follow-ups).

Stop.

## Layers

- **L0** — i18n init; `<html lang dir>` before first paint; persistence + detection at boot; CI key-parity check.
- **L1** — Unified locale-aware formatters; shared vocabulary; per-locale prose arrays.
- **L2** — Shell: nav, footer, error boundary, toast, 404, offline banner.
- **L3** — Stores/services. `*MsgKey` / `*FallbackKey` resolved at toast time.
- **L4** — Views (split by cluster: auth / dashboard / lists / admin / editors).
- **L5** — Long-form content, one source per locale, lazy-loaded, sanitized. Split per page (L5a, L5b, …).
- **L6** — Flip bare-string lint rule warn → error.

## Code reply format

**1. What changed** — bullets, one per file/group. Note any deliberate design change in one sentence.

**2. Complete files** — path, then full file.

**3. Locale keys to add** — JSON block per locale.

**4. Manual follow-ups** — deliberate omissions, third-party surfaces with no hook, bugs spotted, shadowed/unused keys kept, files to split later.

**5. How to verify** — build cmd, lint cmd, numbered list of user-visible checks (locale switch, RTL flip, formatter output, plural/interpolation edge cases touched by this reply).

## Acceptance (per code reply)

- Build passes.
- No new i18n lint warnings.
- Every key referenced exists in every locale.
- Mid-session locale switch updates every string this reply touched, no reload.

## L5 specifics

**Before writing**, propose: file shape per (slug, locale); whether callouts/tables/inline formatting survive the shared render path; any **minimal design change** required (e.g. styled `<div>` callout → blockquote + emoji label) — **wait for approval**, the design change is not part of the migration until confirmed.

**After writing**, emit a **parity manifest** — one line per section: preserved / dropped / visually changed. Anything dropped is a Manual follow-up. "Still there because the emoji moved into the title" is **dropped**, not preserved.

## Anti-patterns

- Stub file with `// ...` inside a "complete" block. (Has produced double-`export default`.)
- Silent infrastructure additions.
- Key parity by eyeball — belongs in CI.
- Content loss relabeled as design change.
- Fixing bugs in a migration layer.
- Any `…` in a code block.
