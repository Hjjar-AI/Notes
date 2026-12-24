---
title: 3 - Content Production & Peer Contributions
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 3 - Content Production & Peer Contributions

*How new content gets made. Every feature here converts an existing human
activity into a content pipeline the app can consume.*

---

## 3.1 — Resident-authored question competition

**What it is.** A monthly, gamified, admin-curated contest:

- Every resident gets a personal "questions I've submitted" dashboard.
- When a resident submits a question and an attending verifies it, they earn credit: `+10` for accepted, `+50` if the attending marks it as "excellent", `-5` for duplicates.
- A public monthly leaderboard in the group leaderboard view ranked by *accepted questions this month*.
- A small badge on verified authors' profiles: **"مساهم ذهبي"** for 50+ accepted questions.

**Why it's killer.** It turns content production from an admin chore into a status game. Every residency program has 2–3 residents who *want* to write questions but have nowhere to publish. This gives them an audience, a score, and bragging rights. The attending's verification workflow stops being a burden and becomes a quality gate.

The secondary effect is subtler but bigger: **residents who write questions learn more than residents who only answer them.** The act of authoring forces them to consult guidelines, think about distractor design, and understand the differential. This is a well-documented learning effect. You're not just producing content — you're producing better residents.

**What it builds on.** `Question.created_by_user`, `Question.verified`, `Question.verified_by` already exist. `User.trust_score` already tracks verified-question ratio. You need one field (`is_excellent: Boolean` on `Question`), one monthly aggregation query, and one leaderboard component that reuses `LeaderboardService`.

**Effort.** ~1.5 days.

**What it unlocks.** A content pipeline that scales without hiring, and a resident cohort that is *proud* of its question bank.

**Note on status.** The reputation economy — `User.author_rank` and its six-tier ladder — was implemented in batches 1–3. The competition wrapper (monthly leaderboard, `is_excellent` flag, badges) is the remaining piece.

---

## 3.2 — Textbook chapter → AI-drafted questions (with admin review)

**What it is.** An admin uploads a PDF chapter from a textbook (or a Word document, or raw text). The system:

1. Extracts the text
2. Drafts 15–30 questions in the standard format — stem, 4 choices, correct answer, explanation citing the paragraph it came from
3. Presents them in a **review queue** with the source paragraph visible next to each draft
4. The admin approves, edits, or rejects each one, then bulk-verifies the approved set

**Why it's killer.** Content production is the binding constraint of every question bank. A single textbook chapter that currently takes an author 4 hours to convert into 20 questions now takes an admin 30 minutes of review. That's a **10× throughput** increase on the single hardest part of running this app.

And the pre-written prompt is grounded in a source — the questions cite the exact paragraph, so quality is high and hallucination is catchable. It's not "the AI wrote questions"; it's "the AI *drafted* questions from a specific paragraph that the admin can verify against."

**What it builds on.** `ImportService` already handles file parsing. `Question` already has `verified_by` / `verified_at`. The AI call is the new piece. Runs admin-only, throttled, and every draft is marked `ai_drafted=True` until a human approves it.

**Effort.** ~3 days for the pipeline + review UI. The prompt itself is a day of iteration.

**What it unlocks.** The question bank can grow 10× faster than the resident-authoring pipeline alone. This is the piece that makes 5,000 questions feel achievable in a month.

---

## 3.3 — Adversarial peer review (هجوم الأقران)

**What it is.** Before a question gets the admin's verification stamp, it goes through a **peer attack phase**. Any resident can open an "attack" on a pending question and try to break it:

- "Choice C is also technically correct"
- "The stem assumes a fact not in the guidelines"
- "The explanation is wrong"
- "This is a duplicate of question #2847"

Each attack has an **upvote/downvote**, and the question cannot be verified until either (a) no unresolved attacks exist, or (b) the admin explicitly overrides them.

**Why it's killer.** Every question bank has this problem: someone writes a question, someone else "verifies" it, and three months later a resident finds a flaw. By then the question has already been taken by 40 people, and its accuracy stats are permanently polluted.

Adversarial peer review catches flaws **before** the question is released. It also gamifies the reviewing process, which is the hardest part of running a question bank — nobody wants to spend 30 minutes reviewing someone else's question. Now there's an attacker's reward: **"قضيت على 12 سؤالاً معطوباً هذا الشهر"**.

**What it builds on.** `QuestionFlag` already exists for post-release flagging. This is the same mechanism, applied *pre*-verification, plus a small `QuestionAttack` model with a voting field.

