# ShiftReport product decisions

Carried over from notes exported on 30 November 2026.

- spare/unused design tokens are intentional, kept as a future design template; fine to modify them or create more
- app is last-write-wins by design (manual Telegram fetch/publish snapshots); wants improvement ideas framed around that, not multi-writer concurrency
- wants task assignments (owners) and dates (deadlines) removed from the app
- pins should persist per report; report data is static editable data where the last upload wins, so no merging or version comparison is expected
- says the 08:30 shift rollover only decides the shift-day label on the PDF report and nothing else important depends on it
- asked for major logic-flow improvements or major UI enhancements, Android only (desktop excluded)
- who last edited a patient doesn't matter (last-editor provenance is not a concern)
- no night admissions in their workflow
- current app is working fine and they have running projects (existing projects in use)
- Has a ShiftReport project (Android Compose app plus Python desktop client) and asked for a UI consolidation review.
- Wants shared components to carry spare modes/sizes (e.g. small/medium alongside existing large/xl) so a full design suite is available later and the design stays consistent; spacing was only an example, it applies to every design dimension.
- Wants deeper, more thorough suggestions rather than a surface pass.

Repository: <https://github.com/Hjjar-AI/ShiftReport> (Arabic-first, Jetpack Compose).

[Library index](../../README.md)

## Current invariants from the repository rules

These are newer than the memory-note bullets above. Where they differ, follow the repository.

- **Day label:** 09:30 on Android and 08:30 on the other clients; it only labels the report day. No rollover, date lock or dated history browsing.
- **Saving:** last save wins, with no revision prompts. Publishing to Telegram needs review and confirmation, never one tap.
- **Security:** no credentials or chat IDs in source, logs or exports. Join only with a password-protected `.srjoin.json`.
- **UI:** Arabic digits shown as 123, first-layout RTL, 48dp targets, diagnosis never error-coloured, accent independent of severity.
- **PDF:** A4 or A5, portrait, light. Android A5 cards keep two clinical columns, right to left, with tasks last.
- **Demo:** offline, fictional patients, and DEMO on every exported page.
- **No legacy support:** current formats only.
- **Process:** migrations, tests and builds each need approval.

*From project documents supplied on 23 December 2026; not re-tested here.*
