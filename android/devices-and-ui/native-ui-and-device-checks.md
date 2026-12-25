# Review an adaptive Android interface

## Follow the screen through its owners

Trace the route, state holder, service/store and app variant before changing layout. Separate shared rendering from ownership of validation, saves, navigation and recovery. Reuse components where an actual second caller shares behavior. Keep demo data and actions isolated while exercising the same shared presentation.

Describe the exact screen states before extracting a component. Include empty, busy, saved, offline and recoverable failure. An editor should retain input, validation focus and the selected record through resize, navigation where specified, and failed writes. Confirm late results cannot update a replaced panel, selection or different signed-in profile.

## Check task completion in the actual window

- Review in narrow and wide windows with representative text and collections. Check navigation between list and detail, and keep the task reachable when an adaptive layout changes.
- Try large font scale, screen zoom, Arabic/RTL, and a real keyboard or IME. Check scrolling, primary action visibility, input composition, field focus, and localized number/date display. Keep protocol values unchanged by display formatting.
- Inspect touch targets, semantics, keyboard/focus order, and reduced motion. Test spoken announcements on the intended screen reader separately from semantic inspection.
- Check perceived responsiveness with a named build and device baseline. Record the input path, data size, test conditions and frames or timing measured. A screenshot establishes layout for a captured state.

For release smoke tests, install the intended signed or test-signed artifact on an owned target, exercise a representative task, and record the package, API, and result. The [Android compatibility rollout guide](../compatibility/verification-and-rollout.md) covers version-floor verification. The [kit’s emulator guide](../../git/github-actions/android-kit/guides/04-emulators-and-evidence.md) covers hosted evidence and owned emulator cleanup.

Sources include the Mukhtabir native UI guide, ShiftReport device and manual checks, Lects design refresh, Musajjil proposed Android screen flow, and Android UI review notes (below). Source reports describe their own devices and versions.

<a id="source-native-ui-and-offline-recovery"></a>

<a id="source-native-ui-and-offline-recovery--android---native-ui-and-offline-recovery"></a>

## Android - Native UI and Offline Recovery

[Android guides](../README.md) · [Versioned writes](../../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes)

Reusable patterns from three native clients. Keep the existing project's policies: examples about exams, clinical records or directories are distinct product rules, not interchangeable requirements.

<a id="source-native-ui-and-offline-recovery--separate-owners-and-authority"></a>

### Separate owners and authority

Keep Compose presentation, ViewModel/controller state, domain rules, repository persistence and transport responsibilities explicit. Trace route → handler → service/DTO → server before changing a shared contract. The server owns permissions and resource scope; hiding a button or checking a cached role is insufficient. Recheck current grants and target identity when committing sensitive changes.

Use shared controls, tokens and navigation rather than a parallel implementation for each feature. Split by actual responsibility, not a file-length quota. Optional runtime configuration should have bounded requests and must not make all startup navigation unavailable.

<a id="source-native-ui-and-offline-recovery--arabic-adaptive-layout-and-input"></a>

### Arabic, adaptive layout and input

- Preserve bilingual resource keys, placeholders and plural/number/date semantics. Localize display values without changing wire IDs, decimal values or timestamps. Missing translation/date remains explicit; original and translated fields may fall back independently.
- Use logical start/end geometry and verify RTL icons/transforms, mixed-script IDs and Latin doses. Store logical Unicode; presentation shaping is separate from saved text, cursor and clipboard behavior.
- Keep at least 48dp actionable targets even when visible controls are smaller. Allow labels/actions to wrap at 200% text, retain spoken labels/headings/selection state, and announce outcomes rather than ticking clocks.
- Adapt navigation and panes to width **and font scale**. The source clients used 600dp rail and 900dp detail-pane baselines; these are app choices, not universal Android breakpoints. Preserve selected detail, account/server ownership and recovery locks during resizing.
- In constrained height, scroll chrome/actions together when pinning a summary would hide fields. Sheets and drawers must keep actions reachable; IME and safe-area insets must not cover Save/Cancel or the last row. Fold/hinge-safe regions need their own review.
- Preserve cursor/composition, suitable numeric/email/password keyboards, Next/Done, and memory-only password visibility. Parse Arabic/Persian digits where appropriate without losing decimal precision. Display-calendar preferences do not change the protocol's Gregorian/ISO dates.
- Keep error, disabled, focused and selected appearances distinguishable. Use text/icons/borders alongside color. Honor reduced motion for individual and bulk transitions; do not use correctness animation or extra announcements where the task forbids reveal cues.