**Effort.** ~2 days.

**What it unlocks.** Higher-quality verified questions with less admin work. The gate becomes a collaboration, not a bottleneck.

---

## 3.4 — Ward-round capture (من الجولة السريرية)

**What it is.** A tiny persistent floating button in the mobile PWA: **"التقط حالة"**. When a resident sees a clinically interesting patient on rounds, they tap it, and:

1. A voice recorder opens. They speak: *"شاب عمره 22، أعراض ذهانية حادة، بدأ الكانابيس قبل أسبوعين، فصام أم ذهان محرض بالحشيش؟ ضلالات اضطهادية، لا هلوسات سمعية."*
2. The app saves the voice note with a timestamp and a location field (**"الجولة الصباحية — قسم 3"**).
3. That evening, the resident opens a queue called **"حالات اليوم"**, listens to each 30-second note, and **converts it into a case question** with two or three taps: the voice note becomes the case stem, they add 2–4 sub-questions, and submit for peer review.

**Why it's killer.** The single most underused study resource in every residency program is the **actual patients the residents see every day**. Currently that value evaporates by evening. Attaching it to a question costs 60 seconds on the round and 5 minutes in the evening, and it produces a question that:

- is grounded in a real case (memorable forever),
- was written by the resident (protégé effect),
- enters the shared bank (community benefit),
- is verified by an attending (institutional quality).

The result: the app's content pipeline is fed by the *clinical exposure the residents already have*, which is the single richest source of new material in any residency.

**What it builds on.** Voice capture, `Case` model, peer review. All reused.

**Effort.** ~2 days for the capture flow; the conversion UI is one form.

**What it unlocks.** Content production from the residents' own clinical lives. This is the highest-leverage content pipeline in the entire list, because it needs almost no admin involvement.

---

## 3.5 — Peer teaching mode (اشرح لزميلك)

**What it is.** When a resident gets a question wrong and then later gets it right, the app offers:

> *"هل تريد أن تشرح لزملائك لماذا هذه الإجابة صحيحة؟ سجّل شرحاً في دقيقة واحدة."*

The resident records a **30–60 second voice note** explaining the question. Other residents, when they encounter the same question, can listen to a colleague's explanation in addition to (or instead of) the written one. The voice notes are ranked by upvotes and by the explainer's recent accuracy on that topic.

**Why it's killer.** The single most studied phenomenon in medical education is the **"protégé effect"**: students who explain material to others learn it 2–3× more durably than students who just study it. Every resident knows this, nobody does it, because there's no easy way to actually do it.

This makes the easiest, most effective study technique into a one-tap action. The secondary effect is even bigger: the app accumulates a **library of peer explanations** in Arabic — which does not exist anywhere. Every resident who joins has access to a growing corpus of explanations *in their own language, from their own colleagues*.

**What it builds on.** Voice recording via MediaRecorder API, storage via `MEDIA_ROOT`, playback in the question review. New `ExplanationRecording` model.

**Effort.** ~3 days.

**What it unlocks.** A feature that no other medical tool has, and one that every resident will use because it's *also* better for the person explaining.

---

## 3.6 — Mnemonics library

**What it is.** A community-curated library of psychiatric mnemonics, attached to **concepts**, not questions:

- **SIGECAPS** for depression
- **DIGFAST** for mania
- **ABCDEFGHI** for capacity
- **TCA overdose**: "Tri-Cyclics are Cardiotoxic and Convulsant"
- **NMS** vs **Serotonin syndrome** comparison table
- **Wernicke's**: Confusion, Ophthalmoplegia, Ataxia (COA)

Any resident can contribute. The most-upvoted ones rise to the top. When a resident gets a question wrong that relates to a mnemonic (tagged on the question), the mnemonic appears in the explanation card. A dedicated **"مكتبة المختصرات"** page lists them all, searchable.

**Why it's killer.** Mnemonics are how medicine is actually memorized. Every resident already has a private collection of them, usually in the back of a notebook. Elevating them into a shared, searchable, upvote-ranked library means the **best** mnemonic surfaces for every concept, new residents inherit the accumulated wisdom of every prior cohort, and the mnemonics library becomes a **reason to visit the app** even when not answering questions.

**What it builds on.** A tiny `Mnemonic` model: `{ text, concept_tags, mnemonic, upvotes, contributor }`. `Question.tags` links questions to mnemonics by tag.

**Effort.** ~1 day.

**What it unlocks.** A reason to keep the app installed and open even during non-study hours. And the single most shared content type on medical social media.

---
