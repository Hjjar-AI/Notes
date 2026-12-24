---
title: 2 - Exam Preparation & Readiness
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 2 - Exam Preparation & Readiness

*How the resident answers the only question that matters in the last
three months of prep: "am I ready?"*

---

## 2.1 — Repeatable practice tests ("Arab Board Mock #3")

**What it is.** A named, reusable exam template: `title`, `question_count`, `difficulty_mix`, `topic_mix`, `time_limit`, `blueprint`, `is_public`. A resident starts it any time, as many times as they want, and gets a fresh draw each time. It is not scheduled — it is self-serve. The bank ships with a curated set ("Arab Board Mock #1" through "#10", "Syrian Board Rapid Fire", "Child Psychiatry 40Q"), and admins can author more.

**Why it is killer.** This is the thing every board-prep user actually asks for. Today the app has `master_exams` (scheduled events an attending must publish) and `blueprints` (admin weight templates that are not user-facing). Neither is a *test you can just take*. That gap is why a resident who wants to sit a full 100-question mock right now cannot do it in your app — they have to go somewhere else. The moment you ship this, the app becomes a board-prep product, not just a question bank.

It is also the most natural monetization surface if one is ever needed. "Free question bank. Pro unlocks all 20 mock exams." Every competitor in this space does exactly this.

**Why it fits your architecture.**

- `Blueprint` already models the weights. A practice test is `{ blueprint, title, duration_minutes, question_count, difficulty_overrides }`.
- `ExamSession` already records a scored session. A practice test run is a session with a `test_template_id` FK.
- `TestHistory` already stores results. Filtering history by template gives the resident their "Mock #3, attempt 4 of 6" trajectory.
- The runner is `/exam/question` — unchanged.
- `MAX_QUIZ_QUESTIONS = 200` already caps the size.

**Scope.** Low. One new model (`PracticeTest`), one admin view (following the `Blueprints.vue` pattern), one resident-facing list, and one `StartSessionView` branch. The hardest part is curating the twenty templates, which is an editorial task.

**Why not #1.** It is a strong feature that sits inside the exam flow. It does not teach anything new — it packages what is already there.

---

## 2.2 — Timed mock exam event + countdown

**What it is.** Not a blueprint session. An *event*:

- Admin schedules a "Mock Exam" — name, date/time, duration, blueprint, question count.
- Every doctor sees a countdown on the Dashboard: **"الامتحان التجريبي بعد 3 أيام"**.
- On the day, the exam opens for a fixed window (e.g. 3 hours). Users who miss the window can take it in "make-up" mode without the leaderboard entry.
- Results are ranked across everyone who took it — same features as the group leaderboard, but for one event.
- The event is saved forever. Users can review the exam afterwards and see which questions they missed.

**Why it's killer.** This is what turns the app from "individual study tool" into "residency program infrastructure." A mock exam that everyone takes *at the same time* creates a shared reference point: "in the August mock, the cohort average was 62% — you got 71%." That is the single most motivational object in exam prep.

**What it builds on.** `Blueprint`, `Group` and `LeaderboardService`, and the existing exam session machinery. The new pieces are: a `MockExam` model with a scheduled time, a "currently open" gate, and a results view.

**Effort.** ~3–4 days.

**What it unlocks.** The app is now a program tool, not just a personal one. This is what justifies expanding from one hospital to a residency network if that ever becomes a goal.

---

## 2.3 — Exam readiness prediction (هل أنا جاهز؟)

**What it is.** One **composite score**, shown on the Dashboard as a large gauge from 0 to 100, with three components:

- **Accuracy component** — recent 30-day accuracy across all modes, weighted by question difficulty.
- **Coverage component** — what fraction of the verified question bank has the resident attempted at least once, weighted by board-typical category weights.
- **Retention component** — how well they perform on SRS-due questions.

Below the gauge, three lines: *"Your accuracy is 78% (strong). Your coverage is 42% (weak — you haven't seen enough pediatric content). Your retention is 88% (strong)."*

And one number that matters most: **"نسبة الجاهزية للامتحان: 71%"** — a single trajectory line over the last 12 weeks, so a resident can see themselves climbing.

**Why it's killer.** Residents live with a single anxiety: *am I ready?* The app currently gives them many small numbers but no answer. Combining them into one **calibrated** score answers that question. When it's 90%, they know to take the exam. When it's 55% and the exam is in 8 weeks, they know to panic — and the app tells them *what specifically to do*.

