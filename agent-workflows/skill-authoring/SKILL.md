---
name: skill-authoring
description: Create or revise reusable agent skills and role instructions with clear routing, progressive disclosure, and scope boundaries. Use when the user asks for skill files, agent prompts, or reusable workflow guidance.
---

# Skill and Agent Authoring

Write instructions that change decisions or make a recurring workflow more reliable. Avoid restating generic capabilities or policy already enforced elsewhere.

## Skill design

- Give each skill a short, action-oriented lowercase name and a discriminating YAML `description` that states what work it handles and when it applies. Include what the skill does not handle so routing stays precise.
- Keep `SKILL.md` focused on purpose, core workflow, decision rules, and links to relevant references. A reader should be able to act from the entrypoint alone for the common case.
- Put substantial, conditional detail in `references/`; add scripts only when they automate a repeatable task or materially reduce errors.
- Preserve the user's authorization boundaries. A skill can describe a plan, but cannot grant future permission to delete, publish, contact, or transmit data.
- Keep defaults configurable when users or workspaces may differ. Mark examples as examples, not universal rules.
- Use progressive disclosure: load a reference only for the workflow mode that needs it. Split a reference when it covers two different decisions; keep it together when splitting would force the reader to load both anyway.

## Agent role files

- State the role, intended tasks, inputs, expected outputs, and boundaries.
- Keep a role focused. Separate execution from read-only review when that improves independence.
- Avoid personal or organization-specific assumptions. Use neutral examples and replaceable placeholders.
- Do not imply tools, access, or authority that the target environment may not provide.

For copy-paste templates and a review checklist, read [skill-template-and-checklist.md](references/skill-template-and-checklist.md). For role-prompt structure, read [role-prompts.md](references/role-prompts.md).

## Review

Read the instructions as a fresh user would. Check that the trigger description is precise, each linked reference exists, no example reveals private information, and the guidance does not conflict with the target environment. Keep the smallest useful set of files.

Source: generalized from a reusable agent and skill kit supplied for integration; examples use synthetic values and no project-specific paths.
