---
title: Quiz - Feature Catalog and Decisions
updated: 2026-10-11 15:51:50Z
created: 2026-10-11 15:45:54Z
---

# Quiz - Feature Catalog and Decisions

These are saved ideas, effort estimates, dependencies, and historical status claims; the Quiz application source is not present here to verify implementation. ✅/🟡/⬜ reflect the original conversation, not a current source audit. The source introduction claimed 43 unique features; this saved catalog contains 40 numbered feature entries. Missing original IDs (including 1.1 and 6.1) were not reconstructed or renumbered.

**Historical legend:** ✅ claimed implemented (original conversation batches 1–3); 🟡 partial implementation/adjacent feature; ⬜ not yet implemented. These claims were not checked against production source.

Choose the relevant domain below. All detailed feature descriptions remain in the corresponding guide; the project plan tracks current next steps separately.

| Domain | Feature entries |
| :--- | ---: |
| [1 - Study Modes & Learning Techniques](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/1%20-%20Study%20Modes%20%26%20Learning%20Techniques.md) | 9 |
| [2 - Exam Preparation & Readiness](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/2%20-%20Exam%20Preparation%20%26%20Readiness.md) | 6 |
| [3 - Content Production & Peer Contributions](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/3%20-%20Content%20Production%20%26%20Peer%20Contributions.md) | 6 |
| [4 - Content Quality & Trust](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/4%20-%20Content%20Quality%20%26%20Trust.md) | 4 |
| [5 - Social & Institutional Infrastructure](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/5%20-%20Social%20%26%20Institutional%20Infrastructure.md) | 6 |
| [6 - Daily Engagement & Ambient Learning](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/6%20-%20Daily%20Engagement%20%26%20Ambient%20Learning.md) | 4 |
| [7 - Bilingual & Interoperability](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/7%20-%20Bilingual%20%26%20Interoperability.md) | 2 |
| [8 - Search & Platform Infrastructure](%D9%85%D9%8A%D8%B2%D8%A7%D8%AA/8%20-%20Search%20%26%20Platform%20Infrastructure.md) | 3 |

**Original organization:** learning experience → exam readiness → contribution → trust → institutional infrastructure → daily learning → interoperability → platform infrastructure.

# Appendix B — Features I Explicitly Rejected Earlier in the Chat

For the record — these were candidates I considered and declined as
"not killer" when we were brainstorming. They are not in the catalog
above, and their absence is deliberate:

- **Adaptive difficulty within a session** — 80% of the benefit is delivered by the Study Now queue (§6.1) for 5% of the effort.
- **Resident portfolio PDF export** — reporting, not a capability change.
- **Board-exam outcome correlation** — a research project, not a product feature.
- **Rotation-aware question scheduling** — a clever filter, not a killer.
- **Public API for external tools** — wrong user, wrong moment.
- **Multi-institution federation** — architecturally enormous, politically infeasible in the current context.
- **AI proctoring / anti-cheating** — a dark pattern, and the wrong problem to solve first.
- **AR / VR anything** — no.

---
