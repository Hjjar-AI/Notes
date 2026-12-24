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
