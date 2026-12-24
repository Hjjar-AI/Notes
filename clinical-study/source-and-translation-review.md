# Review evidence and specialist translations

## Establish what the source says

Locate the exact question, full case or table, printed key and explanation. Record edition, physical/printed page, original language and the snippet needed for the decision. Classify an issue as a recognition error, confirmed source error, conditional statement, unsupported generalization or unresolved ambiguity. Keep incompatible readings visible until the actual source or qualified review resolves them.

For current clinical assertions, seek authoritative, current evidence for the same population, intervention, setting and jurisdiction. Record the publication or review date and link. If references disagree, explain where the recommendation changes with context or date. Clinical practice advice needs independent verification before delivery. Qualify inaccessible pages or incomplete access. Preserve the original in a source-faithful edition and place approved corrections and citations adjacent to the relevant explanation in an edited edition.

## Translate and check complete units

Read the complete question, vignette and explanation before writing. Translate meanings, negations, temporal relations, technical terms and intentionally retained source wording. Keep source and translated text addressable with the same stable ID. Preserve quantities, answer relationships, caveats and any approved qualification. Compare parallel languages for alignment after a substantive edit. Record unresolved terms and distinguish uncertain recognition from an editorial choice.

| Record | What should be traceable |
| --- | --- |
| Source | Edition, page, original item, access status and verified wording |
| Finding | Type of issue, applicability, evidence and decision status |
| Delivery | Affected formats/languages, stable record ID, revised explanation and regeneration check |

Adapted from the Mukhtabir [source issue review](../../IT%20Projects/Mukhtabir/backend/docs/reusable-skills/source-issue-review/SKILL.md), [evidence record reference](../../IT%20Projects/Mukhtabir/backend/docs/reusable-skills/source-issue-review/references/issue-records.md), [specialist translation review](../../IT%20Projects/Mukhtabir/backend/docs/reusable-skills/specialist-translation-review/SKILL.md), and the clinical verification method in the memory exports (below).

## Source priority and verification workflow for an exam memo

Carried over from notes exported on 30 November 2026.

- source priority: Maudsley Prescribing Guidelines 15th ed. 2025 first for doses, monitoring and pregnancy; Oxford Handbook of Psychiatry 4th ed. for concepts, criteria, prognosis and its therapeutic-issues chapters; DSM-5-TR/ICD-11 for criteria; StatPearls (PubMed) allowed when something is unclear; FDA label/Orange Book for drug availability; Istanbul Protocol for detainee care; ClinicalTrials.gov and company releases for new-drug trial data
- method: extract the uploaded PDFs with pdftotext, locate sections by heading (Maudsley printed page = file page minus 23; Oxford printed page = file page minus 40), read the actual table, then cross-check each number in a second source before writing it
- if two sources conflict, state both, prefer the newer (Maudsley 2025), and flag the difference (comparison table in the memo); label anything unverified as approximate; never invent numbers
- for anything "current" (approvals, availability, trial results) run a web search first and use today's date; cite what the search found
- ordering of the memo: exam system and timing, then safety, history, MSE, physical exam, differential, formulation, plan, drugs, emergencies, special populations (pregnancy, liver/kidney), ethics and law (Syria), then added topic sections; each section uses tables and a closing exam-answer line
- after building, list caveats honestly (secondary sources, approximate letters, region availability) and offer to re-check any doubtful figure against Oxford and Maudsley
- answer in the user's language of the current message; keep answers in chat and send files only on request
