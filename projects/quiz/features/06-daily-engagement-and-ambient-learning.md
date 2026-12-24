---
title: 6 - Daily Engagement & Ambient Learning
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 6 - Daily Engagement & Ambient Learning

*How the app becomes a habit. Each feature here removes a decision the
user has to make, or moves the app into a moment where the user was not
previously reachable.*

---

## 6.2 — Sprint mode (جلسة سريعة)

**What it is.** A single Dashboard button that starts a 30-question, 10-minute session from a mixed pool. No setup, no filters, no configuration. The user clicks, then answers. At the end, it shows the score and offers "تحدي نفسك مرة أخرى" — with a personal-best record.

Why this exists as a distinct feature rather than just "a short session":

- **30 questions** is the right number for a 10-minute session at a resident's reading speed.
- **10 minutes** fits the elevator ride, the coffee line, the gap before rounds.
- **Zero setup** is the whole point. Every other mode asks the user to choose something. This asks nothing.

Track a personal best ("أفضل نتيجة لك في جلسة سريعة: 27/30") and put the number on the Dashboard, next to the streak card.

**Why it's killer.** Study apps die on the "I'll do it later when I have time" problem. Sprint mode removes the "when I have time" requirement by defining the minimum viable session as 10 minutes. It also gives a *score* to chase, which is the core of why daily games like Wordle and NYT Mini work.

The kill shot: it costs the user nothing to try. On their worst day, a resident can do one sprint. And a resident who does a sprint does not skip the day — the streak survives, and the habit continues.

**What it builds on.** Everything. It's a preset over `testSessionStore.start`. It's literally "a self-test with fixed parameters".

**Effort.** ~half a day.

**What it unlocks.** Daily active use on the days the resident has no plan. That is the majority of days.

---

## 6.3 — Point-of-care quiz (اختبرني على هذه الحالة)

**What it is.** A tiny mobile-first page, reachable in two taps from the Dashboard or as a PWA shortcut:

1. Attending asks you about a patient with, say, **catatonia**.
2. You open the app, type "catatonia" into one box.
3. You get:
   - **DSM-5-TR diagnostic criteria** for catatonia, formatted for quick reading.
   - **5 questions** on catatonia from the bank, ready to take right now — no setup, no filters, no session to configure.
   - **3 flashcard-style facts** from the bank's explanations on catatonia, randomized.
4. The whole flow is under 30 seconds from open to first question.

**Why it's killer.** Right now this app is a *home study tool*. This makes it a *bedside tool*. Completely different mode of use, completely different value proposition.

The behavioral insight: a resident on rounds with a real catatonia patient has a 15-minute window of peak curiosity. That's the single highest-retention moment in adult learning — you remember what you look up when you *need* it. Right now the app does not exist in that window. With this, it becomes the thing a resident reaches for before UpToDate.

**What it builds on.** `QuestionService.get_questions` with a search filter, `Category` names, `Question.explanation`. The DSM criteria are a new small reference table an admin maintains (or a hardcoded JSON file for the 40 most common psychiatric diagnoses — this is a fixed reference, it doesn't change).

**Effort.** ~2 days.

**What it unlocks.** Daily active use, in the hospital, at the moment of learning. This is the single biggest retention lever in the entire list.

---

## 6.4 — Ambient micro-learning via Telegram

**What it is.** A Telegram bot that DMs the user 3 questions a day, drawn from their SRS-due queue and weak areas, with inline buttons for the choices. The user answers between patients, in the elevator, on call. Their responses feed the same `UserQuestionAttempt` table as in-app sessions. Streaks, SRS scheduling, and weak-area detection all continue to work.

**Why it's killer.** It changes the app from a *destination* — "I will sit down and study" — to an *ambient trainer*. Psychiatrists on call have no 30-minute study blocks. They have 90-second gaps. Every in-app feature you build assumes the user has made time to open the app. Ambient delivery removes that assumption entirely.

The Telegram import already exists in the admin panel. Your team understands the platform. The infrastructure is one bot + one polling loop, and the Telegram Bot API is well-documented and stable. The user does not need a new account; they need to `/start`.

**Why it fits your architecture.**

- The SRS service is already the source of truth for "what to ask next" (`SRSService.due_question_ids`).
- `TestHistory` already records mode; a new mode `telegram` (or reuse `study`) records where the answer came from.
- The bot answers flow through `SRSService.record_attempts_bulk` — no duplication of the scheduling logic.
- Confidence tracking (feature #5) works in inline buttons: two extra buttons for "متأكد" / "غير متأكد".

**Scope.** Medium. One Python service, one bot token, one conversation state machine. The hard part is not the code — it's the rate-limiting policy so a user does not get spammed and the daily-card design so the message reads well in Telegram's narrow bubble.

**Why it's not #1.** It's an alternative surface, not a different product. But it dramatically expands where the app can reach, and in a market where residents are on-call at 3 a.m. with a phone in hand, that is where the learning actually happens.

---

## 6.5 — "What's my worst question?"

**What it is.** A small card on the Dashboard that shows the single question the resident has gotten wrong the most times (from `UserQuestionAttempt.wrong_count DESC LIMIT 1`). It sits there, unmoving, week after week, until they get it right. That one number on the Dashboard is more motivating than any chart.

**Why it's killer.** One number, on the Dashboard, that refuses to go away. It's an itch the resident cannot scratch without answering the question correctly. No chart, no breakdown, no filters — just "هذا السؤال أخطأت فيه 5 مرات." There is something fundamentally compelling about a specific, named, personal failure that no statistic can match.

**Effort.** One query, one tile. Half a day.

**What it unlocks.** The most personally motivating element on any screen, for essentially zero build cost.

---
