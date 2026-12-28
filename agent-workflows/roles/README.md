# Agent roles

Focused role prompts for systems that support separate agents. Each file is Markdown role instructions, not an executable agent. A role does not grant tools, access, or authority the environment does not provide.

| Role | Nature | Use for |
| --- | --- | --- |
| [document-archivist](document-archivist.md) | Executing | Planning and executing user-authorized organization of document collections |
| [cleanup-reviewer](cleanup-reviewer.md) | Read-only review | Independently reviewing a proposed workspace cleanup |
| [skill-quality-reviewer](skill-quality-reviewer.md) | Read-only review | Reviewing skill and agent Markdown for routing, scope, and clarity |
| [corpus-mapper](corpus-mapper.md) | Read-only review | Mapping a document set before restructuring or extension |
| [source-researcher](source-researcher.md) | Research and review | Finding and checking sources for supplied claims |
| [section-writer](section-writer.md) | Scoped writing | Adding sections to one document without changing existing text |
| [fidelity-verifier](fidelity-verifier.md) | Read-only review | Independently checking content and structure after edits |
| [balance-reviewer](balance-reviewer.md) | Read-only review | Reviewing contested framing and attribution |

## Roles versus skills

- A **skill** describes a reusable workflow any agent can follow, such as [document archiving](../document-archiving/SKILL.md) or [document restructure](../document-restructure/SKILL.md).
- A **role** narrows that workflow to one agent's mission, inputs, boundaries, and handoff. An executing role can plan and apply authorized changes; a reviewing role checks a plan or draft without performing it.

Keep execution and review separate when independence matters. A reviewer's approval is not authorization to delete, publish, or transmit data; authorization is checked at execution time.

To write a new role, follow [role prompts](../skill-authoring/references/role-prompts.md) and the [skill template and checklist](../skill-authoring/references/skill-template-and-checklist.md). For the combined research workflow, see [document research toolkit](../document-research-toolkit.md).

[Agent workflows index](../README.md)