This is the single most emotionally resonant feature I can think of for a board-prep app. Every resident will open the app *just to see the number*.

**What it builds on.** Every component already exists: Accuracy → `AnalyticsService.get_user_performance_trend`; Coverage → `UserQuestionAttempt` count / `Question.objects.filter(verified=True).count()`, weighted by a board-weighting factor; Retention → accuracy on SRS-due questions in the last 30 days.

**Effort.** ~2 days, plus a week of iterating on the formula weights with real data.

**What it unlocks.** The single most-retweeted feature of every exam-prep app ever built. This is what a resident screenshots and shows their study group.

---

## 2.4 — Board exam countdown with pacing calculator

**What it is.** A resident enters their **actual board exam date**. The app then:

1. Displays a **countdown card** on the Dashboard: **"باقي 47 يوماً على امتحانك"**.
2. Computes a **required daily pace**: if there are 3,200 verified questions and 1,800 the resident has never seen, they need 38/day to cover everything before the exam.
3. Shows a **trajectory chart**: at your current pace, you'll finish coverage at 92% by exam day. Below 100%, the chart shows in red: **"أنت متأخر — تحتاج إلى مضاعفة وتيرتك."**
4. Sends a **weekly email or in-app notification** with the trajectory update.

**Why it's killer.** Every resident in the last 3 months before their exam has the same daily question: *"am I on pace?"* — and no tool tells them. They just study in a fog of anxiety and hope.

This feature converts a vague feeling into a **specific, actionable number**. It changes behavior immediately, because the resident opens the app every day to see the countdown tick down and their pace either improve or lag. And it's *self-correcting*: if the pace is behind, the app pushes a harsher daily plan.

**What it builds on.** `User.exam_date` (one new field), `UserQuestionAttempt` coverage, `StudyPlanner.target_questions_per_day`. The chart is one Chart.js line.

**Effort.** ~1 day. It's almost entirely UI over data that already exists.

**What it unlocks.** This is the feature that makes a resident open the app every single day for the last 100 days of prep. That's the most valuable window in the entire board-prep cycle.

---

## 2.5 — Time-capsule exams (جلسة 15 مارس)

**What it is.** Every finished session is saved by name — `"جلسة 15 مارس — اضطرابات المزاج — 42 سؤال"` — not just as an anonymous row in `TestHistory`. Users can open the archive and retake the exact same session at any later date. The app shows the delta: *"في 15 مارس: 62%. اليوم: 84%. تحسن +22 نقطة."*

**Why it matters.** Every study system tells you your current accuracy. Almost none tell you your *trajectory on the same material*. Retaking the exact same questions — not the same category, the exact same questions — is the single cleanest way to measure real improvement, because it removes the variance of drawing different questions.

It also gives the SRS dashboard a much stronger narrative. Instead of "your accuracy is 78%", the app can say *"قبل شهرين أخطأت في 16 سؤالاً في هذا الوسم. اليوم أخطأت في 3."* That sentence is what makes a resident open the app every day.

**What it builds on.** `TestHistory` already records every completed session. The new pieces are: (a) a `session_questions` snapshot column so the original question list is stored, (b) a "retake" action that starts a fresh session against that snapshot, (c) a delta computation between the two sessions' results.

**Effort.** ~1.5 days.

**What it unlocks.** The "you've improved" story that every study app wants to tell but almost none can tell cleanly. Feeds directly into the readiness prediction (§2.3) and the Program Director dashboard (§5.2).

---

## 2.6 — Weak-area auto-drill (اختبرني في أضعف تصنيفاتي)

**Why it matters.** The analytics page already computes accuracy per category and per difficulty. But it's read-only — a chart. There is no button that says "drill me on my three weakest categories".

**What already exists:**

- `AnalyticsService.get_category_coverage` — per-category accuracy.
- `AnalyticsService.get_difficulty_stats` — per-difficulty accuracy.
- `QuestionService.get_questions` — accepts category/difficulty/tag filters.
- `StartSessionView` — accepts `category`, `difficulty`, `tags_filter`.

**The feature:** a single button on the Dashboard and on the Analytics page:

> "اختبرني في أضعف تصنيفاتي" → reads the user's own performance trend, picks the bottom 3 categories by accuracy (with a minimum answer count to avoid noise), and pushes to `/self-test` with those filters pre-filled.

**Effort:** ~half a day. The backend already returns everything needed. This is mostly a frontend convenience feature, but it *feels* like the app knows you.

---
