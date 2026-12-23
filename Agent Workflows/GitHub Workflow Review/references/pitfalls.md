# Pitfalls that make plausible advice wrong

Read before advising on concurrency, required checks, caches, CODEOWNERS, tag rules, schedules or hooks. Each entry says what goes wrong and what to say instead. Behaviors here match GitHub's documented behavior as far as known; confirm anything you present as a hard limit.

## Concurrency

- **One running plus one pending per group.** With `cancel-in-progress: false`, a newer pending run replaces an older pending run in the same group. Dispatching three workflows that share a group can silently drop the middle one. Advise separate groups unless a shared resource justifies serialization.
- **Cancelling the wrong runs.** `cancel-in-progress: true` suits PR checks; it can interrupt a release or deploy. Use an expression such as `${{ github.event_name == 'pull_request' }}`.

## Required checks and path filters

- A required status check that is skipped by `paths`/`paths-ignore` (or by a job-level `if`) stays "Pending" and blocks merging. Make a small always-running gate job the required check, or avoid filtering workflows that are required.
- Required checks refer to job names, so renaming a job or adding a matrix changes the check name and can silently unrequire it.

## Caches

- **Immutable keys.** A cache entry cannot be overwritten. A per-run key therefore creates a new entry every run; a hash-only key is saved once and never updated until the hash changes.
- **Partial snapshot hides later needs.** If several operations share one hash-only key, the first saved snapshot wins; operations needing more dependencies re-download every time. Scope the key per operation, or accept accumulating snapshots deliberately.
- **Failed jobs do not save.** The post-step save runs only when the job succeeded (unless a separate save step is used with `if: always()`, which risks saving partial state).
- **A build-tool cache directory outside the cached paths is not a CI cache,** even when the tool's cache setting is on.
- **PR-branch caches** are readable only by that branch (plus the ones created in the base/default branch for it), so saving from every PR fills the quota with entries nobody else reuses.
- Quotas and eviction (default size, seven-day expiry) change; check current docs.

## CODEOWNERS and reviews

- CODEOWNERS only requests review. Enforcement needs a ruleset or branch protection with "require review from code owners".
- **Solo maintainer lock-out.** Authors cannot approve their own PR. Requiring code-owner review with one owner blocks every PR. Use "require a PR" with zero approvals, or add the owner as a bypass actor.
- A CODEOWNERS entry for a team needs the team to have write access.

## Tags and rulesets

- A tag ruleset that blocks deletion or updates for `*` breaks cleanup workflows that delete tags (for example nightly or debug tags). Scope protection to release tag patterns only.
- Immutable releases cannot be edited or have assets replaced after publishing; set up draft-then-publish flows with that in mind.

## Schedules and dispatch

- Scheduled workflows in public repos are disabled after about 60 days without repository activity; warn users who rely on them.
- `workflow_dispatch` workflows appear in the Actions UI only when the file exists on the default branch, but they can be dispatched on other refs from the CLI or API unless a job-level guard blocks them.
- Schedules run only on the default branch, in UTC, and may be delayed under load.

## Security traps

- `pull_request_target` runs with the base repository's secrets and token. Checking out PR code in it and running scripts is a classic compromise path.
- Forked PRs get a read-only token and no secrets by default; do not design checks that need secrets on fork PRs.
- Interpolating `${{ github.event.* }}` or `${{ github.head_ref }}` directly into a `run:` script allows injection. Use an `env:` variable.
- Pinning by SHA without a version comment makes Dependabot updates unreadable.

## Hooks and files

- A hook file without the executable bit is skipped silently on Linux/macOS.
- Repo-tracked hooks run only if `core.hooksPath` points at them (or an installer sets them up).
- A pre-push hook that scans the working tree does not inspect the commits being pushed.
- Case-only filename differences are fine on Linux and break on Windows and macOS default filesystems. Rename with a two-step `git mv` through a temporary name.
- `.gitignore` does not untrack files already committed; use `git rm --cached` and consider history rewriting for leaked secrets (rotate the secret first).

## Dependabot

- Bare version strings that are not dependency coordinates (for example a compiler-plugin version literal) are not updated; a coupled dependency may get bumped alone and break the build.
- `ignore` entries match dependency names, which vary by ecosystem; check the first proposals and adjust.
- Grouping combines updates into one PR; a group containing a breaking major bump blocks the safe ones. Group by risk.

## Reviewer behavior

- Do not state plan entitlements from memory as fact. Free-tier details, rulesets on public repos, and attestation availability shift; look them up or hedge.
- Do not assume the user's OS or editor from hints in docs; use what they say.
- Do not recommend removing a deliberate safeguard (for example fresh-boot emulators, serialized runs for a rate-limited registry) without addressing its reason.