Shared source components used button visual sizes 32/36/48dp with 48dp touch targets, and 50/85/100% sheet presets bounded by available height. Retain these as useful examples; adapt to an existing kit and long Arabic text rather than copying dimensions mechanically.

<a id="source-native-ui-and-offline-recovery--own-requests-and-drafts"></a>

### Own requests and drafts

Set a write busy guard before launching the operation. Cancel obsolete reads and also reject late responses through account/server/route/resource/attempt generations; cancellation alone does not guarantee that callbacks cannot arrive. A failed read does not mean empty, deleted, saved or no longer authorized.

Retain readable content, selections, unfinished text and confirmed success if a later refresh fails. Do not let a stale confirmation navigate an unmounted form, consume another form's files, or replace another user's state. A paused or dirty workflow must not be overwritten by a new start or unrelated result view.

Keep sensitive transient drafts memory-only unless an existing authorized encrypted recovery design owns them. Android saved-state should carry account-checked navigation metadata rather than private answer/question/record bodies. Account/server-indexed encrypted recovery can hold necessary durable pending work, with explicit restore/discard and cleanup policy. A failed required checkpoint must block unsafe dispatch or navigation while preserving the in-memory draft.

<a id="source-native-ui-and-offline-recovery--preserve-uncertain-write-intent"></a>

### Preserve uncertain write intent

When a response is lost, keep the original operation ID, body, opening revision and intended target. Inspect authoritative state or a supported receipt before an explicit retry/discard decision. Do not automatically repeat create, toggle, answer, navigation, Finish, publication or sync requests. A transactional endpoint is not automatically idempotent.

Freeze signed completion bodies and occurrence times across retries. A changed body under the same receipt identity must conflict rather than create a second result. Keep “confirmed save, failed refresh” distinct from “unknown save”. Failed pause must not exit the active workflow; a missing/deleted target is different from a denied or temporarily failed read.

These are design patterns; use only reconciliation/receipt APIs the actual server implements. See [write recovery](../../verification-and-recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes).

<a id="source-native-ui-and-offline-recovery--offline-access-is-a-policy-matrix"></a>

### Offline access is a policy matrix

Define separately: temporary login expiry, explicit logout, confirmed account expiry, permission revocation, account switch, server/address switch and explicit same-server aliasing. One source allows local downloaded practice after ordinary session expiry while requiring fresh auth for uploads; explicit logout/account change clears private storage. That is a product decision, not a default for all offline apps.

Scope files/indexes by authenticated account and server identity. Imported endpoints never authenticate a server or merge profiles automatically. Do not use an authenticated HTTP disk cache as a substitute for an approved encrypted offline store. A server cannot remotely erase a device that remains offline; disclose that limitation in the product's actual access policy.

Downloads need bounded text/image storage, complete metadata, checkpoint/retry behavior and integrity validation. File rename/display metadata must not change signed payloads or receipt identity. Local completion is not proof of server credit, History or synchronization. An offline exam deadline can continue even while a downloaded study session supports local completion; preserve the actual product distinction.

<a id="source-native-ui-and-offline-recovery--snapshot-reveal-and-chronology-rules"></a>

### Snapshot, reveal and chronology rules

