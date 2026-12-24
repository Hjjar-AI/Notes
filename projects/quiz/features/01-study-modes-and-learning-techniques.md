---
title: 1 - Study Modes & Learning Techniques
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 1 - Study Modes & Learning Techniques

*New ways to interact with a question. Each one changes what cognitive
skill the app exercises, not just what it displays.*

---

## 1.2 — Reverse mode (اعرف التشخيص من الشرح)

**What it is.** A display toggle in self-test and study modes. Instead of showing the question stem and asking for the answer, it shows:

- The **explanation** (verbatim, from the bank)
- The **correct answer** highlighted
- The stem **hidden**

Then asks: *"ما هو التشخيص / الدواء / المفهوم؟"* — the resident must type or select what the explanation is describing.

**Why it's killer.** It's a completely different cognitive skill. Regular questions test **recognition** — "which of these 5 is right?". Reverse mode tests **recall** — "given the reasoning, what is the subject?". Recognition is easy and shallow. Recall is what actually gets tested in front of a patient, in front of an attending, in front of an exam committee.

This is the single cheapest way to make the existing content more valuable. It uses the same questions, the same explanations, the same SRS state. It's a display mode, not a content change.

**What it builds on.** Everything. `Question.explanation`, `Question.correct_answer`, `ExamService.get_question` — one new branch that swaps the payload shape, and one new component on the frontend.

**Effort.** ~1.5 days for a solid version. Two more days for a text-input variant with fuzzy matching.

**What it unlocks.** Doubles the effective value of every question already in the bank. No new content required.

---

## 1.3 — Oral exam simulation (viva / OSCE mode)

**What it is.** A completely separate test mode built for the oral boards. Not multiple choice. The resident sees a **short case stem** (or a clinical scenario in a speech bubble), then must:

1. **Type or speak their differential** (free text, not multiple choice)
2. **Ask for investigations** — the app reveals results on request, one click each
3. **Give a management plan**
4. **Answer 2–3 follow-up questions** that the app reads back after their initial answer

Each stage has a **model answer** and a **rubric** ("must mention lithium toxicity", "must mention dialysis if > 2.0"). The resident scores themselves, or a peer does.

**Why it's killer.** Every psychiatry resident in the Arab world prepares for an **oral exam**. The single most stressful part of board prep is sitting in a room with two examiners watching you think out loud. Right now this app prepares you for the written only — which is why residents use it for six months and then abandon it for the oral prep period, exactly when they need it most.

This is the feature that stops the app from being "just another MCQ bank."

**What it builds on.** `Question` and `Case` — the case stem is the opening. The follow-ups are questions with a free-text answer field. Add a `CaseStep` model that chains (stem → differential → investigation → management → follow-up) with a rubric per step.

**Effort.** ~5–6 days. The self-scoring rubric UI is the bulk of the work.

**What it unlocks.** Covers the *entire* board prep cycle. The app becomes the resident's single source through the whole exam year, not just until they finish the written.

---

## 1.4 — Branching clinical simulations

**What it is.** Not a quiz — a *narrative*. A patient walks in. You choose:

- **Ask about suicidal ideation** → reveals a specific response
- **Start an SSRI** → triggers a specific side-effect at a specific time
- **Order lithium level** → reveals a value that changes the whole case

Every choice has a **consequence**. Some branches lead to good outcomes (patient discharged stable). Some lead to bad ones (serotonin syndrome at day 5, missed diagnosis, readmission). At the end, the app shows a **decision tree** of every choice you made, and compares it against the "gold path" and against **what your colleagues chose**.

**Why it's killer.** Learning through consequence is qualitatively different from learning through recall. Residents remember the case where they gave an MAOI to a patient already on an SSRI for the rest of their career. The app can now *give them that case*, safely. There is nothing like this in any Arabic medical education tool.

The secondary effect: it teaches **sequencing** — which is what actual clinical competence is. Knowing that "the answer is ECT" is not the same as knowing *when* ECT is appropriate relative to trying a second antidepressant.

**What it builds on.** The `Case` model, extended with `DecisionNode` children. The test engine is a state machine that stores choices in the session. The "what your colleagues chose" data comes from aggregating `CaseChoiceAttempt` rows.

**Effort.** ~6–8 days for the first version, mostly the editor and the tree visualizer.

**What it unlocks.** A content type that is genuinely impossible in a textbook and easy in an app. This is the single most *demonstrable* feature you can show to another program.

