# Pre-project checklist: before the first prompt

Use this before you start any new vibe-coded project, so you build the right thing cleanly. Write the answers down. The result is a short plan you can hand to the AI before any code exists.

## 1. Define the idea

- [ ] I can describe the app in 2–3 sentences: what it does and who it is for.
- [ ] I know the ONE core feature that makes it worth building. Everything else is secondary.
- [ ] I have written what "done" means for a first working version (the MVP).
- [ ] I have written what I am explicitly NOT building yet. Scope creep is the fastest way to sink these projects.

**Choosing the core feature:** ask "if the app only did one thing, what would make it worth opening?" That is the core. Everything else is version 2.

## 2. Platform and tech choices

- [ ] Platform chosen (web, Android, iOS, or cross-platform), with a reason: audience, familiarity, distribution.
- [ ] Tech stack fixed, or left to the AI? If I fix it, I write the choice down.
- [ ] Backend needed, or can it run entirely on the device or in the browser? A backend adds hosting, authentication, and database work.
- [ ] Data persistence chosen: local storage, a simple file, or a real database.

**Platform guidance:**

| Choice | Pick this if... |
| --- | --- |
| Android (native, usually Kotlin with Jetpack Compose) | The target users are on Android only. |
| Web | Users need to reach it from any device, with no install step. |
| Cross-platform (Flutter, React Native) | You want one codebase for both iOS and Android. |

**Backend guidance:**

- No backend: the data matters only on one device, there are no accounts, and nothing is shared between users.
- Backend needed: multiple users must see the same data, or the data must survive a reinstall or a new device.
- Avoid a backend in version 1 unless the core feature requires it.

## 3. Design before code

- [ ] A rough wireframe or written description of the main screens exists.
- [ ] The user flow is mapped in 2–4 steps (first screen, then action, then result).
- [ ] Reference apps for the feel (not to copy) are noted.
- [ ] Minimum design decisions are made: colors, fonts, light and dark mode. Or I explicitly chose "system default for v1."

Tip: you do not need design skills. Describe the screens in words ("a list screen, then a detail screen with an edit button") and ask the AI for a simple wireframe before any real code.

## 4. Data and logic

- [ ] The core data types are listed (for example: tasks, users, scores).
- [ ] The relationships between them are written (one user has many tasks).
- [ ] Any sensitive data is flagged now, because it changes storage and security decisions later.

**Sensitive data decision:**

1. Does the app store or transmit anything personal or medical, even indirectly (names, schedules, notes, identifiers)?
   - No: standard practices are enough.
   - Yes: treat the data as sensitive by default. Before building that part, ask the AI: "what are the security and privacy risks of how this app handles [this specific data]?"
2. Is data shared outside the device (over a network or to a cloud service)?
   - Yes: confirm encryption in transit (HTTPS at minimum). Ask the AI to confirm it explicitly. Do not assume it.

Apps used in healthcare or other regulated settings carry higher stakes even when they are simple. Check the rules that apply to that setting before handling any real data.

## 5. Project structure and AI workflow

- [ ] Scaffold the project structure first, then build feature by feature. This avoids giant, unreviewable code dumps.
- [ ] Version control (git) from the first commit, not added later.
- [ ] Automated tests run in continuous integration (CI) from the start.
- [ ] Naming and folder conventions are decided, or the AI decides and I stay consistent with its choice.

## 6. Security and safety basics

- [ ] No API keys or secrets are in committed code. They belong in environment variables or a secret store.
- [ ] A plan exists for any user data the app collects.
- [ ] Third-party libraries and the permissions they need are known.

## 7. Scope check

- [ ] Every planned feature can be verified by me (see the [review checklist](review-checklist.md)).
- [ ] Build order is core first, nice-to-haves last.
- [ ] Checkpoints are planned: pause and fully test before the next feature.

## Rule of thumb

A good pre-project plan is a 2–3 sentence description, rough screen sketches, and a data list. You could give those to the AI before any code exists, and it would have what it needs to scaffold a sensible first version without restructuring later.