For assessment-style apps, keep case/context before its question; preserve frozen assessed content and withheld exam/recall answers in every reader, translation, preview and result. “Presentation generated by server” is not proof a human viewed it. Delayed evidence needs a declared occurrence/receipt chronology; a client timestamp is not proof of human timing.

Retain hidden results rather than replacing them with current live content. Score/summary confirmation can be separate from later permission to reveal detailed answers. If a refresh fails, the saved-completion result remains confirmed. These patterns also apply to signed/approved document snapshots outside assessment apps.

<a id="source-native-ui-and-offline-recovery--demo-isolation"></a>

### Demo isolation

A demo should use public synthetic fixtures and a fake repository. It must not construct production API/auth services or mutate account/server/preferences/download stores just to navigate a sample screen. Reuse real forms/cards where their controllers can be safely isolated.

Keep cross-screen sample totals consistent, record completion once, preserve paused demo work, and reset on explicit exit. Saved-state restoration is acceptable for public demo data. Clinical-style demos must label every exported page DEMO; explicit demo PDF creation is a real file side effect even when the rest is memory-only.

<a id="source-native-ui-and-offline-recovery--verification-boundaries"></a>

### Verification boundaries

Resource/XML/key/lexical checks do not compile Kotlin. JVM UI assertions do not establish actual TalkBack, process death, hardware-backed encryption, real filesystem races, TLS, live server locking or device rendering. Verify those categories under their own scope and preserve exact evidence/limits. [Source coverage](../../library/guide-sources-and-checks.md#historical-project-extraction).

<!-- Original source metadata
---
title: Android - Native UI and Offline Recovery
---
-->

## What a UI review should cover

Carried over from notes exported on 30 November 2026.

- in Android UI reviews wants UI responsiveness and speed covered
- wants unified/shared components created so the UI is consistent
- wants spare (unused-for-now) token values and component modes, e.g. small/medium alongside existing L/XL, so the design stays stable and consistent later; spacing was only an example
- wants a full design suite available later across all layers, with deeper suggestions
- in UI reviews wants these dimensions covered: ease of use, sections, collapsible possibilities, gaps (spacing), and cards
- wants suggestions of which reusable UI components/composables to create, and follow-up rounds of "more items" and "more ideas" after the first review
- in design critiques wants concrete enhancements, not just observations
- in a follow-up "more items" round asked for items on ease of transition (moving between screens/flows) in a UI review

## Patterns from recent Compose reviews

A full checklist and a component/token proposal set for consolidating an interface lives in the [UI consolidation review](android-ui-consolidation-review.md). The failure-mode and hard-path lessons (backup verification, schema versions, access revocation, export/migration, offline/error states) live in the [resilience review](native-app-resilience-review.md).

- Use one component for loading, error with Retry, and content. A failed load must never look like an empty list.
- Show one notice at a time, keep progress indicators from shifting the layout and keep the main action in reach.
- Say why an action is unavailable instead of hiding it or ignoring taps.
- Write Arabic date ranges in words ("من … إلى …"): a dash gets reordered in right-to-left text. Show times in the event's own zone.
- On old Android versions, check time-zone data. A fixed rule may be needed where the device data is outdated.
- Give colour-coded people or shifts neighbouring colours that differ in brightness as well as hue.
- Make map gestures optional: offer pan and zoom buttons, coordinate entry and a list.
- Mirror directional icons in RTL, and make status bar icon contrast follow the in-app theme.
- Make a whole row the switch target. Use chips for three or fewer choices.
- HTML mockups can guide layout and hierarchy without becoming a WebView or a new dependency.
- Record review decisions as applied or deferred, with the reason, so the next review does not reopen them.
- Handle pasted values defensively: normalize Arabic/Persian digits, keep stored timestamps ISO/UTC, and reject ambiguous pasted dates or coordinates with a field-level message instead of a silent wrong value.

*From project documents supplied on 23 December 2026; not re-tested here.*