---

## 1.5 — Discrimination drill (الفروق الخفية)

**What it is.** A dedicated mode that pulls only from a **hand-curated set of confusing pairs** and drills them back-to-back:

- Bipolar I vs Bipolar II
- OCD vs OCPD
- Schizophrenia vs Schizoaffective
- Catatonia vs NMS
- Dementia with Lewy Bodies vs Parkinson's Disease Dementia
- PTSD vs Acute Stress Disorder
- GAD vs adjustment disorder
- Somatic symptom disorder vs illness anxiety disorder
- Anorexia vs bulimia (the crossover presentation)
- Selective mutism vs social anxiety in children

Each pair is a two-question mini-session: first the "left" side, then the "right" side, back to back, with the difference explicitly highlighted in the explanation. Then a week later, SRS resurfaces both, so the discrimination is tested *together*, not in isolation.

**Why it's killer.** **Every single one of these pairs appears on every psychiatry board exam.** Every one. And every one of them is where students lose the most points — not because they don't know either condition, but because they can't tell them apart under exam pressure.

No question bank does this. They give you a random shuffle that occasionally shows two similar conditions six hours apart. The deliberate, back-to-back comparison is what makes the difference stick.

**What it builds on.** A new admin-maintained "discrimination pair" table (a list of `[question_id_a, question_id_b]` with a note on the difference). The rest is a session variant over the existing engine.

**Effort.** ~1.5 days for the engine, plus a few hours of curation.

**What it unlocks.** A study mode that residents can't get anywhere else. This is the type of feature that gets passed between residency programs by word of mouth.

---

## 1.6 — Autopsy mode (delayed error review)

**What it is.** Every finished session goes into a **"cooling"** period. Exactly **7 days after** a session where the resident got questions wrong, those questions resurface as a special **"جلسة تشريح"** on the Dashboard:

> *"قبل أسبوع أخطأت في 8 أسئلة. حان وقت المراجعة."*

The resident answers the same questions again. The app compares their **before** and **after** answers. If they got it right this time, the question moves to a "durable" state. If they got it wrong *again*, the app flags it as a **persistent gap** and immediately schedules it into SRS at a much shorter interval.

**Why it's killer.** There's a well-known learning phenomenon: the value of a mistake is entirely determined by **how long after the mistake you review it**. Immediately after — you remember nothing new. Days later — you've forgotten enough that the review *forces* reconstruction. One week is the sweet spot.

No app does this. Every app reviews mistakes immediately (which is wasted effort) or via SRS (which is scheduled by algorithm, not by failure). Autopsy mode is a **third scheduling axis** specifically for errors, tuned to the actual memory science.

The "persistent gap" flag is what makes it powerful for the program director view — a resident with 40 persistent gaps across categories is failing their preparation in a way that a simple accuracy number will never show.

**What it builds on.** `TestHistory`, `UserQuestionAttempt`, plus a new `SessionAutopsy` scheduler that fires 7 days after a session with errors.

**Effort.** ~1.5 days. Mostly a scheduled query and one Dashboard card.

**What it unlocks.** The mistake-review loop that every study app has *tried* to build and none have built well, because they all do it immediately.

---

## 1.7 — Psychopharmacology algorithm simulator

**What it is.** An interactive flowchart for every major treatment algorithm in psychiatry — depression, bipolar I, bipolar II, schizophrenia, anxiety, ADHD, OCD, PTSD. Each algorithm is a decision tree with real drugs and real doses at each step. The resident:

1. Enters a starting patient profile ("MDD, no prior treatment, no comorbid")
2. Walks the tree step by step
3. At each node, the app shows the **first-line, second-line, and off-label options** with citations, and explains *why* the algorithm says what it says
4. Chooses an option, sees the next step, and continues
5. At the end, the app compares their path to the **gold path** and highlights deviations

**Why it's killer.** Treatment algorithms are the **actual decision tool** attendings use at every step. They are in every textbook, on the APA website, in the CANMAT guidelines, in the Maudsley Prescribing Guidelines. And **no resident memorizes them** — because they are flowcharts, and flowcharts don't fit in a linear study session.

Making them interactive means the resident learns them by **walking them**, not by reading them. And the app can track how often a resident deviates from the algorithm across attempts, so it can feed the resident's weakest algorithmic steps back into their SRS review.

