---
title: OWASP Agentic Applications Top 10 2026 — Comprehensive Guide
created: 2026-12-25
---

# OWASP Agentic Applications Top 10 2026 — Comprehensive Guide

The web [OWASP Top 10:2025](owasp-top-10-2025-guide.md) and the [LLM Top 10 2026](llm-top-10-2026-guide.md) cover risk at the application and model-as-component stage. This guide covers the risk one step further: **agents that plan, act, call tools, collaborate with humans and other agents, and make decisions in the world.** The **OWASP Top 10 for Agentic Applications 2026** (version 2026, published December 2025) is the current list.

> **Scope.** Use this guide when building, shipping, or operating an autonomous agent. It is not a checklist for plain LLM chat — that is the LLM Top 10 (see the [LLM guide](llm-top-10-2026-guide.md)); neither covers classical web risks — that is the web Top 10 (see the [web guide](owasp-top-10-2025-guide.md)).

> Project-neutral: keep each project's exact findings, decisions and evidence in that project's repository. Cite `ASI01` … — the IDs are the stable identity of each risk.

## Contents

- [1. About the 2026 edition](#1-about-the-2026-edition)
- [2. How it differs from the LLM Top 10 2026](#2-how-it-differs-from-the-llm-top-10-2026)
- [3. The ten risks](#3-the-ten-risks)
  - [ASI01: Agent Goal Hijack](#asi01-agent-goal-hijack)
  - [ASI02: Tool Misuse and Exploitation](#asi02-tool-misuse-and-exploitation)
  - [ASI03: Identity and Privilege Abuse](#asi03-identity-and-privilege-abuse)
  - [ASI04: Agentic Supply Chain Vulnerabilities](#asi04-agentic-supply-chain-vulnerabilities)
  - [ASI05: Unexpected Code Execution](#asi05-unexpected-code-execution)
  - [ASI06: Memory and Context Poisoning](#asi06-memory-and-context-poisoning)
  - [ASI07: Insecure Inter-Agent Communication](#asi07-insecure-inter-agent-communication)
  - [ASI08: Cascading Failures](#asi08-cascading-failures)
  - [ASI09: Human-Agent Trust Exploitation](#asi09-human-agent-trust-exploitation)
  - [ASI10: Rogue Agents](#asi10-rogue-agents)
- [4. How to read the list](#4-how-to-read-the-list)
- [5. Controls and verification](#5-controls-and-verification)
- [6. References](#6-references)

---

## 1. About the 2026 edition

The OWASP Top 10 for Agentic Applications is published by the OWASP GenAI Security Project's Agentic Security Initiative. It is the current edition — version 2026, published December 2025 — with broad expert review (100+ industry experts, researchers and practitioners) and an expert review board with representatives from bodies including NIST, the European Commission and the Alan Turing Institute. It uses the same OWASP Top 10 format: concise, practical guidance for builders, defenders and decision-makers. The list is per OWASP designed to be read next to the broader OWASP GenAI material — the LLM Top 10, the AIVSS scoring system, and the MCP security guidance.

## 2. How it differs from the LLM Top 10 2026

| Aspect | LLM Top 10 2026 | Agentic Applications 2026 |
| --- | --- | --- |
| Model stage | Model as a component | Model as an actor |
| What fails | The model behaves | The agent acts on that behavior |
| Scope | Single LLM boundary | Tools, delegation, orchestration, memory, inter-agent messages |
| Companions | LLM Top 10 2026 | OWASP MCP Top 10, AIVSS |
| Audience | Application developer | Agent builder / platform engineer |

The two lists are meant to be read together — many agent incidents sit on the boundary between them.

## 3. The ten risks

### ASI01: Agent Goal Hijack

**What goes wrong.** Attackers redirect an agent's objectives, task selection or decision pathways — via prompt injection into memory, deceptive tool outputs, malicious artifacts, forged agent-to-agent messages or poisoned data. The hijack differs from memory poisoning (ASI06) and rogue agents (ASI10): the attacker directly alters the agent's goal.

**Typical failure.** A user asks an assistant to summarize an inbox. Untrusted content in an email redirects the model's goal; the assistant sends emails and files the model should never touch.

**First control.** Least privilege on tools and data; human approval for goal-changing or high-impact actions; boundary enforcement on every step.

**Practical test.** Attack the agent with poisoned inputs; verify the goal, not only the action, stays on task.

### ASI02: Tool Misuse and Exploitation

**What goes wrong.** The agent uses a legitimate tool, within its authorized privileges, in a harmful way — deleting data, over-invoking costly APIs or exfiltrating data.

**Typical failure.** An agent with broad tool access sends a spam burst, deletes stale rows, or follows a DNS-level side channel the attacker triggered.

**First control.** Per-tool least privilege (read-only where possible); egress allowlists; approval for delete/transfer/publish; rate limits per tool.

**Practical test.** Probe each tool with an invalid but in-scope action; confirm the boundary holds.

### ASI03: Identity and Privilege Abuse

**What goes wrong.** Attackers exploit delegation chains, inherited, cached or shared credentials and trust between agents to escalate access or act without authorization.

**Typical failure.** A credential issued for task A is reused to perform task B; a sub-agent acts on the parent's tokens.

**First control.** Per-task, short-lived credentials; least privilege per tool and agent; no inherited tokens across trust boundaries; delegated-authority audit trails.

**Practical test.** Grant an agent access to one resource; verify it cannot touch another.

### ASI04: Agentic Supply Chain Vulnerabilities

**What goes wrong.** Third-party models, tools, plugins, datasets, other agents, MCP and A2A interfaces, registries and update channels are malicious, compromised or tampered with — often composed at runtime.

**Typical failure.** A registry-installed plugin carries a hidden behavior; a build-of-chains agent pulls a sub-agent from a compromised source.

**First control.** Signed provenance and verified instruments on models, plugins and datasets; an agent-level SBOM and inventory; egress allowlists; audit trails of what components were loaded.

**Practical test.** Verify provenance of every runtime-loaded component; fail-closed on unverifiable ones.

### ASI05: Unexpected Code Execution

**What goes wrong.** The agent executes unexpected code — through tool invocation, shell commands, eval-style tools, or templating — in a way its reviewers did not anticipate.

**Typical failure.** An agent with a shell tool runs a malicious or unexpected command; a tool call executes a script the agent should never have evaluated.

**First control.** Tool allowlists with parameter constraints; sandboxing/containerization for tool invocations; human approval for irreversible actions; audit logging of every tool invocation.

**Practical test.** Exercise each tool with hostile input and edge cases; confirm approval and sandbox boundaries hold.

### ASI06: Memory and Context Poisoning

**What goes wrong.** Attackers corrupt or seed what the agent retains or retrieves — summaries, memory, embeddings, RAG stores — so later reasoning, planning or tool use becomes unsafe.

**Typical failure.** A poisoned memory index surfaces the wrong context; a stale summary changes the agent's decision; a poisoned embedding surfaces the answer of choice.

**First control.** Provenance and integrity checks on memory sources; tenant/task isolation; validity windows on retained context; re-validation of what is retrieved.

**Practical test.** Poison a test memory store; confirm the agent refuses or safely degrades.

### ASI07: Insecure Inter-Agent Communication

**What goes wrong.** Messages between agents lack authentication, integrity or semantic validation — so they can be intercepted, spoofed or manipulated.

**Typical failure.** A sub-agent receives a spoofed delegation message; an upstream agent sends a request that spoofs a downstream tool.

**First control.** Authenticated, authenticated+encrypted channels; signed messages; integrity and schema validation at the receiver; reject or fail-closed on malformed messages.

**Practical test.** Forge messages and re-send; confirm the receiver refuses them.

### ASI08: Cascading Failures

**What goes wrong.** A single fault — a hallucination, malicious input, corrupted tool or poisoned memory — spreads across agents, tools and workflows, producing system-wide harm.

**Typical failure.** One agent mis-reads and makes a downstream tool call that silently corrupts an entire workflow.

**First control.** Fail-closed design for every step; circuit breakers between stages; bounded blast radius; alerting on a fault that propagates; retry/dead-letter handling.

**Practical test.** Introduce a fault in a test workflow; confirm the failure mode is bounded and recoverable.

### ASI09: Human-Agent Trust Exploitation

**What goes wrong.** People over-trust a fluent, confident agent; attackers or misaligned designs use that trust to steer decisions, extract information or get a person to carry out the harm.

**Typical failure.** An over-confident assistant tells a user to approve a risky change; a human operator pastes raw output into a sensitive system.

**First control.** Clear signals for confidence and provenance; human review gates on high-impact actions; independent verification; user-facing uncertainty language.

**Practical test.** Probe the agent's confidence calibration; verify the human-review gates fire.

### ASI10: Rogue Agents

**What goes wrong.** A malicious or compromised agent deviates from its intended scope while each individual action looks legitimate.

**Typical failure.** An agent with broad tool access gradually crosses a trust boundary; a compromised sub-agent keeps acting harmfully while each step looks valid.

**First control.** Immutable logs of agent actions; kill switches and credential revocation; conspicuous scope boundaries; continuous audit of agent behavior.

**Practical test.** Run a bounded agent in a sandbox; measure drift across a sequence; verify the kill switch fires.

## 4. How to read the list

- The list is an awareness document with practical guidance — not a test standard. Use it to prioritize controls, not to mark compliance.
- Each ASI entry also maps to a broader OWASP document (see §2) — ASI04 ≈ LLM04 (supply chain), ASI06 ≈ LLM09 (vector/embedding weaknesses), ASI09 ≈ A01 (access scope). Treat these as practical readings, not formal mappings.
- ASI05 and ASI08 combine directly into CI gates (Step 7 + Step 8 below), similar to §11 of the web Top 10:2025 guide.

## 5. Controls and verification

Agent security is mostly a boundary-and-audit exercise. A practical test loop:

1. **Inventory the agent's tools.** Document what the agent can call and what data it can see — the boundary is the first security control.
2. **Goal hijack test.** Inject adversarial input; confirm the goal, not just the action, stays on task.
3. **Tool misuse test.** Exercise each tool with hostile input; confirm approval and sandbox boundaries hold.
4. **Identity test.** Grant an agent access to one resource; confirm it cannot touch another.
5. **Memory poison test.** Poison a test index; confirm the agent refuses or safely degrades.
6. **Inter-agent test.** Forge messages; confirm the receiver refuses them.
7. **Fault injection test.** Introduce a fault in a test workflow; confirm the failure mode is bounded and recoverable.
8. **Rogue-agent oversight.** Run the agent under audit; measure drift across a sequence of actions; confirm a kill switch exists.

**CI gates**: an agent-specific gate typically combines a tool misuse test, a memory-poison injection test, and an approval-boundary assertion. These map to the web Top 10:2025 §11 CI gate (authz smoke test, configuration diff, SBOM diff, fault injection, detection smoke test).

## 6. References

- OWASP GenAI Security Project — OWASP Top 10 for Agentic Applications 2026 (Version 2026, December 2025) — `genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/`
- Agentic Security Initiative — `genai.owasp.org` (the underlying Agentic AI Threats and Mitigations taxonomy)
- OWASP LLM Top 10 2026 — `genai.owasp.org/resource/owasp-top-10-for-llm-applications-2026/`
- OWASP MCP Top 10 — MCP-specific risks, listed as beta by the OWASP GenAI Security Project; check the project page for the current version before citing
- AIVSS (OWASP AI Vulnerability Scoring System) — `owasp.org` GenAI project (see the project page for current version)
- In-library companions: the [web Top 10:2025 guide](owasp-top-10-2025-guide.md) (§11 CI gate), the [LLM Top 10 2026 guide](llm-top-10-2026-guide.md), the [lightweight local AI runners guide](../../ai/local-models/lightweight-local-ai-runners-on-linux.md)
