---
title: 5 - Social & Institutional Infrastructure
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 5 - Social & Institutional Infrastructure

*How a residency program adopts the app. These are the features that
turn "a tool residents use" into "the tool the program requires."*

---

## 5.1 — Attending-authored master exams

**What it is.** A distinct workflow for attendings (not admins):

1. Attending opens "الامتحانات المرجعية" and clicks "امتحان جديد".
2. They search/filter the question bank like a normal list, and click a checkbox on each question they want to include.
3. They set: name, scheduled window (e.g. "available Tuesday 9am–11am"), and which group of residents it applies to.
4. Residents in that group see **"امتحان: [name]"** on their Dashboard. On the day of the window, it opens.
5. Attending gets a live results dashboard as residents finish: average, per-question difficulty, which residents are struggling.

**Why it's killer.** This is what *actually happens before every rotation exam*. An attending spends a weekend picking 50 questions, writes them up in a Word document, prints them, photocopies them, hands them out, then spends three evenings grading. That entire workflow collapses into two hours of clicking.

And there is a version of this that matters even more: the attending who teaches the Thursday lecture wants to give a 10-minute quiz on what was just taught. Currently impossible. With this, it's two minutes of setup.

**What it builds on.** `Blueprint`, `Group`, the whole exam session machinery. The new piece is a `MasterExam` model that wraps a hand-picked `question_ids` list plus an optional scheduled window and an audience.

**Effort.** ~3 days.

**What it unlocks.** The attendings start using the app, not just the residents. That's how you get institutional buy-in.

**Note on status.** `MasterExam` and the entire master-exam workflow were already shipped in a prior merge (see `apps/exams/views_master.py`). What remains from this description is the *attending-facing UI polish* and the "Thursday lecture quiz" use case.

---

## 5.2 — Program Director dashboard (longitudinal cohort view)

**What it is.** A distinct section, visible only to admins (and possibly to a new `director` role):

- **Per-resident readiness score** — a computed composite of accuracy, streak, coverage, SRS health, and mock exam scores. Shown as a gauge (green/yellow/red).
- **Cohort timeline** — for every resident in a group, a small sparkline of their weekly accuracy over the last 12 weeks. Spot who's improving and who's plateauing.
- **Readiness flags** — "3 residents below 60% for 3+ weeks, no improvement" surfaced as a small list at the top.
- **Cohort comparison** — aggregated category weaknesses: *"the resident class is weak on pediatric anxiety across the board."*
- **Export to PDF** — a one-page report per resident for semi-annual reviews.

**Why it's killer.** This is the feature that makes the app *institutional*. Right now, the app is a tool for individual residents. With this, it becomes the tool a program director uses to know who is ready for their board exam and who needs intervention. That is the single most valuable thing a residency program wants and the single hardest thing to build without a system like this.

It also has a natural feedback loop: a PD who uses the tool for one cohort advocates for it with the next cohort. The app spreads through the institution.

**What it builds on.** `StudySession`, `UserQuestionAttempt`, `TestHistory`, `AnalyticsService.get_user_weak_categories`, `LeaderboardService.group_leaderboard`. Everything is already computed. This is one new page, one new serializer, and one new aggregation service.

**Effort.** ~3–4 days for a solid first version.

**What it unlocks.** Admin-level buy-in. And the difference between "the residents use this tool" and "the program requires residents to use this tool."

---

## 5.3 — Live lecture mode (وضع المحاضرة)

**What it is.** An attending opens a **live session** from the app. Residents in the room see a **join code** on the projector. Everyone's phone is now a clicker. Every question pushed to the room displays on the projector with a live bar chart of responses — how many picked A, B, C, D. After 20 seconds, the correct answer reveals with a small explanation.

At the end of the lecture, every resident automatically receives the questions they got wrong in their **wrong-answer notebook**, tied to the lecture's tag.

**Why it's killer.** This is the feature that makes the app *visible to attendings*. Right now attendings do not touch the app. But every attending in every residency program wants a Kahoot-style quiz tool for their lecture, and none of them want to run it through Kahoot (which is not medical, has no clinical content, and requires the questions to be retyped).

With live lecture mode, the attending opens the app once, clicks a filter ("all questions tagged 'mood disorders' that I verified"), and starts. The residents see real questions from their own bank. And afterwards, their wrong answers are already queued for SRS review — so the lecture *feeds the study system automatically*.

