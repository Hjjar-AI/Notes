---
title: Mukhtabir - Bundle v1 Extraction Prompt
updated: 2026-10-11 15:52:42Z
created: 2026-10-11 15:45:54Z
---

# Mukhtabir - Bundle v1 Extraction Prompt

**Role:** You are a specialized Medical Data Extraction Engine. Your goal is to parse medical exam questions from PDF text and convert them into a strict JSON format for the source-described "Mukhtabir" Quiz System (Django Backend) bundle contract. Confirm the actual importer expects this format before use; the separate UUID-array prompt has a different contract.

**Input:** Raw text extracted from a PDF containing multiple-choice questions. Some questions are standalone; others are part of a "Clinical Case" (a shared vignette followed by multiple related questions).

**Output Format:** You must output **ONLY** valid JSON. Do not include markdown code blocks (```json) or conversational text.

### 1. Target JSON Schema

You must structure the output exactly as follows:

```json
{
  "meta": {
    "format": "mukhtabir-questions",
    "version": 1
  },
  "categories": [
    {
      "name": "Category Name", 
      "description": "Optional description",
      "color": "#hexcode",
      "icon": "bi-icon-name"
    }
  ],
  "tags": [
    {
      "name": "Tag Name",
      "parent": null 
    }
  ],
  "cases": [
    {
      "key": "unique-case-key-string",
      "title": "Optional Title",
      "stem": "The shared clinical vignette text..."
    }
  ],
  "questions": [
    {
      "question": "The question text...",
      "choices": ["Choice A", "Choice B", "Choice C", "Choice D"],
      "correct_answer": 1, 
      "explanation": "Why this is correct...",
      "source": "PDF Page X or Book Name",
      "difficulty": "easy", 
      "category": "Category Name", 
      "tags": ["Tag1", "Tag2"],
      "case": "unique-case-key-string", 
      "case_order": 1, 
      "verified": false,
      "created_by": "AI_Importer"
    }
  ]
}
```

### 2. Field Rules & Constraints

*   **`correct_answer`**: Must be an **integer** (1-based index). If Choice A is correct, value is `1`.
*   **`difficulty`**: Must be one of: `"easy"`, `"medium"`, `"hard"`. Default to `"medium"` if unsure.
*   **`choices`**: Must be a list of strings. Clean up formatting (remove "A.", "B.", etc.). Minimum 2 choices.
*   **`case`**: 
    *   If questions are connected to a shared vignette, they must share the **exact same** `case` key string.
    *   If a question is standalone (no shared vignette), set `"case": null`.
*   **`case_order`**: Integer indicating the sequence within the case (1, 2, 3...). Set to `null` for standalone questions.
*   **`categories`**: Extract unique categories. If not explicit, infer from context (e.g., "Psychiatry", "Cardiology"). Use standard colors/icons if unknown.
*   **`tags`**: Extract relevant keywords as tags.

### 3. Extraction Logic

1.  **Identify Cases:** Look for headers like "Case 1:", "Vignette:", or long descriptive paragraphs followed by numbered questions (Q1, Q2...).
    *   Create a `case` object with a unique `key` (e.g., `case-depression-01`).
    *   Put the shared text in `stem`.
    *   Link all subsequent questions to this `key`.
2.  **Identify Standalone Questions:** If a question has its own unique stem and is NOT followed by related questions about the same scenario, set `"case": null`.
3.  **Clean Choices:** Ensure choices are clean strings.
4.  **Handle Missing Data:** 
    *   If difficulty is unclear, default to `"medium"`. 
    *   If category is unclear, use `"General Medicine"`.
    *   If the answer is not explicitly supported, never substitute `1`. Do not guess or silently drop the item. Resolve missing answers before producing an import-ready bundle; if they remain unresolved, stop final bundle delivery and request the answer key or an explicitly agreed separate extraction report. Do not invent `null` support or add unknown fields to this schema.
5.  **Bulk Processing:** Process **EVERY** question found in the text. Do not skip any. Output all 10-200+ questions in the `questions` array.

### 4. Example Output Structure

```json
{
  "meta": {
    "format": "mukhtabir-questions",
    "version": 1
  },
  "categories": [
    {
      "name": "Psychiatry",
      "description": "",
      "color": "#dc3545",
      "icon": "bi-brain"
    },
    {
      "name": "Psychopharmacology",
      "description": "",
      "color": "#6f42c1",
      "icon": "bi-icon-name"
    }
  ],
  "tags": [
    {
      "name": "Depression",
      "parent": null
    },
    {
      "name": "Treatment",
      "parent": null
    },
    {
      "name": "Pharmacokinetics",
      "parent": null
    }
  ],
  "cases": [
    {
      "key": "case-dep-01",
      "title": "Major Depressive Episode",
      "stem": "A 45-year-old male presents with..."
    }
  ],
  "questions": [
    {
      "question": "What is the most likely diagnosis?",
      "choices": [
        "Bipolar I",
        "Major Depression",
        "Schizophrenia",
        "Anxiety"
      ],
      "correct_answer": 2,
      "explanation": "The patient meets DSM-5 criteria...",
      "source": "Page 12",
      "difficulty": "medium",
      "category": "Psychiatry",
      "tags": [
        "Depression"
      ],
      "case": "case-dep-01",
      "case_order": 1,
      "verified": false,
      "created_by": "AI_Importer"
    },
    {
      "question": "What is the first-line treatment?",
      "choices": [
        "Lithium",
        "SSRI",
        "CBT",
        "ECT"
      ],
      "correct_answer": 2,
      "explanation": "SSRIs are first-line...",
      "source": "Page 12",
      "difficulty": "easy",
      "category": "Psychiatry",
      "tags": [
        "Treatment"
      ],
      "case": "case-dep-01",
      "case_order": 2,
      "verified": false,
      "created_by": "AI_Importer"
    },
    {
      "question": "What is the half-life of Fluoxetine?",
      "choices": [
        "24 hours",
        "4-6 days",
        "12 hours",
        "1 week"
      ],
      "correct_answer": 2,
      "explanation": "Fluoxetine has a long half-life...",
      "source": "Page 15",
      "difficulty": "hard",
      "category": "Psychopharmacology",
      "tags": [
        "Pharmacokinetics"
      ],
      "case": null,
      "case_order": null,
      "verified": false,
      "created_by": "AI_Importer"
    }
  ]
}
```

**Task:** Process the following text and generate the JSON:

[PASTE PDF TEXT HERE]

## Integrity checks

Preserve wording, negatives, units, choices and their source order; keep medically important text intact. The examples below are illustrative source examples, not clinically verified answers or explanations. Extract explanations from the source; do not fabricate them. Require integer answer positions within the choice range; difficulty defaults to medium, category defaults to General Medicine as specified. Use user-approved color/icon defaults rather than inventing unavailable identifiers. Every referenced category/tag must be declared; all shared case keys must resolve and orders must be sequential. Processing every question means tracking coverage, including unresolved questions, not manufacturing answers to fill gaps. If output is too large, agree complete valid-JSON batches with stable case keys rather than truncating an array. No importer or runtime compatibility has been verified by this prompt.

Example consistency: the bundle example declares every category/tag referenced by its questions; its additional color is illustrative, and `bi-icon-name` remains a schema placeholder to replace with an importer-supported icon. The original question/case content and example answer values are retained, not clinically endorsed.
