---
name: github-workflow-review
description: Review any repository's git and GitHub setup (Actions workflows, caching, performance, job splitting, Dependabot, rulesets, hooks, supply-chain security, repo hygiene, editor tooling) and return prioritized, free-plan-aware suggestions plus an organized Markdown report. Use this whenever the user shares a repo, zip, or workflow files, or asks to review git workflows or CI, "get the most out of free GitHub/git", speed up or cache CI builds, set up Dependabot, CODEOWNERS or branch rules, harden GitHub Actions, or tune their VS Code git setup, even if they only say "any suggestions for my git workflow?" or "review my repo".
---

# GitHub workflow review

Turn a repository's configuration into a ranked list of improvements the owner can act on, tuned to what GitHub gives away for free. The value is in noticing what the project's own tooling does not do (nothing triggers automatically, protections not enabled, caches that never hit) and in explaining trade-offs, not in listing generic best practices.

## Workflow

1. **Establish context.**
   - What was provided: a zip (check whether `.git` is inside, because without it history, branches and commit habits cannot be assessed), a path, a URL, or loose files. If a URL is given, fetch it.
   - Plan and visibility: free plan? public or private repo? This changes almost everything (minutes, rulesets, scanning, attestations). If unknown, say what depends on it instead of guessing.
   - Editor and OS, when they matter for the advice. Ask at most one short question, and only if the answer would change the suggestions. Never assume an OS from hints in docs; the user's own statement wins, and you correct earlier advice when it arrives.
2. **Inventory.** If you have a filesystem, run `python3 scripts/audit_repo.py <repo-root>` for a fast factual scan (triggers, permissions, unpinned actions, cache keys, Dependabot coverage, case collisions, hook modes, missing community files). Treat its warnings as pointers, then read the workflows, composite actions, helper scripts they call, and the project's own CI/contributing docs yourself. The script uses text heuristics and will miss things.
3. **Verify volatile facts before stating them.** Plan limits, which features are free for public or private repos, action versions, cache quotas and pricing change. Search current GitHub docs for anything you will assert as a limit or entitlement, cite it, and hedge ("as far as I know", "check Settings") for what you could not confirm.
4. **Analyze through the lenses** in `references/checklist.md`: triggers and structure, security, caching, performance, splitting and concurrency, dependencies, GitHub settings, local hooks and editor, repo hygiene, releases and signing, cross-repo contracts. Read `references/pitfalls.md` before recommending anything involving concurrency, required checks, caches, CODEOWNERS or tag rules, because these have non-obvious failure modes.
5. **Respect the project's own rules and intent.** If the repo has rules about approvals, test execution, version preservation or "do not run X", propose changes and never apply or execute them. If a design looks odd (no daemon, no snapshots, unique cache keys), look for the stated reason before calling it a flaw, and explain the trade-off when you still suggest changing it.
6. **Prioritize.** Rank by payoff over effort (P0 blocks everything, such as a private repo whose jobs all skip; P1 high payoff and cheap; P4 nice to have). Lead with the single biggest gap.
7. **Deliver.**
   - Chat reply first: the biggest gap, then suggestions in priority order, concise. For follow-up rounds ("any more?"), give only new items and say which earlier advice you are refining.
   - When the user asks for a file, or asks for everything organized, write a Markdown report (structure below) to the outputs folder and present it. Do not produce a file unprompted for a quick review.
   - State plainly what you could not assess (history, real run times, live GitHub settings, anything you did not execute).

## Principles

- **Config review, not execution.** Do not run workflows, builds or deletions, and do not call the network on the user's behalf unless asked. Say that numbers such as run times are hypotheses to check against their own logs.
- **Evidence over assertion.** Cite file and line when you point at a problem. When you infer something from docs or hints, label it as an inference.
- **Fit the scale.** A solo maintainer cannot approve their own PR, so "require code-owner review" would lock them out; a team has different needs. Say which case your advice assumes.
- **Correct yourself openly.** If a later fact (OS, plan, a file you had not read) changes earlier advice, say so in one sentence and give the corrected version.
- **Keep third-party claims modest.** Name tools and features you know exist; do not invent flags or settings paths. If unsure of an exact option, describe the capability and tell the user where to confirm.
- **Prefer small, reversible changes first**, and tie each suggestion to what it fixes.

## Report structure (when writing the Markdown file)

Use this order; drop sections that do not apply.

1. Title, scope and caveats (what was reviewed, what was not, environment)
2. Verdict (3-4 sentences) and what is already strong
3. Priority roadmap table: priority, item, effort, payoff
4. Findings by lens, each with the why and a minimal snippet or setting (see `references/snippets.md`)
5. Editor and OS section when relevant (`references/editor-and-os.md`)
6. Advanced suggestions
7. Corrections and refinements made during the conversation
8. Suggested first week checklist

## Reference files

- `references/checklist.md`: what to check under each lens, with the reasoning. Read in full on a first review.
- `references/pitfalls.md`: gotchas that make plausible advice wrong. Read before advising on the topics listed in step 4.
- `references/snippets.md`: minimal YAML, git config and editor files to adapt. Copy and adjust; never paste blindly.
- `references/editor-and-os.md`: VS Code and Linux/macOS/Windows specifics.
- `scripts/audit_repo.py`: read-only inventory. `python3 scripts/audit_repo.py --help`.
