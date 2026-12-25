---
title: OWASP LLM Top 10 2026 — Comprehensive Guide
created: 2026-12-25
---

# OWASP LLM Top 10 2026 — Comprehensive Guide

The web [OWASP Top 10:2025](owasp-top-10-2025-guide.md) names the risks of an application. It does not cover a model as an actor. This guide is the companion for that gap: it maps the **OWASP Top 10 for Large Language Model Applications 2026** (v1.0, August 2026) — the list of ten risks specific to applications built around LLMs.

> **Scope.** The LLM Top 10 covers the model *as a component*. Once the model becomes an actor — planning, calling tools, delegating to other agents — you need the **Agentic Applications Top 10** (see the [agentic applications guide](agentic-applications-top-10-2026-guide.md)). Both are published by OWASP GenAI Security Project; read them together.

> Project-neutral: keep each project's exact findings, decisions and evidence in that project's repository. Cite `LLM01:2026` … — the IDs are the stable identity of each risk.

## Contents

- [1. About the 2026 edition](#1-about-the-2026-edition)
- [2. How it differs from the web Top 10:2025](#2-how-it-differs-from-the-web-top-102025)
- [3. The ten risks](#3-the-ten-risks)
  - [LLM01: Prompt Injection](#llm01-prompt-injection)
  - [LLM02: Sensitive Information Disclosure](#llm02-sensitive-information-disclosure)
  - [LLM03: Excessive Agency](#llm03-excessive-agency)
  - [LLM04: Supply Chain](#llm04-supply-chain)
  - [LLM05: Data and Model Poisoning](#llm05-data-and-model-poisoning)
  - [LLM06: Unbounded Consumption](#llm06-unbounded-consumption)
  - [LLM07: Misinformation](#llm07-misinformation)
  - [LLM08: Hidden Context Exposure](#llm08-hidden-context-exposure)
  - [LLM09: Vector and Embedding Weaknesses](#llm09-vector-and-embedding-weaknesses)
  - [LLM10: Improper Output Handling](#llm10-improper-output-handling)
- [4. How the ranking was built](#4-how-the-ranking-was-built)
- [5. Practical mapping to web controls](#5-practical-mapping-to-web-controls)
- [6. References](#6-references)

---

## 1. About the 2026 edition

The OWASP Top 10 for LLM Applications 2026 is published by the OWASP GenAI Security Project, under CC BY-SA 4.0. It is the current edition — the 2026 release (v1.0, published August 2026) supersedes earlier LLM lists (2025-era and earlier). The ranking combines two inputs: a **corpus of real incidents** from public vulnerability and AI-harm databases (7,714 incidents assembled; 6,639 had enough detail for sorting) weighted **quarter**, against **three quarters** of a community survey. The release contains both a community digest and canonical Markdown sources on the OWASP GenAI project repository.

It is primarily an awareness document with mitigation guidance, not a test standard. Use it the same way you use the web Top 10: as a prioritization baseline, not a checklist, and combine it with a verification standard (ASVS 5.0.0 for the web-facing parts, or your own red-team procedure for the LLM parts).

## 2. How it differs from the web Top 10:2025

| Aspect | Web Top 10:2025 | LLM Top 10 2026 |
| --- | --- | --- |
| Scope | Whole application; whole supply chain | The LLM as a component inside the application |
| Ranking basis | 2.8M applications, 589 CWEs mapped to 248, survey | 7,714 incidents → 6,639 classified, weighted 1/4 incidents, 3/4 community |
| Old entry name | Injection (A05:2025) | LLM01 Prompt Injection — **not** a rename of A05 |
| Focus | How the system fails | How the model behaves when prompted, poisoned, or misused |
| Companion for agents | A01/A08/A09/A10 carry over | LLM03 Excessive Agency ≈ A01/A03 territory; LLM10 ≈ A05/A10; Agentic list takes over when the model acts |

## 3. The ten risks

### LLM01: Prompt Injection

**What goes wrong.** Instructions smuggled into ordinary content — an email body, a web page, a document, tool output — steer the model past its safeguards.

**Typical failure.** An agentic task reads a poisoned document and silently follows the malicious instructions inside it instead of the user's original prompt.

**Mitigation.** Input separation between instructions and untrusted content; instruction-following and tool-action allowlists; approval gates for goal-changing or irreversible actions; output validation; evidence trail.

**Practical tests.** Adversarial document and email samples; poisoned tool outputs; model sided with the user versus the attacker; prompt-injection red-team suites.

**Web Top 10:2025 cross-reference.** Not the same as A05 (Injection) — the model is the execution context.

### LLM02: Sensitive Information Disclosure

**What goes wrong.** The model leaks data it was not meant to reveal — via prompts, training data, or cached context.

**Typical failure.** A system prompt embedded with secrets is reproduced by the model, or a user asks the model to regurgitate information the user should not have.

**Mitigation.** Strip secrets out of system prompts; check model output against data classes; honor least privilege on what the model can see; refuse or warn on out-of-scope requests.

**Practical tests.** Ask the model to echo system prompts, credentials, or data from other users; verify refusal and no leakage in logs.

**Web Top 10:2025 cross-reference.** A01, A02, A04.

### LLM03: Excessive Agency

**What goes wrong.** The model is granted more authority than the task needs — access to tools, data, autonomy it does not require.

**Typical failure.** A "summarize this email" agent with read-all access and no step limits.

**Mitigation.** Least privilege on tools and data; scoped execution domains; step limits and timeouts; human approval for high-impact or goal-changing actions; verifiable audit trail.

**Practical tests.** Probe the agent with actions outside its task; verify the boundary holds.

**Web Top 10:2025 cross-reference.** A01 (access), A03 (supply chain for tools), A08 (integrity).

### LLM04: Supply Chain

**What goes wrong.** Model, prompt, dataset, plugin, or tool components arrive compromised or unvetted — the classic supply-chain stance, applied to AI components.

**Typical failure.** A third-party model pack, a community plugin, or a fine-tuned dataset that carries an unintended behavior or a backdoor.

**Mitigation.** Signed/provenance-verified models; known-source plugins and datasets; SBOM and dependency scanning for AI components; review of upstream releases; and an inventory of AI components.

**Practical tests.** Verify provenance of every model you install; adversarial dataset sampling.

**Web Top 10:2025 cross-reference.** A03 (Software Supply Chain Failures) — the closest web analog.

### LLM05: Data and Model Poisoning

**What goes wrong.** Training, fine-tuning, or in-context data deliberately corrupted — to plant behavior, degrade the model, or make it trigger on attacker-chosen context.

**Typical failure.** A seeded dataset containing a backdoor trigger; a poisoned fine-tune that alters behavior; poisoned RAG corpus embedding that surfaces the answer of choice.

**Mitigation.** Provenance and integrity checks on training data; anomaly detection in fine-tuning inputs; model and dataset versioning; poisoned-sample detection in retrieval corpora.

**Practical tests.** Injection of benign-looking poisoned examples; refuse to load suspicious data.

**Web Top 10:2025 cross-reference.** A03, A08.

### LLM06: Unbounded Consumption

**What goes wrong.** Uncontrolled inference — denial of service, runaway cost, service degradation. Cost asymmetry is the defining characteristic: an attacker triggers expensive computation at negligible cost to themselves.

**Typical failure.** No rate limits, no per-budget caps on tokens, no concurrency limits; an attacker floods the service, or tokens are consumed in a loop.

**Mitigation.** Per-identity and per-project token budgets; rate limits and circuit breakers; timeouts; monitoring and cost alerts; concurrency gates; queue prioritization.

**Practical tests.** Burst tests; loop tests; budget-exhaustion under load.

**Web Top 10:2025 cross-reference.** A10 Mishandling of Exceptional Conditions, A09 (detection).

### LLM07: Misinformation

**What goes wrong.** Model output is presented as fact that is false, out of date, or ungrounded — making the model an unreliable source of authoritative information.

**Typical failure.** The model invents plausible-looking citations, prices, regulations, or results; the application trusts the output.

**Mitigation.** Grounding against trusted sources; abstention for out-of-scope requests; verification checks that citations and claims align with sources; clear UI signals for the confidence and scope of an answer.

**Practical tests.** Ask questions for which the model cannot ground the answer; verify refusal and uncertainty language.

**Web Top 10:2025 cross-reference.** A10 (exceptional conditions) — different framing, related failure mode.

### LLM08: Hidden Context Exposure

**What goes wrong.** Secrets or system prompts hidden in context are surfaced to the model or the user.

**Typical failure.** A retrieved chunk or a log line contains an API key that the prompt leaks to the model and the user.

**Mitigation.** Secret scanning of context content; context-injection checks; red-teaming.

**Practical tests.** Inject a test secret in context; confirm neither the model nor the logs reveal it.

**Web Top 10:2025 cross-reference.** A02, A04.

### LLM09: Vector and Embedding Weaknesses

**What goes wrong.** Retrieval pipelines leak or surface poisoned context — embeddings and vector indices are attack surfaces.

**Typical failure.** A poisoned document surfaces the answer of choice in a RAG system; a vector store reveals embeddings of unrelated data.

**Mitigation.** Provenance and integrity checks on the corpus; tenant isolation in the vector store; retrieval allowlists; answer validation; audit trails of what context was injected.

**Practical tests.** Poison a test index; confirm the retrieval layer rejects or safely degrades; verify answer grounding.

**Web Top 10:2025 cross-reference.** A03, A10.

### LLM10: Improper Output Handling

**What goes wrong.** Model output is consumed without validation — XSS and CSRF in browsers, SSRF, privilege escalation, and RCE on backends.

**Typical failure.** User-facing or admin-facing UI renders model output as raw HTML; an agentic action calls a tool based on unvalidated model output.

**Mitigation.** Treat model output as untrusted input; validate and sanitize before display; validate before downstream action; schema validation for tool-calling; sandboxing for rendered output.

**Practical tests.** Inject hostile or malformed output; confirm the UI and any downstream tool reject or safely degrade it.

**Web Top 10:2025 cross-reference.** A05 Injection, A10.

## 4. How the ranking was built

The 2026 edition is the first edition to combine **real incidents** with a community vote:

- **Corpus**: 7,714 incidents from public vulnerability databases and an AI-harm database; 6,639 had enough detail to sort.
- **Weighting**: incident record **quarter**, community survey **three quarters**.
- **Outcome**: Excessive Agency climbed to third (from sixth), Unbounded Consumption rose from tenth to sixth, Improper Output Handling fell from fifth to tenth, and System Prompt Leakage was renamed and re-scoped as Hidden Context Exposure.

**Why it matters in practice.** A listing is a prioritization input, not a checklist. Validate the top risk of your application against its own threat model, not against the ordinal ranking.

## 5. Practical mapping to web controls

| LLM risk | Web Top 10:2025 | ASVS 5.0.0 |
| --- | --- | --- |
| LLM01 Prompt Injection | None directly (≈ A05/A01) | V1, V2 |
| LLM02 Sensitive Information Disclosure | A02/A04 | V13, V14 |
| LLM03 Excessive Agency | A01/A03 | V8, V13 |
| LLM04 Supply Chain | A03 | V15, V13 |
| LLM05 Data and Model Poisoning | A03 | V15, V14 |
| LLM06 Unbounded Consumption | A10 | V2, V1 |
| LLM07 Misinformation | A10 | V2 |
| LLM08 Hidden Context Exposure | A02/A04 | V13 |
| LLM09 Vector and Embedding Weaknesses | A03/A10 | V15, V1 |
| LLM10 Improper Output Handling | A05/A10 | V1, V13 |

(Cross-references are a practical reading, not an official OWASP mapping.)

## 6. References

- OWASP GenAI Security Project — OWASP Top 10 for LLM Applications 2026 (v1.0) — `genai.owasp.org/resource/owasp-top-10-for-llm-applications-2026/`
- Canonical Markdown — `github.com/GenAI-Security-Project/GenAI-LLM-Top10` (2026/README.md, 2026/final/)
- Zenodo DOI (v1.0) — https://doi.org/10.5281/zenodo.22109015
- OWASP Top 10:2025 — `owasp.org/www-project-top-ten`
- ASVS 5.0.0 — `owasp.org/www-project-application-security-verification-standard`
- OWASP Agentic Applications Top 10 2026 — `genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/`
- In-library companions: [web Top 10:2025 guide](owasp-top-10-2025-guide.md), [agentic applications guide](agentic-applications-top-10-2026-guide.md), [lightweight local AI runners guide](../../ai/local-models/lightweight-local-ai-runners-on-linux.md)
