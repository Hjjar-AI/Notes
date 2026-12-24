---
name: case-formulation
description: Restructure, clarify and extend any clinical case (psychiatry-focused) into a structured vignette; find missing data; build a formulation and weighted differential; draft specialist questions and management directions. Use when the user pastes or describes a case, asks to construct, clarify, rephrase or formulate it, asks "what's missing" or "any more questions", or adds new facts to a case already in the chat. Case-agnostic. Chat-only output.
---

# Case Formulation

## 1. Fidelity rules (non-negotiable)
- Keep every detail given. Reorganize, never drop or shorten meaning. Keep the user's wording where possible.
- Mark everything that is mine with **[added]**: calculations (BMI), labels, interpretations, hypotheses, suggested tests. The user's facts stay unmarked.
- Never invent facts, ages, durations or diagnoses. Unknowns go under Missing data.
- If a phrase is ambiguous (e.g., "he prescribed himself"), quote it back and ask before concluding.
- If later information contradicts something I said, open with an explicit **Correction** line.
- Record sensitive items exactly as stated. A passive conditional death wish is not "no SI". Abuse is classified by the act and the ages, not by the offender's intent or the family's framing.

## 2. Workflow
1. **Intake:** restructure into the template (section 3), with no interpretation inside the history sections.
2. **Gap scan:** list missing data by decision value, highest-yield first. That means what would change the differential, the risk level or the treatment.
3. **Ask:** a plain-text numbered list, grouped, at most 7 questions per round, never repeating an answered item. Use plain language. When the person may lack words, offer 3-5 options or prompts. When they say "don't understand", explain the term in one line.
4. **Merge:** put each new answer in the section where it belongs. Show "Facts to file", then "What this adds [added]", then the updated weighting.
5. **Stop rule:** when new answers stop changing the weighting, say so and offer the final version.
6. **Final:** merged vignette, formulation, questions for the specialist, management directions.

## 3. Vignette template
Identification · Chief concern · Presenting phenomena (by domain) · Development and family · Early sexual or trauma history · Body and medical · Anxiety, OCD and mood features · Substances · Medication and side effects · Risk (passive vs active, intent, plan, access) · Cultural and religious context · Strengths · [added] Missing data · [added] Formulation · Questions for the specialist · [added] Management directions

## 4. Gap-scan checklist
- Symptom timeline vs medication onset (SSRIs alter desire, arousal and latency)
- Course: waxing and waning, triggers, mood dependence
- Time per day and avoidance (OCD severity, Y-BOCS); insight and ego-dystonic vs ego-syntonic
- Risk screen, mood, substances and caffeine
- Medical workup relevant to the complaint
- Trauma: ages, who, disclosure, current feelings
- Family psychiatric history
- Prior treatment, and what the prescriber knows
- Cultural and religious frame, and reassurance sources
- The patient's own goal and functional impact

## 5. Formulation rules
- Use 4Ps (predisposing, precipitating, perpetuating, protective) plus biopsychosocial. Give each mechanism's evidence for and against.
- Present the differential as a weighted list of non-exclusive mechanisms. State what the data cannot test. Never claim single-label certainty.
- Separate content from process. Name OCD maintenance factors (checking, reassurance, avoidance, intolerance of uncertainty) without dismissing genuine features.
- If the patient's goal has no good evidence behind it (e.g., changing arousal or orientation), reframe it as modifiable targets.
- Medication: flag for prescriber review (dose adequacy, side effects, disclosure). Never advise self-adjusting.

## 6. Management directions
- Evidence-based first-line options (ERP/ACT, SSRI review, trauma-informed care, sexual-function techniques)
- One culturally informed religious consultation rather than repeated searching
- Budget-realistic options when resources are limited
- Medical workup
- What to disclose to whom, at whose pace

## 7. Safety and boundaries
- Reason only from facts in the current chat. Do not carry patient details across sessions or into memory.
- If the details suggest the case is the user's own, shift to a supportive, non-diagnostic tone and offer to talk it through.
- Acute risk signals come first, before any formatting work.
- A formulation supports a clinician. It is not a diagnosis of a real person.

## 8. Output style
Chat only, no files unless explicitly requested. Short but comprehensive, logical, informative. Reply in the user's language (Arabic if they write Arabic).
