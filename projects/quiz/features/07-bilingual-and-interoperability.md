---
title: 7 - Bilingual & Interoperability
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# 7 - Bilingual & Interoperability

*Reaching the wider tool ecosystem — and the second language every
resident actually works in.*

---

## 7.1 — Two-language side-by-side

**What it is.** Every question, explanation, and category has both Arabic and English content. The resident chooses:

- **Arabic only** (default)
- **English only**
- **Side-by-side** (Arabic on the right, English on the left, with the technical terms aligned)

In side-by-side mode, clicking any Arabic medical term highlights the corresponding English one, and vice versa. A **"terms glossary"** sidebar shows the current question's key terms with both languages and a one-line definition.

**Why it's killer.** Every Arab psychiatry resident is functionally bilingual in medicine but **not** symmetrically. They read guidelines in English, discuss patients in Arabic, write notes in either. The exam might be in either. Referrals go out in one language and come back in another.

A bilingual study tool is worth **more than twice** a monolingual one, because it forces the resident to strengthen the weaker language while reinforcing the stronger one. And no one has built this well.

**What it builds on.** Add `question_en`, `explanation_en` (nullable) to `Question`. Missing translations fall back to the available language with a small "no translation" badge. A translator UI lets admins fill the gap. The alignment highlighting uses the same markdown rendering pipeline with a term dictionary.

**Effort.** ~2 days for the UI, plus ongoing translation work (which can be done by residents, and is itself a study technique).

**What it unlocks.** A bilingual asset unique to the region.

---

## 7.2 — Anki bridge (import + export)

**What it is.** Two-way integration with Anki, the tool every Arabic medical resident already uses:

- **Import an Anki deck** → parse `.apkg` (which is just a zipped SQLite database), extract every card, and turn each into a `Question` row in the shared bank.
- **Export to Anki** → one button on `/questions/mistakes` and `/questions/fragile` produces a `.apkg` that preserves the app's SRS state (ease, interval, next_due) so Anki's scheduler picks up exactly where the app left off.

**Why it's killer.** Two reasons, both massive:

1. **It solves the content bottleneck instantly.** A typical Arabic medical resident already has 2,000–5,000 personal Anki cards. Fifty residents × 3,000 cards = 150,000 potential questions the moment they sign up. The verification workflow runs over them, admins approve them, and the bank grows by an order of magnitude in a week. You do not have to hire authors. You do not have to seed content. You inherit it.

2. **It reframes the app strategically.** You are not competing with Anki — you become the *authoring and verification layer* that Anki has never had. Anki is a personal tool with no sharing, no quality control, no clinical oversight. This app is where a resident's deck gets *validated by an attending* and *enters a shared pool*. That is a category Anki cannot enter.

**What it builds on.** `Question`, `Category`, `Tag` already exist. `ImportService.import_file` already handles JSON/CSV/XLSX — adding an `.apkg` parser is a new branch that unzips, reads the `notes` table, and maps fields. The export path uses `genanki` (pure Python, ~500 lines, no dependencies) and reuses the existing SRS data from `UserQuestionAttempt`.

**Effort.** ~3 days for import; ~2 days for export. The `genanki` dependency is pip-installable and small.

**What it unlocks.** Instant content, plus a "this app is where my Anki deck becomes *real*" narrative that converts curious residents into committed ones.

---
