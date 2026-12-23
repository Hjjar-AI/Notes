# Aqaqeer

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Aqaqeer · Base export</summary>

Source file `base-engineering-and-project-notes/areas/aqaqeer.md`.

````markdown
---
name: "aqaqeer"
description: "Aqaqeer project (Aqaqeer-Final.zip) - UI review (polish, ease of use, speed) and a .github/workflows CI review requested"
---

- uploaded Aqaqeer-Final_1_.zip and asked for a UI review
- goals for the review: polishing, ease of use, and speed, while keeping the app's beauty
- uploaded Aqaqeer-Final.zip and asked for suggestions, a review and any additions for the .github files and workflows
- uploaded Aqaqeer-Final.zip again and asked for UI responsiveness enhancements and maybe some polishing
- uploaded Aqaqeer-Final.zip again and asked for a review of git-related things, general enhancements/suggestions, and advanced workflow ideas
- uploaded Aqaqeer-Final.zip again and asked what must be done to widen support to Android 6 (currently minSdk 26)
- asked for a full Android 6 (API 23) support plan as a .md (android6-support-plan.md), then for a project-agnostic guidelines file on widening Android version support
````

</details>

<details>
<summary>Aqaqeer android · Export 1</summary>

Source file `01-android-development/areas/aqaqeer-android.md`.

````markdown
---
name: aqaqeer-android
description: Aqaqeer-Final project (uploaded zip, Android app): visual redesign request covering composable components, reorganisation, file splitting and side nav
aliases: [Aqaqeer, Aqaqeer-Final, Aqaqeer-Final.zip]
---

- uploaded Aqaqeer-Final.zip and wants a visual components/composable design, visual redesign and reorganisation, file splitting, and a sidenav
- wants it easy, not complicated
- asked for a deep logic review of the uploaded Aqaqeer-Final.zip (no specific area named)
- re-uploaded Aqaqeer-Final.zip and asked for logic enhancements only, no extreme edge cases
- uploaded Aqaqeer-Final.zip again and asked for UI stabilization, speed-ups, enhancements and polishing, with no big new features
- asked for the logic-enhancement findings (keeps asking for more items) written up as a full .md file
- uploaded Aqaqeer-Final.zip once more and asked for a review of UI responsiveness, tokenization (spare tokens welcome, to protect current design or for future use), new components/composables, and what to split or merge; said the app is working fine and they have running projects
- uploaded Aqaqeer-Final.zip yet again and asked for any UI speed enhancements and responsiveness improvements
- asked whether the app will have issues on Android 6 and up, then asked for ideas about Android 6 support
````

</details>

<details>
<summary>Pharma android app · Export 2</summary>

Source file `02-projects-documents-and-study/areas/pharma-android-app.md`.

````markdown
---
name: pharma-android-app
description: New Android app project ("Pharma repos"): drafting an AI-agent build prompt; users, storage/server idea, language, themes, distribution
aliases: [Pharma repos, pharma app, second android app]
---

- new Android app (separate from the events/lectures app), described as "Pharma repos", meaning pharmacy repository storage (stock/inventory); wants help writing an AI-agent prompt to build it
- about 60 users, not simultaneous
- backend idea: the app itself acts as the server, or Telegram storage via a bot
- no camera; Arabic; light and dark themes; direct APK distribution
- one pharmacy with 2-5 sections; purpose is showing which meds are available in each section (not prescribing); data may live on the admin's device or in a Telegram group
- maybe multiple editors (not only the admin); availability display maybe exact quantities or just low/out status (undecided)
- editors update a few times a day; wants a fallback if Telegram is unavailable; noted a Telegram bot can read the group's pinned message
- fewer than 100 medications; initial list loaded manually or imported
- medication names in both Arabic and English; expiry only as an optional badge; most readers are doctors who need an encrypted connection file to access; top admin can create accounts and other admins too; admins can add and rename sections; no notifications (opening the app is enough); refresh on open plus manual refresh
- app name: عقاقير; one revocable connection file for all readers; app opens with passcode or fingerprint; exports supported; tip shown when an item is empty in one section but available in another; prices optional (outside/market prices, the pharmacy itself is free)
- wants a first-launch guide in the app: set up a new pharmacy or join an existing one via a connection file
- one phone holds only one pharmacy
- editors can update any section; admins manage categories; each medication has a free-text note field
- recovery if top admin loses phone: second admins and backups; no auto-lock, app lock (passcode/fingerprint) is optional; screenshots allowed; connection file expires after 30 days; doesn't care about APK hosting; no color/design preference (agent decides)
````

</details>

<details>
<summary>Aqaqeer android ui · Export 3</summary>

Source file `03-native-ui-and-board-prep/areas/aqaqeer-android-ui.md`.

````markdown
---
name: aqaqeer-android-ui
description: Aqaqeer-Final Android (Compose) app review: UI responsiveness/speed, unified components, spare design-token values.
aliases: [Aqaqeer, Aqaqeer-Final, Aqaqeer Android]
---

- uploaded Aqaqeer-Final.zip (Android app) for a review of UI responsiveness/speed, unified component creation, and extra spare tokenization values to keep the design stable
- Aqaqeer is a small-scale one-hospital app, 100 users max; asked for a logic review (no complete new features needed), then follow-up "more items" rounds
````

</details>

<details>
<summary>Aqaqeer app · Export 4</summary>

Source file `04-android-app-notes/areas/aqaqeer-app.md`.

````markdown
---
name: "aqaqeer-app"
description: "User's Aqaqeer (عقاقير) Android app project and their UI/design direction for it."
---

- Has an Android project called Aqaqeer (Aqaqeer-Final); asked for a design critique of it (Nov 2026).
- Feels the current UI is "numb" (lifeless/dull).
- Scientific names are the priority in the UI.
````

</details>
