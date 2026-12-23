# Android Toolchains and Compatibility

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Android min sdk guidelines · Base export</summary>

Source file `base-engineering-and-project-notes/topics/android-min-sdk-guidelines.md`.

````markdown
---
name: "android-min-sdk-guidelines"
description: "Project-agnostic guidelines file for widening Android version support (lowering minSdk); written after the Aqaqeer Android 6 review"
---

- asked for a project-agnostic, comprehensive guidelines file on widening Android version support (lowering minSdk), generated from the Android 6 review of [[aqaqeer]]
````

</details>

<details>
<summary>Android development · Export 1</summary>

Source file `01-android-development/topics/android-development.md`.

````markdown
---
name: android-development
description: Cross-project Android work (Aqaqeer, Quiz-Android, ShiftReport): recurring review requests, design-token habits, upload style, project status
aliases: [android projects, my apps, all projects]
---

- works on several Android apps: [[aqaqeer-android]], [[android-quiz-app]], [[shiftreport-android]]
- usually uploads a project as a zip and asks for a review
- recurring review topics: UI design/polish and responsiveness, logic flow/enhancements, tokenization, new components/composables, what to split or merge
- spare unused design tokens are intentional (protect the current design, future template or future use); may be modified or extended
- apps are working fine and are running projects; wants enhancements and polish, no big new features
- wants logic reviews without extreme edge cases
- apps use RTL and bilingual resources
- may ask for review findings written up as a full .md file
- builds Android apps with Jetpack Compose and Arabic RTL interfaces
- asked to remember, as general ideas for supporting old Android versions (e.g. Android 6 / API 23): one compat wrapper for API 26+ Java APIs (such as java.util.Base64 → android.util.Base64 below 26); lint NewApi as an error at the minSdk; emulator test comparing compat output with reference vectors; busy states for slow key derivation on old phones; low-memory checks before large backups/restores; a clear error for outdated root certificates (never trust-all); document late background refresh under Doze/battery saving; test on one real old device (cold start, reboot, Keystore after lock change) before dropping the "preview" label
````

</details>
