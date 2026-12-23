# Git and GitHub Actions

Original passages from the 30 November 2026 memory exports, grouped by subject. Expand a source to see its original text and metadata.

<details>
<summary>Git workflow practices · Base export</summary>

Source file `base-engineering-and-project-notes/topics/git-workflow-practices.md`.

````markdown
---
name: "git-workflow-practices"
description: "Project-agnostic git/GitHub Actions workflow suggestions and CI review checklist to reuse on any repo"
---

- asked to remember: project-agnostic git workflow suggestions and skills (general CI/repo practices, not tied to one project)
- asked to remember: triggers: run cheap checks (lint, workflow lint, unit tests) automatically on pull_request and push to the default branch; keep heavy jobs (emulator, CodeQL, release) manual or scheduled; add one aggregate gate job as the single required status check
- asked to remember: pin third-party actions to full commit SHAs with a version comment, and keep them current (watch runtime deprecations such as Node versions); use Dependabot for github-actions plus the build ecosystem (gradle/npm/pip) with grouping, cooldown, and major-update ignores for coupled toolchains
- asked to remember: least privilege: top-level permissions contents: read, widen per job only; persist-credentials: false; pass untrusted input through env, never interpolate into run; never use pull_request_target with contributor code
- asked to remember: caching: write caches only on the default branch and read-only elsewhere; verify a cache is actually being populated
- asked to remember: policy and lint scripts: parse YAML with a real parser, not regex; unit-test them with bypass fixtures; run actionlint (and zizmor) once, not duplicated across workflows
- asked to remember: dependency hygiene: scheduled vulnerability scan with an ignore file (id, reason, expiry); include build-plugin and annotation-processor classpaths; submit the dependency graph
- asked to remember: reduce duplication: composite action for shared setup, single source for SDK/tool versions, track the executable bit in git (100755) instead of chmod in CI
- asked to remember: artifacts: short retention is fine but keep evidence long enough to download; cleanup workflows only make sense if retention outlives expiry; logs and job summaries do not count toward storage
- asked to remember: repo health files: CODEOWNERS, SECURITY.md, LICENSE, PR and issue templates, .gitignore for keys and build outputs, .gitattributes for line endings
- asked to remember: secrets: enable platform secret scanning and push protection, broaden custom patterns, scan history
- asked to remember: when reviewing CI, verify rather than assume: run actionlint, resolve pins to their tags, check each action's runtime, test policy scripts with bypass cases, and report findings by severity
````

</details>

<details>
<summary>Git workflow · Base export</summary>

Source file `base-engineering-and-project-notes/topics/git-workflow.md`.

````markdown
---
name: "git-workflow"
description: "Project-agnostic git, GitHub Actions and repo-hygiene suggestions/checklist to reuse when reviewing or setting up any repository"
---

