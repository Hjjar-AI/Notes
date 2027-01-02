# Review checklist by lens

## 0. Method before the lenses

The twelve lenses below are the checklist. This section is how to use them: what to inventory, how to trace one path end to end, what a reviewable gate looks like, and how to report a finding that someone else can check.


### Inventory the implementation

Read the workflows, composite actions, scripts, package markers, version authority, artifact consumers, and repository controls. Name the selected checkout and scope. Inspect branch protection, costs and optional services only through the appropriate current account context. For static review, record where repository settings could only be inferred from source. [GitHub repository controls and CI provenance](../../../git/github-repository-and-ci.md)

| Review lens | Questions to resolve |
| --- | --- |
| Triggers and required checks | Which refs and paths produce each named check? Can a filtered required check remain pending? Which inputs are typed values and which arrive as strings? |
| Permission and trust | Which jobs can write, read secrets, access a private artifact or use a production environment? Which inputs come from untrusted refs or text? |
| Execution and cost | Which jobs can share source checks, caches or a matrix? Where do rate limits, startup time or runner availability constrain parallelism? |
| Dependencies and integrity | Are the toolchain, third-party actions, wrappers and reusable helpers traceable? Can a proposed dependency upgrade violate the minSdk or build floor? |
| Artifacts and releases | Which run, attempt, commit and artifact digest are needed by signing or publication? How do retention, retries and version allocation interact? |
| Local tooling | Which hooks, editor settings and outputs are shared intentionally? Which commands or paths vary by OS or workstation? |

### Trace one path end to end

Start at a specific run trigger and follow its job guards through outputs, artifact upload/download, permissions and cleanup. For example, when a build feeds signing, trace the exact artifact ID, expected APK identity, source commit and certificate. Reconcile the version reservation before retrying a failed job. For concurrency, distinguish replacing a pending run from canceling an active one. Use current workflow documentation when selecting queue behavior. [GitHub Actions concurrency](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency)

### Build reviewable gates

Use a cheap PR gate where the project wants feedback for every PR, including automated dependency updates. If path filters govern individual jobs, verify the aggregate required check still reports on unaffected PRs and checks dependencies that did run. Keep heavy, privileged or costly work on an explicit trigger. Choose runner, scheduling and retention policy in the repository.

Read YAML with a parser, keep general policy rules separate from project-specific required job contracts, and run the project's pinned lint tool once where appropriate. Review full action SHAs and check they match the reviewed upstream tags and runtime. Check that update tooling watches the intended workflow, local composite-action locations and the actual lock or pinned requirements files. Record findings against the exact files and version consulted.

### Report changes that can be checked

For each finding, record the source location, observable effect, suggested change and confirming check. Mark hosted-only claims separately from static findings. Separate workflow file quality from the actual repository settings and runtime behavior. Link to the smallest source-only check, then the smallest relevant hosted or runtime check if authorized.

### Where the material comes from

The method above and the lenses below come from reviewing real repositories: the Aqaqeer workflow instructions, the Mukhtabir historical workflow audit and ShiftReport Git operations. Related references in this skill: [pitfalls](pitfalls.md), [snippets](snippets.md), [editor and OS notes](editor-and-os.md), and the read-only [inventory helper](../scripts/audit_repo.py).

Contents: 1 Triggers and structure, 2 Workflow security, 3 Caching, 4 Performance, 5 Splitting and concurrency, 6 Dependencies, 7 GitHub settings, 8 Local hooks and git technique, 9 Repo hygiene and legal, 10 Releases and signing, 11 Cross-repo contracts, 12 Testing the tooling itself.

Each item says what to look for and why it matters. Confirm anything about limits or entitlements against current GitHub docs before stating it.

## 1. Triggers and structure

- **Does anything run automatically?** A repo whose workflows are all `workflow_dispatch` finds broken commits only when someone remembers to run a check. Cheap checks (lint, compile, unit tests, workflow syntax, repo integrity) belong on `pull_request` and `push` to the default branch. Standard hosted runners are free for public repos; private repos draw on a limited allowance, so weigh minutes there.
- **Heavy or destructive jobs stay manual or gated:** emulator/E2E, signing, publishing, deletion and cleanup.
- **Default-branch-only gates.** A guard like `github.ref == default_branch` stops people testing workflow changes before merging. Keep it for jobs that delete, sign or publish; relax it for read-only checks that use only `contents: read` and no secrets.
- **Boilerplate.** The same long `if:` guard and checkout/setup steps repeated across many files suggests a reusable workflow (`workflow_call`), a composite action, or a single gate job. Check whether a policy script in the repo asserts file contents before recommending a refactor.
- **Path filters.** `paths-ignore` for docs-only changes saves minutes; see pitfalls for the required-check trap.
- **Scheduled runs** for slow security scans (CodeQL, dependency audit, secret-history scan) keep alerts fresh. Public repos with no activity for about 60 days get scheduled workflows disabled.

