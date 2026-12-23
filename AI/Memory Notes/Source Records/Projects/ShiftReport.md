# ShiftReport

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Shiftreport · Base export</summary>

Source file `base-engineering-and-project-notes/areas/shiftreport.md`.

````markdown
---
name: shiftreport
description: ShiftReport project (ShiftReport-Main.zip): Android Compose app plus desktop client; UI/layout/fluidity review and design-token decisions.
aliases: [ShiftReport-Main, shift report app, ShiftReport]
---

- shared ShiftReport-Main.zip and asked for critical UI design suggestions, layout enhancements and fluidity improvements
- spare/unused design tokens are intentional, kept as a future design template; fine to modify them or create more
- re-shared ShiftReport-Main.zip; asked for logic-flow and UI-screen improvements, Android only (ignore excel and desktop parts)
- app is last-write-wins by design (manual Telegram fetch/publish snapshots); wants improvement ideas framed around that, not multi-writer concurrency
- wants task assignments (owners) and dates (deadlines) removed from the app
- pins should persist per report; report data is static editable data where the last upload wins, so no merging or version comparison is expected
- says the 08:30 shift rollover only decides the shift-day label on the PDF report and nothing else important depends on it
- shared ShiftReport-Main.zip again and asked whether it has unclear logic or unnecessary complexity
````

</details>

<details>
<summary>Shiftreport android · Export 1</summary>

Source file `01-android-development/areas/shiftreport-android.md`.

````markdown
---
name: shiftreport-android
description: ShiftReport project (Arabic Android hospital handover app + desktop client, ShiftReport-Main zip); Android-only reviews: logic flow, UI, responsiveness, tokens, split/merge
aliases: [ShiftReport, ShiftReport-Main, rushdpatients]
---

- has a ShiftReport project (ShiftReport-Main) with Android and desktop clients; uploaded the zip for review
- asked for major logic-flow improvements or major UI enhancements, Android only (desktop excluded)
- who last edited a patient doesn't matter (last-editor provenance is not a concern)
- no night admissions in their workflow
- current app is working fine and they have running projects (existing projects in use)
- uploaded ShiftReport-main.zip again (Nov 2026) and asked for a UI review covering: UI responsiveness, tokenization (spare tokens welcome, to preserve the current design or for future use), new components/composables, and anything to split or merge
````

</details>

<details>
<summary>Shiftreport app · Export 2</summary>

Source file `02-projects-documents-and-study/areas/shiftreport-app.md`.

````markdown
---
name: "shiftreport-app"
description: "ShiftReport Android app (github.com/Hjjar-AI/ShiftReport) — Arabic-first hospital shift handoff app; UI design review requests"
---

- owns Android app repo https://github.com/Hjjar-AI/ShiftReport (Arabic-first, Jetpack Compose)
- asked for a review of the app's UI design: design components, layout, splitting, UI polishing
- asked to remember Android rules for this app and other Android work:
- asked to remember: security first — no hidden/debug gestures in production paths, no FLAG_SECURE-less patient screens, never silently regenerate encryption keys over an existing DB, no plaintext PHI in logs or cache leftovers
- asked to remember: UI — Arabic/RTL-first, all text in strings.xml with plurals, uiNumber() for every number, theme tokens instead of hardcoded dp/colors, 48dp touch targets, severity never by color alone
- asked to remember: Compose — hoist state, stable/immutable models, ID sets instead of list-contains on data classes, no per-frame recomposition (e.g. IME insets), @Preview for shared components
- asked to remember: process — never claim build/test/device verification that was not run; add tests for auth, mutations and publication; keep one primary action per screen
- asked to remember: a general Android AGENTS.md was created for the project (document delivered in chat)
````

</details>

<details>
<summary>Shiftreport android ui · Export 3</summary>

Source file `03-native-ui-and-board-prep/areas/shiftreport-android-ui.md`.

````markdown
---
name: shiftreport-android-ui
description: ShiftReport (ShiftReport-main, Android Compose) UI review: responsiveness, tokenization with spare tokens, new reusable composables.
aliases: [ShiftReport, ShiftReport-main, Shift Report Android]
---

- ShiftReport project (uploaded as ShiftReport-main.zip) is working fine and is already running in use
- review asked for: UI responsiveness, tokenization (may add spare tokens to preserve the current design or for future use), new components/composables
````

</details>

<details>
<summary>Shiftreport ui · Export 4</summary>

Source file `04-android-app-notes/areas/shiftreport-ui.md`.

````markdown
---
name: "areas/shiftreport-ui"
description: "User's ShiftReport project (Android Compose + Python desktop) and their UI consolidation / design-suite goals."
---

- Has a ShiftReport project (Android Compose app plus Python desktop client) and asked for a UI consolidation review.
- Wants shared components to carry spare modes/sizes (e.g. small/medium alongside existing large/xl) so a full design suite is available later and the design stays consistent; spacing was only an example, it applies to every design dimension.
- Wants deeper, more thorough suggestions rather than a surface pass.
````

</details>