- asked to remember (project-agnostic git/workflow suggestions and skills):
- asked to remember: .gitignore should cover sensitive file types (backups/connection files, *.pem/*.key/*.p8, keystores, local env, local release/output dirs, editor/venv dirs), with explicit negation for deliberate test fixtures
- asked to remember: .gitattributes: eol=lf default, binary types listed, linguist-generated/-diff for generated JSON and schemas, whitespace exemptions for upstream license texts
- asked to remember: CODEOWNERS should cover workflows, build/signing scripts, hooks, manifest/proguard, backup rules, license/security docs; it only gates anything if a ruleset requires code-owner review; for a solo maintainer use a PR rule with 0 approvals plus required checks
- asked to remember: rulesets: block force-push and deletion on the default branch; protect release/version tags from update/deletion but not creation if CI creates them; an empty bypass list means the owner must disable the ruleset to scrub a leaked secret
- asked to remember: hooks: ship in .githooks with a one-line installer for core.hooksPath; pre-push should read stdin, skip pure deletions and check the pushed commits (not the working tree); add a commit-msg hook enforcing the documented convention and a cheap pre-commit (git diff --cached --check, secret regexes on staged content)
- asked to remember: Actions pinning: full SHA on every uses: line with a `# vX.Y.Z` comment (enforce with a check), verify SHAs map to upstream tags via git ls-remote, Dependabot github-actions needs `directories` including composite actions under .github/actions, use cooldown (~7 days) and ignore majors for tightly coupled toolchains
- asked to remember: manual-only (workflow_dispatch) workflows mean no gate and Dependabot PRs get no CI; add a cheap pull_request integrity workflow; default-branch guards stop dispatch on other branches
- asked to remember: free security settings on public repos: private vulnerability reporting (SECURITY.md needs a fallback contact), Dependabot alerts and security updates, secret scanning with push protection, dependency submission for Gradle, CodeQL including the actions language, optional OpenSSF Scorecard and zizmor
- asked to remember: releases: separate build and sign jobs, environment secrets restricted to the default branch, build provenance attestations (attest-build-provenance and gh attestation verify), consider immutable releases, link the commit not a run URL in notes, generate notes from CHANGELOG or .github/release.yml
- asked to remember: tags: per-build reservation tags accumulate forever if deletion is protected; keep numbering consistent across tag families (build code in tag and release title)
- asked to remember: evidence and cleanup: do not link run URLs if old runs are auto-deleted; commit small hash-bearing summaries instead; scheduled workflows auto-disable after 60 days of repo inactivity on public repos
- asked to remember: templates: issue forms with labels, version/OS/device fields, privacy warning for screenshots, config.yml with blank issues off and private-reporting link; PR template with changelog and linked-issue checkboxes; make them bilingual if the audience is
- asked to remember: policy scripts that hard-code exact workflow text are change-detectors; split generic rules from per-workflow snapshots; avoid duplicating whole job definitions across workflows
- asked to remember: dependency supply chain: lockfiles or Gradle verification-metadata, OSV scanning of Maven plus PyPI and GitHub Actions, run a history secret scan before each production release
- asked to remember: use `main` as the default branch name; renaming means updating environment branch rules and docs
- asked to remember: CI emulator/test matrices should cover minSdk and targetSdk, not only middle API levels
- asked to remember: review method: run the repo's own checkers and a pinned actionlint in a scratch copy, simulate `git init && git add -A` to check modes, duplicates, large files and `git diff --check`, and beware `$'\r'` false positives under dash/sh
- asked to remember: branching and commits: trunk-based flow, short-lived `type/short-name` branches, squash merge, linear history, auto-delete head branches, commit messages `type(scope): summary`, Dependabot `commit-message.prefix: chore(deps)` plus a `dependencies` label
- asked to remember: add `.git-blame-ignore-revs` before any mass reformat; optional CLAUDE.md containing `@AGENTS.md` so Claude Code picks up repo rules
- asked to remember: one fast `pull_request` gate (read-only token, no secrets, repo integrity checks first, compile and unit tests later); update the workflow policy script in the same PR; Actions settings: approval for fork PR workflows, read-only default GITHUB_TOKEN, require full-SHA-pinned actions if offered
- asked to remember: pass inputs through `env`, never `${{ }}` inside `run:`; enforce it in the policy script and allow `secrets.` only in the signing step
- asked to remember: Dependabot also needs a pip entry for hash-pinned CI requirements; check the first run picks the file up
- asked to remember: run the minified release on an emulator in CI (sign with a throwaway key, launch, assert no FATAL in logcat); run a non-packaging task twice to prove configuration-cache reuse
- asked to remember: validate gradle-wrapper.jar (wrapper-validation or checksum) and guard any customised gradlew with a repo check, because wrapper upgrades and Dependabot regenerate it and silently drop custom logic
- asked to remember: release assets should include checksums, R8 mapping.txt, the signing cert fingerprint with the `apksigner verify --print-certs` command, ideally a build attestation; signing environment gets a required reviewer; write a key-custody doc (backups, passphrase holder, loss plan) with no secrets
- asked to remember: debug CI builds need a stable dedicated debug signer (not committed) and monotonic versionCode so they can update each other; a debug publish must never take the Latest badge; prune debug releases with a dry-run-default script
- asked to remember: unanchored `.gitignore` directory patterns like `local/` also ignore nested source packages such as `data/local`; anchor with a leading slash
- asked to remember: docs linking into git-ignored files 404 on GitHub; docs that copy action SHAs or toolchain versions drift, so add a check or avoid copying; keep validation evidence separate from a CHANGELOG
- asked to remember: repo basics checklist: LICENSE, SECURITY.md, CODEOWNERS, PR template mirroring project rules, issue forms warning not to paste secrets, CHANGELOG.md, .editorconfig, optional pre-push hook via `git config core.hooksPath .githooks`
````

</details>