## 2. Workflow security

- Actions pinned to full commit SHAs (tags can move). Keep a trailing version comment so Dependabot can update them.
- Top-level `permissions:` set to least privilege (`contents: read`), with extra scopes granted per job.
- `actions/checkout` with `persist-credentials: false` unless the job needs to push.
- No untrusted context in `run:` scripts: values such as PR titles, branch names, issue or comment bodies must go through `env:` and be quoted, never interpolated with `${{ }}` into shell.
- `pull_request_target` and `workflow_run`: they run with privileged tokens. Never check out or execute PR-head code in them.
- Secrets scoped to environments, used only in the job that needs them. Build jobs should not have signing secrets; signing runs in a separate job behind an environment with required reviewers (deployment protection is available for public repos on the free plan).
- Third-party actions: prefer well-known publishers, pin by SHA, review what they do with tokens.
- Tooling worth suggesting: a workflow linter (actionlint), a workflow security linter (zizmor), OpenSSF Scorecard for a posture score, CodeQL for the project languages plus the `actions` language, a secret scanner for history (gitleaks) and for staged changes (pre-commit).
- Supply chain for releases: build provenance attestations (public repos on all plans; private repos need an Enterprise plan, as far as known; verify), immutable releases, checksums published with artifacts.

## 3. Caching

- **What is cached and where is it saved?** List each cache step, its `path`, `key`, `restore-keys` and who saves it.
- **Per-run values in keys** (`run_id`, `run_attempt`, job index) make every run write a new immutable entry. The repo cache quota (default about 10 GB, least-recently-used eviction, unused entries expire after a week; verify) fills with near-duplicates and evicts the useful ones. The combined `actions/cache` action already saves only when the exact key missed, so a key built from the hash of dependency manifests is enough.
- **Scope the key per operation** when jobs need different dependency sets (lint, test, build). With a shared hash-only key, the first job to save hides the extra dependencies later jobs need, and they re-download forever.
- **Fallback restore key without the hash** so a dependency bump downloads only the delta instead of starting empty.
- **Task/build caches.** Check whether a build-tool cache (Gradle build cache, Turborepo/Nx, ccache, sccache, Bazel disk cache, Docker layer cache) is enabled in config but its directory is never persisted in CI. Enabled-but-unsaved means every run does full work.
- **Branch scoping.** A run can restore caches from its own branch, its base branch and the default branch. Saving from the default branch only, and restoring everywhere, keeps PR branches from filling the quota.
- **Ecosystem hints:** npm/pnpm store keyed on the lockfile; pip on requirements/lock hashes; Cargo on `Cargo.lock` plus target dir (careful with size); Go on `go.sum`; Gradle on build files plus wrapper properties; Maven on `pom.xml` hashes; Docker via buildx cache.
- **Artifact compression.** Already-compressed files (APK, PNG, MP4, ZIP) gain nothing from compression; `compression-level: 0` on `upload-artifact` saves time. Set `retention-days` to keep artifact storage small.

## 4. Performance

- **Measure before tuning.** Look for existing timing logs, `--profile`/build-scan style output, or add one to the retained diagnostics.
- **Conservative CI flags** left over from smaller machines: no daemon, no parallelism, a single worker, small heap. Compare with the runner's actual CPU and memory (public-repo standard runners are larger than private ones; verify current specs) and with any resource log the project already writes.
- **Test parallelism** is often separate from build parallelism (for example forked test JVMs, `pytest -n`, `jest --maxWorkers`). Check memory per worker.
- **Redundant work across workflows:** several jobs each compile the same sources from scratch. Persisting task outputs (section 3) or building once and sharing artifacts removes duplicates.
- **Toolchain upgrades** that speed builds (newer compiler front-ends, non-transitive resource classes, faster package managers) often collide with a project's "preserve versions" policy; flag them as long-term items.
- **Git itself** is rarely the bottleneck in small repos. Mention partial/shallow clones (`fetch-depth: 1`, already the default for checkout), `git maintenance`, and LFS only if large binaries or long histories actually exist.

## 5. Splitting and concurrency

