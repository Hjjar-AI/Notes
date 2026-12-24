---
title: 4 - Content Quality & Trust
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 4 - Content Quality & Trust

*How existing content earns belief. These features are invisible to the
end user but determine whether the bank survives its second year.*

---

## 4.1 — Psychometric question-bank maintenance

**What it is.** Every question gains a small dashboard showing:

- **Difficulty index (p-value):** fraction of users who answered correctly. Flags questions that are too easy (p > 0.95) or too hard (p < 0.20).
- **Discrimination index (point-biserial):** correlation between performance on this question and overall session performance. Flags questions where high performers do *worse* than low performers — usually a bad question, not a bad audience.
- **Distractor analysis:** every choice gets its own "was it chosen by anyone?" flag. A distractor chosen by zero users is dead weight.
- **Flag rate:** proportion of users who flagged the question (already in `QuestionFlag`).
- **Feedback-loop detection:** if the same question is answered differently by users who saw it in different sessions, flag it.

Questions that score poorly are auto-flagged for review in a new "Question Health" admin view. The attending can retire, rewrite, or re-verify.

**Why it's killer.** Trust is the only currency a question bank has. The moment a resident catches the app with a wrong answer, they mentally downgrade the entire bank. Today you have two verification states — verified / unverified — and no way to tell whether a *verified* question is actually good. A question can be marked verified by an attending, be answered correctly by 98% of users, and discriminate nothing. That question is dead weight diluting every session.

This is exactly what UWorld, Amboss, and Kaplan invest millions into. It's the difference between "a hobby question bank" and "a professionally maintained question bank." And it's a moat: the data you accumulate here cannot be replicated by a competitor starting from zero.

**Why it fits your architecture.**

- Every data point is already in the database: `Question.times_answered`, `Question.times_correct`, `UserQuestionAttempt`, `TestHistory`, `QuestionRating`.
- The math is standard psychometrics — 30 lines of Python.
- The presentation is one new admin view, following the pattern of `VerificationStats.vue`.
- A nightly cron command (`analyze_question_quality`) matches the existing `cleanup_database` / `renew_expired_users` pattern.

**Scope.** Low-medium. No schema changes. The command, the view, and the formulas. The threshold tuning is where the judgment lives.

**Why it's not #1.** It's invisible to the end user. But it is the single feature that makes the bank trustworthy at scale, and it is the cheapest of the four to build.

---

## 4.2 — Source-linked explanations

**What it is.** Every explanation gets a structured citation: `{ source: "Kaplan & Sadock's", edition: 12, chapter: 4, page: 128 }`. Then:

- On the question review page, the citation is a link that opens a small side panel with the exact reference.
- New page: **"اقرأ الفصل"** — pick a source + chapter and see every question in the bank that cites it. So a resident studying Chapter 4 of First Aid can drill exactly the questions that come from Chapter 4.
- Admin-side: a coverage map showing which chapters have questions and which are underserved.

**Why it's killer.** The single biggest complaint about any question bank is *"I don't know if I can trust this."* A citation to a specific page in a specific edition of a specific textbook is the strongest possible form of trust. It also enables the *reverse* study workflow — reading a textbook chapter and drilling the corresponding questions — which is how the most organized residents actually study.

For a *verified* question bank, this is also the killer admin tool: it makes gaps obvious. "You have zero questions from the personality disorders chapter of Stahl" is an actionable item.

**What it builds on.** `Question.source` already exists (a free string). Upgrade it to a structured reference, add one new `Textbook` model or a hardcoded enum of the 4–5 canonical sources, and one new "browse by chapter" page.

**Effort.** ~2 days plus a data-cleanup pass over existing sources.

**What it unlocks.** Verifiability, plus a chapter-aligned study path that rivals dedicated prep books.

---

## 4.3 — Attending annotations on any question

**What it is.** Any attending (or admin) can attach a **short teaching note** to any question in the bank. It appears **below the official explanation** with the attending's name and a small "attending note" badge:

> *"ملاحظة د. أحمد: في الواقع العملي، لا تنسَ أن تسأل عن تاريخ الصرع قبل وصف الـ TCA — السؤال لا يذكر ذلك، لكن في العيادة قد يكون العامل الحاسم."*

Any resident can see the note. The attending's name is attached (with permission) so residents learn who to ask for follow-up.

**Why it's killer.** The gap between "the question bank" and "what an experienced attending actually does" is enormous. Currently that knowledge lives in the attending's head, and it emerges only when a resident happens to ask. Attaching it as a permanent annotation on every question captures **institutional clinical wisdom**, one note at a time, over years.

And it has a beautiful side effect: **attendings get credit for teaching without giving a lecture**. A single note on a high-traffic question is seen by hundreds of residents. That's a much higher-leverage form of teaching than a 45-minute lecture nobody remembers.

**What it builds on.** `Question` plus a `QuestionAnnotation` model with `{ question, author, role, text, created_at }`. UI is trivial.

**Effort.** ~1 day.

**What it unlocks.** A permanently-growing layer of clinical wisdom that no other question bank has, because other question banks don't have attendings who care about a specific residency program's way of doing things.

---

## 4.4 — Peer percentiles (per-question and per-category)

**What it is.** Two anonymous comparisons on every question and every category page:

- **Per question:** *"62% من زملائك أجابوا بشكل صحيح. أنت في الـ 38%."*
- **Per category on the Dashboard:** *"دقتك في اضطرابات المزاج في المئين 45 — أدنى من متوسط زملائك."*

Never shows names. Only aggregates across the whole pool, or across a group.

**Why it's killer.** This is what makes UWorld feel alive. It answers a question residents constantly ask themselves: *"is this just hard for me, or for everyone?"* Without it, a resident has no calibration — they over-worry about hard categories and over-trust easy ones.

**What it builds on.** Global `Question.times_answered` and `times_correct` already exist and drive the current global accuracy display. The per-user percentile is a `COUNT` over `UserQuestionAttempt` compared against the user's own row. `LeaderboardService.group_leaderboard` already computes per-member accuracy — this is the same shape but exposed as a percentile instead of a rank.

**Effort.** ~1 day for per-question; ~1 day for per-category. Cheap.

**Caveat.** On a small install (10–20 users) percentiles are noisy; the display should switch to "متوسط المجموعة" when the sample size is under ~8 users.

**What it unlocks.** Calibration. Which is the entire point of a benchmark.

---
