# Skill template and checklist

Use this reference when creating a new skill or revising an existing one. Copy the template, then delete the parts that do not apply. Keep the result as small as the workflow allows.

## Template

```text
---
name: example-skill
description: One sentence on what the skill does and when to use it. One sentence on what it does not handle.
---

# Example skill

One paragraph on the outcome the skill produces and for whom.

## When to use

- Cases that should route here.
- Cases that should route elsewhere, with the alternative named.

## Inputs to confirm first

- Decisions that change the outcome and cannot be inferred safely.

## Workflow

1. Steps in execution order, each starting with a verb.
2. Decision rules inline where a step branches.

## Decision rules

- Boundaries that must hold on every run.

## Progressive disclosure

| Step | Read |
| --- | --- |
| Detail needed only for one mode | Link to the reference file |

## Boundaries

- What the skill must never do without fresh authorization.
```

## Frontmatter rules

- `name` is short, lowercase, hyphenated, and action-oriented. It matches the folder name.
- `description` states the work handled and the trigger, plus an explicit exclusion for the most likely misrouting. Keep it to one or two sentences.
- Do not put project names, personal identifiers, credentials, or local paths in frontmatter or examples.

## Review checklist

- **Routing:** Does the description identify the right tasks and exclude likely unrelated requests?
- **Actionability:** Are the instructions specific enough to change decisions without prescribing unnecessary steps?
- **Scope:** Are user authorization, privacy, and destructive-action boundaries clear?
- **Portability:** Are paths, names, clients, and examples generic or clearly marked as replaceable?
- **Structure:** Are references linked, focused, and loaded only when needed? Does each reference cover one decision?
- **Consistency:** Do examples, scripts, and references agree with the entrypoint?
- **Links:** Does every linked file exist, and does every heading anchor resolve?
- **Size:** Is the entrypoint short enough to act from alone, with detail pushed to references?

## Anti-patterns

- Restating generic capabilities or policy already enforced elsewhere.
- A description that matches everything and therefore routes nothing.
- Examples that encode one project's names, paths, or data as universal rules.
- A single reference that mixes two unrelated decisions, forcing readers to load both.
- Scripts that hardcode paths, credentials, or environment assumptions instead of taking them as arguments.
- Instructions that imply permission to delete, publish, or transmit data in a future run.

## Testing a skill

Read the skill as a fresh user with a synthetic task. Check that the entrypoint alone is enough for the common case, that each reference loads only when its step needs it, and that a misrouted request is excluded by the description. Run any included script with `--help` and on a disposable fixture before trusting it on real data.