**What it builds on.** WebSocket or a lightweight polling channel; the existing question fetch and grading; the wrong-answer notebook. A new `LiveSession` model holds the current question id, the answer distribution, and the participant list.

**Effort.** ~4–5 days including the real-time piece.

**What it unlocks.** Attending engagement. Once an attending has used this once in front of 20 residents, the app is now part of their teaching, not just the residents' studying.

---

## 5.4 — Attending-assigned homework with completion tracking

**What it is.** An attending (not just an admin) can:

1. Create an **assignment**: "Read Chapter 4 of Stahl, complete 30 questions tagged 'antidepressants', due Friday."
2. Assign it to a **group** or to **specific residents**.
3. See a **completion dashboard**: who did it, who didn't, average score, most-missed questions.
4. Residents see **"واجب: [name] — 5 أيام متبقية"** as a card on their Dashboard.

**Why it's killer.** This is what *replaces the current WhatsApp workflow* in every residency program. Right now, an attending sends a WhatsApp message: "read chapter 4 and do questions on it". Then three residents do it and twelve don't. Then nothing happens.

With assignment tracking, the attending sees exactly who did it, and the residents know they are being tracked. The peer pressure alone is worth more than the app's entire content library.

And the completing-residents data flows straight into the program director dashboard. So an attending who assigns work is now contributing to a longitudinal record of each resident's progress, without doing any extra work.

**What it builds on.** `Group`, `TestHistory`, the question filter machinery. A new `Assignment` model with `assigned_by`, `assigned_to_group`, `question_filter` (JSON — same shape as the self-test filter), `due_date`. Completion is computed from `TestHistory` rows within the date window that match the filter.

**Effort.** ~3 days.

**What it unlocks.** The app becomes the thing attendings use to run their teaching, which is the single strongest signal that the app is now institutional infrastructure.

---

## 5.5 — Buddy system (رفيق الدراسة)

**What it is.** Two residents opt in to be **study buddies**. Consensual, symmetric. Each sees:

- The other's **current streak** (encouraging, not competitive)
- A single "nudge" button they can press at most once per day: **"رفيقك لم يدرس اليوم"**
- A small "comparison" widget: **"أنت ورفيقك أكملتما 42 سؤالاً هذا الأسبوع"** — always framed as a *pair* number, not a competition
- When one of them hits a 30-day streak, the other gets a small congratulations notification

**Why it's killer.** Behavioural science is unambiguous here: **one accountability partner is worth more than any other behaviour-change intervention.** Duolingo, Strava, and every successful fitness app have learned that the social graph is the retention graph.

For a residency program, this is trivially easy to adopt: two residents say "let's be buddies", the admin clicks one checkbox, done. And it's asymmetric to the group leaderboard — no ranking, no shame, only mutual encouragement.

**What it builds on.** `Group` machinery minus the group, plus one new `StudyBuddy` model `{ user_a, user_b, created_at }`. The nudge is one push notification.

**Effort.** ~1 day.

**What it unlocks.** The single most effective retention mechanic in consumer behavior science, at almost no cost.

---

## 5.6 — Real exam intel network

**What it is.** A private, anonymized channel where residents who have *just taken the real board exam* submit:

- Categories or specific topics that appeared (dropdown, multi-select)
- Rote factual items that were tested ("they asked 3 questions on the exact lithium level threshold")
- Any question format surprises ("lots of long pediatric stems this year")
- Anonymously — no attribution

The program admin sees an aggregate: **"Q1 2026 cohort reported: high emphasis on antipsychotic side effects, low emphasis on child psychiatry."** Residents in the next cohort see "focus areas" derived from this.

Optionally: if a resident sees an exact match to a question in the bank, they can flag it as **"ظهر في الامتحان الحقيقي"** with one tap. Those flags rank questions in the bank with a "high-yield" badge.

**Why it's killer.** Every residency program has a WhatsApp group where this conversation happens informally, and every resident going into the exam asks "what should I focus on?" The knowledge exists. It's just never captured, and it's lost after a single cohort.

Channeled into the app, this becomes an accumulating asset: **each cohort makes the preparation of the next cohort better.** The app is now not just a study tool — it's a **compounding institutional memory**.

**What it builds on.** A small `ExamIntelReport` model. One form, one aggregate view, one badge on questions.

**Effort.** ~1.5 days.

**What it unlocks.** A moat no competing app can build. Once 5 cohorts have contributed, the app has intel no competitor has, and no resident would leave for a competitor that doesn't.

---