**What it builds on.** A new `Algorithm` model and `AlgorithmNode` model. The whole thing is one JSON file per algorithm, editable in admin. The UI is a wizard component.

**Effort.** ~3 days for the model + UI. Content is admin-maintained.

**What it unlocks.** An entire content type — interactive decision trees — that captures the *how* of clinical practice, not just the *what*.

---

## 1.8 — Anti-Kaplan mode (درّب على أخطاء الاختبار)

**What it is.** A specific SRS-style drill with questions that meet two conditions:

1. The resident has gotten them wrong **despite knowing the material** (i.e., the wrong-answer notebook entry has reason="careless")
2. The wrong answer was a **plausible distractor** they picked (from the exact wrong choice they made)

The drill is designed specifically to train **test-taking discipline**: each question is presented with a countdown that is deliberately 5 seconds *shorter* than the resident needs, so they have to force themselves to slow down. At the end, a small diagnostic: *"60% of your careless errors happened in the last 30 seconds of the question. Try reading the stem twice before looking at the answers."*

**Why it's killer.** Every study resource teaches you the material. **None of them teach you how to take the exam.** And every exam failure has a story: the resident knew it, but misread the stem, or got confused by a "which is NOT" question, or picked the wrong one of two close options.

Anti-Kaplan mode targets exactly these patterns. It's a **meta-layer** on top of the question bank that trains the discipline the resident needs to translate knowledge into a score. And the diagnostic output at the end is something no other tool can produce.

**What it builds on.** The error taxonomy from §1.11, plus a specific time-pressure variant of the exam engine.

**Effort.** ~1.5 days.

**What it unlocks.** A feature that turns the app from "a good study tool" into "a training tool for the exam *itself*." This is the piece that residents will describe to each other as "the thing that finally made my score move."

---

## 1.9 — Real-time "I don't know this" flag mid-question

**What it is.** A small "😕" button on every question, visible **before** the resident answers. Tapping it:

1. Immediately marks the question as "seen but not known" — no answer needed
2. Skips to the next question
3. Adds the question to a **"لم أعرفها"** queue
4. Feeds the question into the SRS queue with an **aggressive** first interval (due tomorrow, not in 3 days)

This means residents can **honestly flag unknowns** without being forced to guess and produce fake data. The signal quality of the wrong-answer notebook and SRS scheduler jumps dramatically, because the resident is no longer polluting them with guesses.

**Why it's killer.** Every serious studier knows the value of honest self-assessment, but every question bank forces them to answer even when they don't know. That produces three bad effects: guessing dilutes accuracy metrics, guessing pollutes SRS scheduling, and guessing wastes time.

The flag button **removes the incentive to guess.** Residents *will* use it — every resident wants a way to say "I have no idea, don't ask me yet". And the resulting data is far cleaner than a guess-fest.

**What it builds on.** `UserQuestionAttempt` with a new `unknown=True` flag; a small icon on the answer card; SRS scheduler branch.

**Effort.** ~1 day.

**What it unlocks.** Cleaner data, more honest studying, and a mode of engagement (rapid triage) that fills the space between "I'll study now" and "not right now."

---

## 1.10 — Voice notes on questions

**What it is.** A 30-second personal voice memo attached to any question, played back on the next SRS review. The resident records their own reasoning once ("هذا السؤال غلطت فيه لأني ما فرقت بين الفصام والفصامي الشكل — الفرق هو المدة"), and the next time the question comes up in a review session, the app plays it back to them before they answer.

**Why it matters.** Hearing your own voice explain a concept is one of the strongest memory hooks available. The act of recording forces you to articulate the reasoning rather than just recognize the answer — the same principle as the protégé effect, but private and always available. And because the recording is tied to the specific question, it triggers a different retrieval path than reading the written explanation: the resident remembers *saying* the answer, not just *reading* it.

Killer specifically for the oral exam prep workflow — residents who must explain a differential out loud benefit enormously from having rehearsed it in their own voice. Narrow, but for that workflow it's irreplaceable.

**What it builds on.** Voice recording via the MediaRecorder API, storage under `MEDIA_ROOT`, playback in `QuestionDisplay` on SRS-due questions. A small `QuestionVoiceNote` model: `{ question, user, audio_file, duration, created_at }`. Plays automatically before the choices render when the question is coming up as an SRS review.

**Effort.** ~1.5 days.

**What it unlocks.** A personal memory aid that no question bank has ever offered.

---