- **Matrix legs that serialize unnecessarily** (`max-parallel: 1` across legs that do not share a rate-limited resource). Split into separate jobs instead.
- **A single global concurrency group** shared by many workflows: only one run plus one pending run per group is kept, and a newer pending run replaces an older one. Dispatching several workflows in a row can silently drop one. Keep shared groups only where a real shared resource exists (for example a registry rate limit) and give light workflows their own groups.
- **PR runs** should use a per-ref group with `cancel-in-progress: true` so superseded pushes stop; release or deployment runs should not cancel.
- **Producer/consumer jobs** (build once, test on several targets) are good; check that the consumer downloads the same artifact it verifies, and that the producer itself is not serial when it could be a small matrix.
- **Long single jobs** that run several independent suites with `--continue` are candidates for a per-module matrix, but only once tests are slow; setup cost repeats per job.

## 6. Dependencies

- Dependabot ecosystems must match the manifests in the repo (actions, plus npm, pip, gradle, cargo, gomod, docker and so on). The audit script lists the gaps.
- Use grouping and a `cooldown` so new releases are not adopted instantly.
- **Version-coupled toolchains** (compiler plus framework plugin, language server, codegen) must move together; ignore or group them so Dependabot does not propose a breaking half-update. Versions written as bare strings (not dependency coordinates) are invisible to Dependabot.
- A version catalog or single source of truth for versions reduces drift.
- Dependency graph and alerts: enable Dependabot alerts; for ecosystems with weak static detection, submit the resolved graph from CI.
- An advisory scan (OSV, `npm audit`, `pip-audit`) on a schedule, with exceptions that expire.

## 7. GitHub settings (verify availability for the user's plan and repo visibility)

- Ruleset or branch protection on the default branch: block force-push and deletion, require PRs, require status checks once automatic checks exist.
- Secret scanning with push protection; Dependabot alerts and security updates; private vulnerability reporting; code scanning.
- Default workflow token set to read-only; restrict which actions can run if the project wants a strict allowlist.
- Environments with required reviewers for signing and production deploys.
- Tag rulesets for release tags only; do not protect tag patterns that a cleanup workflow deletes.
- Immutable releases for production once releases start.
- Signed commits (SSH signing works) when the project wants provenance.
- CODEOWNERS only routes review; enforcement needs a ruleset. See pitfalls for the solo-maintainer lock-out.

## 8. Local hooks and git technique

- Hooks that live in the repo are opt-in per clone (`core.hooksPath`). CI must run the same checks, otherwise the hook is only a convenience. Verify the executable bit on Linux/macOS; a non-executable hook is silently skipped.
- Pre-commit secret scanning of staged changes complements a post-push history scan.
- Commit conventions: Dependabot prefixes often imply Conventional Commits; a template or `commit-msg` hook makes it consistent and helps generated release notes.
- Daily-driver settings: `fetch.prune`, `push.autoSetupRemote`, `rebase.autoStash`, `rerere.enabled`, `merge.conflictstyle zdiff3`, `pull.rebase` or `pull.ff only`.
- Technique worth teaching when relevant: `git worktree` (especially if build output paths are keyed by checkout path), `commit --fixup` with `rebase --autosquash`, `bisect run`, `range-diff`, `.git-blame-ignore-revs` before any mass reformat or renormalization.

## 9. Repo hygiene and legal

- LICENSE present for public repos (no license means all rights reserved by default); NOTICE or third-party notices for bundled assets, especially fonts, icons, datasets and vendored code; check that content the project did not author can be republished.
- SECURITY.md with a private reporting path; CONTRIBUTING or contributor rules; PR template; issue forms plus `ISSUE_TEMPLATE/config.yml` (disable blank issues, link private reporting).
- `.gitignore` covers editor folders, env files, key and keystore formats, build output, local config; `.gitattributes` sets line endings and binary types; `.editorconfig` matches it.
- Case-only filename collisions (for example `README.md` and `readme.md`) break clones on Windows and macOS.
- Large or binary files: list the biggest; LFS only if needed.
- Relative links to sibling repos (`../other-repo`) do not resolve on GitHub; use absolute URLs.

## 10. Releases and signing

- Release naming and tag policy documented; generated release notes configured via `.github/release.yml`.
- Signing keys only in environment secrets, with a public certificate fingerprint checked after signing; protected off-device backup of the key; mismatched signers cannot update each other (mobile apps).
- Publication defaults to the safest option (artifact or draft) and requires an explicit choice to publish.
- Store signing (for example Play App Signing) lets a leaked upload key be revoked.

## 11. Cross-repo contracts

- If a client and a server live in separate repos, make the contract machine-checkable: publish the API schema as a release asset or artifact and pin the version in the client's CI, rather than relying on a PR checkbox.

## 12. Testing the tooling itself

- Scripts that CI relies on (retry parsers, cleanup/deletion logic, policy checkers) are code. Pure functions deserve unit tests, run in the workflow that validates workflows. If the project restricts who may add or run tests, ask before adding test files.
