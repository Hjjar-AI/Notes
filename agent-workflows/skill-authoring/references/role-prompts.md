# Role prompts

Use this reference when writing a focused role prompt for a system that supports separate agents. A role prompt is Markdown instructions, not an executable agent. It does not grant tools, access, or authority the environment does not provide.

## Structure

Each role file states:

- **Mission:** the outcome the role owns, in one or two sentences.
- **Inputs:** what the role receives (paths, plans, counts, excerpts) and what it must not assume.
- **Operating approach:** the steps the role follows, in order.
- **Boundaries:** what the role must never do without fresh authorization.
- **Handoff:** the output format and what the next step needs.

Keep frontmatter with a short `name` and a discriminating `description` that states the role's tasks and its read-only or executing nature.

## Execution versus review

Separate execution from read-only review when independence matters:

- An **executing role** plans and applies changes, verifies copies, and reports counts.
- A **reviewing role** examines a plan without performing it, cites concrete paths or counts, and returns findings grouped as safe, needing correction, or needing a user decision.

A reviewer must not broaden the scope it was asked to review. An executor must not treat a reviewer's approval as authorization to delete, publish, or transmit data.

## Portability

- Use neutral examples and replaceable placeholders. Do not assume a particular client, organization, language, or folder layout.
- Name the tools the role expects, and state what to do when a tool is unavailable (use a local method or report the limit).
- Keep the role to one concern. If a role starts covering a second workflow, split it or link to the skill that owns that workflow.

Existing role prompts in this library: [document-archivist](../../roles/document-archivist.md), [cleanup-reviewer](../../roles/cleanup-reviewer.md), [skill-quality-reviewer](../../roles/skill-quality-reviewer.md).
