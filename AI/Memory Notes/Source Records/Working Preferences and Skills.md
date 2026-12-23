# Working Preferences and Skills

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Preferences · Base export</summary>

Source file `base-engineering-and-project-notes/preferences.md`.

````markdown
---
name: preferences
description: How the user wants Claude to respond: output delivery and format preferences.
aliases: [response preferences]
---

- don't create files unless explicitly requested; send everything in chat
- for design, UI and code reviews: wants critical, thorough findings, a long list rather than a short one, prioritised by severity
- when asking for a consolidated review file (e.g. full.md): wants it well organised
````

</details>

<details>
<summary>Preferences · Export 1</summary>

Source file `01-android-development/preferences.md`.

````markdown
---
name: "preferences"
description: "How the user wants Claude to behave in responses; general rules for all projects first, then Android-specific ones."
---

## All projects
- don't send/present files until explicitly requested — draft and hold, don't auto-publish or present_files
- read the README and current source first; preserve unrelated edits and existing architecture/patterns; don't commit unless requested
- complete authorized work and ask only for missing decisions
- no build/compile/packaging, migrations, automated-test work or version changes unless explicitly requested
- never imply compilation, device or deployment verification that wasn't done
- confirm destructive actions; keep secrets out of logs
- keep README/docs compact with current behavior only, no dated logs or archives

## Android / Compose projects
- preserve existing DI/Compose patterns
- UI changes: keep 48dp touch targets, RTL, large text, focus, reduced motion and all themes/fonts working; reuse shared tokens, controls and bilingual resources; don't announce ticking timers
- set busy guards before writes, cancel stale reads, preserve drafts/selections, never auto-replay uncertain writes (answers, toggles, creates, finish, sync)
````

</details>

<details>
<summary>Preferences · Export 2</summary>

Source file `02-projects-documents-and-study/preferences.md`.

````markdown
---
name: "preferences"
description: "How the user wants Claude to behave in responses."
---

- prefers clarifying/elicitation questions delivered as a plain text list rather than interactive tap-to-select buttons
- wants answers kept in the chat reply always; do not create/save files unless explicitly requested
- when restructuring a case or other text: keep every detail, do not drop or shorten anything that carries meaning
````

</details>

<details>
<summary>Profile · Export 2</summary>

Source file `02-projects-documents-and-study/profile.md`.

````markdown
---
name: profile
description: Who the user is: resident physician preparing for psychiatry board exam; writes in Arabic.
aliases: [resident doctor]
---

- resident physician (طبيب مقيم)
- writes in Arabic
````

</details>

<details>
<summary>Skills and tooling · Export 2</summary>

Source file `02-projects-documents-and-study/topics/skills-and-tooling.md`.

````markdown
---
name: skills-and-tooling
description: How the user wants reusable skills and memories built: project-agnostic, created as files and kept updated.
aliases: [skills, reusable skills, مهارات]
---

- asked to create skill files and memories and to update them
- wants the skills to be project-agnostic (reusable across projects, not tied to one app)
````

</details>

<details>
<summary>Preferences · Export 3</summary>

Source file `03-native-ui-and-board-prep/preferences.md`.

````markdown
---
name: preferences
description: How the user wants Claude to behave: file-creation rule, Android UI review coverage, logic-review scope (no new features).
aliases: [file preference]
---

- don't generate files unless I request one (asked to remember this; applies going forward)
- for Android UI/design reviews (any project): cover responsiveness/speed, unified components, and spare token/mode values for a stable design
- for logic/code reviews (any project): review the logic of what already exists; no complete new features needed
- for UI reviews (any project): also cover ease of use, sections, collapsible possibilities, gaps (spacing) and cards; suggest which reusable components/composables to create; give concrete enhancements, not just observations
````

</details>

<details>
<summary>Profile · Export 3</summary>

Source file `03-native-ui-and-board-prep/profile.md`.

````markdown
---
name: profile
description: Who the user is: psychiatrist preparing for board exams.
aliases: []
---

- psychiatrist
````

</details>

<details>
<summary>Preferences · Export 4</summary>

Source file `04-android-app-notes/preferences.md`.

````markdown
---
name: "preferences"
description: "How the user wants Claude to behave across tasks (output format, deliverables)."
---

- Don't generate files (reports, markdown, docs) unless I explicitly request them; give reviews and suggestions in the chat reply.
- Update memory automatically, without asking, whenever I find a more efficient, token-conservative or smarter way of working, as long as it doesn't reduce the quality of thinking or output.
````

</details>

<details>
<summary>Profile · Export 4</summary>

Source file `04-android-app-notes/profile.md`.

````markdown
---
name: "profile"
description: "Who the user is — professional background and durable context."
---

- Psychiatrist (preparing for psychiatry board examination as of late Oct 2026).
````

</details>
