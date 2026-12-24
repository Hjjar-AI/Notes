---
title: 8 - Search & Platform Infrastructure
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 8 - Search & Platform Infrastructure

*The plumbing everything else stands on. None of these is flashy;
all of them unlock a class of features above.*

---

## 8.1 — Revive FTS5 full-text search

**What it is.** Replace the current `icontains` search with SQLite's FTS5 extension. The app already has the code for this (a `questions_fts` virtual table and helper functions), but nothing calls them — search runs through `LIKE '%...%'` queries, which cannot use an index and cannot rank results.

Reviving FTS5 means:

- Real-time search as you type (30 ms instead of 400 ms on a multi-thousand-row bank).
- Arabic-aware tokenization via the `unicode61` tokenizer, so "اكتئاب" matches "الاكتئاب" and diacritics are ignored.
- **Ranking** — results ordered by relevance, not by creation date, so the best match appears first.
- Prefix matching (`اكت*`) and phrase search (`"اضطراب ثنائي القطب"`) as first-class features.

**Why it's killer.** Search is the single most-used feature of any question bank, and it is currently the worst. Every resident who types "ليثيوم" into the search box and waits a full second for a full table scan has a slightly worse impression of the app. FTS5 makes search feel **instant and smart** — the way modern users expect any search box to behave.

It also unlocks a **whole class of features** that depend on good search: the point-of-care quiz, the mnemonic library, the attending-note browser. Every one of those is bottlenecked by the same slow scan today.

**What it builds on.** The `questions_fts` table and helpers already exist in the codebase as dead code. Wire them into the write path (a `post_save` signal on `Question` and `QuestionTag`) and the read path (replace the `icontains` block with an FTS5 `MATCH` query, with a `LIKE` fallback for very short queries).

**Effort.** ~1 day.

**What it unlocks.** Instant, ranked, Arabic-aware search across every surface in the app.

---

## 8.2 — PWA + offline study

**What it is.** Turn the SPA into an installable Progressive Web App with offline support. Residents can install the app on their phone home screen (no app store), and the app keeps working for their most common flows when the network drops:

- The app shell loads instantly from cache.
- The question bank (read-only), tags, categories, and tips are cached on first visit.
- A self-test can be started and completed offline, with the results queued and synced when the connection returns.
- A clear offline banner tells the user what is and isn't available.

**Why it's killer.** The app is currently usable only when the network is up. Residents study on the metro, in the hospital corridor between rounds, in a basement classroom with patchy wifi. Every one of those environments is a moment the app should be present and isn't. Offline-capable means the app becomes the *first* thing a resident reaches for, because it works everywhere, every time.

The install prompt also gives the app an icon on the home screen — the single cheapest way to raise daily active use by 2–3×, because the app stops being a bookmark and starts being a habit.

**What it builds on.** The existing frontend already detects online/offline and shows a banner. Add a Vite PWA plugin, a service worker that caches the shell and the read-only question endpoints, and a background sync queue for offline session results. The backend needs a small idempotency key on session submission so a re-sync does not double-record.

**Effort.** ~2–3 days including the offline result-sync flow.

**What it unlocks.** The app is now with the resident at every moment, not just when wifi happens to be available.

---

## 8.3 — Ward-Quick search mode

**What it is.** A dedicated lookup page optimized for the 30-second on-call query — no filters, no pagination, live results as you type, top match expandable inline. It reuses `QuestionService.get_questions` and the FTS revival (§8.1). Not killer on its own, but it doubles the app's daily-open rate.

**Why it matters.** Residents on call have a 15-minute window of peak curiosity when they meet a real patient. A dedicated lookup page that returns an answer in under 5 seconds makes the app the first thing they reach for — before UpToDate, before a textbook, before asking the senior. That is the moment the app goes from "a study tool" to "a clinical tool."

**What it builds on.** `QuestionService.get_questions` with the `search` filter, and the FTS5 revival (§8.1). The UI is one input box and a results list — one new view, no new backend endpoints.

**Effort.** ~1 day once FTS5 is live.

**What it unlocks.** A reason to keep the app open during the workday, not just at home.

---
