# Working preferences for AI assistants

Carried over from notes exported on 30 November 2026.

## All tasks

- don't create files unless explicitly requested; send everything in chat
- for design, UI and code reviews: wants critical, thorough findings, a long list rather than a short one, prioritised by severity
- when asking for a consolidated review file (e.g. full.md): wants it well organised
- prefers clarifying/elicitation questions delivered as a plain text list rather than interactive tap-to-select buttons
- wants answers kept in the chat reply always; do not create/save files unless explicitly requested
- when restructuring a case or other text: keep every detail, do not drop or shorten anything that carries meaning
- Don't generate files (reports, markdown, docs) unless I explicitly request them; give reviews and suggestions in the chat reply.
- Update memory automatically, without asking, whenever I find a more efficient, token-conservative or smarter way of working, as long as it doesn't reduce the quality of thinking or output.
- asked to create skill files and memories and to update them
- wants the skills to be project-agnostic (reusable across projects, not tied to one app)

## Projects and code

- don't send/present files until explicitly requested — draft and hold, don't auto-publish or present_files
- read the README and current source first; preserve unrelated edits and existing architecture/patterns; don't commit unless requested
- complete authorized work and ask only for missing decisions
- no build/compile/packaging, migrations, automated-test work or version changes unless explicitly requested
- never imply compilation, device or deployment verification that wasn't done
- confirm destructive actions; keep secrets out of logs
- keep README/docs compact with current behavior only, no dated logs or archives
- preserve existing DI/Compose patterns
- UI changes: keep 48dp touch targets, RTL, large text, focus, reduced motion and all themes/fonts working; reuse shared tokens, controls and bilingual resources; don't announce ticking timers
- set busy guards before writes, cancel stale reads, preserve drafts/selections, never auto-replay uncertain writes (answers, toggles, creates, finish, sync)
- don't generate files unless I request one (asked to remember this; applies going forward)
- for Android UI/design reviews (any project): cover responsiveness/speed, unified components, and spare token/mode values for a stable design
- for logic/code reviews (any project): review the logic of what already exists; no complete new features needed
- for UI reviews (any project): also cover ease of use, sections, collapsible possibilities, gaps (spacing) and cards; suggest which reusable components/composables to create; give concrete enhancements, not just observations

## Android rules

- security first — no hidden/debug gestures in production paths, no FLAG_SECURE-less patient screens, never silently regenerate encryption keys over an existing DB, no plaintext PHI in logs or cache leftovers
- UI — Arabic/RTL-first, all text in strings.xml with plurals, uiNumber() for every number, theme tokens instead of hardcoded dp/colors, 48dp touch targets, severity never by color alone
- Compose — hoist state, stable/immutable models, ID sets instead of list-contains on data classes, no per-frame recomposition (e.g. IME insets), @Preview for shared components
- process — never claim build/test/device verification that was not run; add tests for auth, mutations and publication; keep one primary action per screen

## Android review habits

- works on several Android apps: aqaqeer-android, android-quiz-app, shiftreport-android
- recurring review topics: UI design/polish and responsiveness, logic flow/enhancements, tokenization, new components/composables, what to split or merge
- spare unused design tokens are intentional (protect the current design, future template or future use); may be modified or extended
- apps are working fine and are running projects; wants enhancements and polish, no big new features
- wants logic reviews without extreme edge cases
- apps use RTL and bilingual resources
- may ask for review findings written up as a full .md file
- builds Android apps with Jetpack Compose and Arabic RTL interfaces
- goals for the review: polishing, ease of use, and speed, while keeping the app's beauty

## Background

- Psychiatrist (resident physician preparing for the psychiatry board examination as of late October 2026); writes in Arabic.

[Library index](../README.md)
