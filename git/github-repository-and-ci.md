# GitHub repository controls and CI provenance

## Put each control where it takes effect

| Control | What to review |
| --- | --- |
| `.gitignore` and `.gitattributes` | Which local files should stay out of commits, which line endings clients should use, and which formats need binary handling. Diagnose both with the [repository hygiene guide](repository-hygiene.md#find-out-which-rule-applies). |
| `.github/CODEOWNERS` and contribution templates | Who should review sensitive paths and what a contributor needs to record. Decide separately whether an active rule requires owner approval. |
| Branch and tag rulesets | Which refs may be created, updated, or deleted and by whom. Keep desired settings available for review and verify applied rules through GitHub when authorized. |
| Workflow and signing controls | Which refs can run privileged jobs, which jobs need write permissions or secrets, and which actions use reviewed full commit SHAs. Inspect local composite actions and the scripts they invoke. |

### Aqaqeer's choices

The checked-in branch ruleset protects the default branch from force pushes and deletion. The tag ruleset protects reservation and production tags from updates and deletion. Aqaqeer documented applying both on 15 November 2026 with direct pushes and tag creation allowed. The shared version registry relies on retaining consumed reservation tags, including after failed builds or cleanup. Treat the GitHub settings record as dated evidence. Check live settings before changing or relying on enforcement for an operation. [Branch policy](../../IT%20Projects/Aqaqeer/.github/repository-settings/default-branch.json) · [Tag policy](../../IT%20Projects/Aqaqeer/.github/repository-settings/production-tags.json) · [Recorded settings review](../../IT%20Projects/Aqaqeer/docs/evidence/repository-review-20261114.md)

## Review a workflow change across its dependencies

1. Open the workflow YAML and identify the trigger, input types and defaults, job guards, permissions, and target refs. Review the jobs selected by the intended inputs and carry explicit `false` for default-on checks you intend to omit.
2. Follow each changed step into its local action or helper. Check the available permissions, secret access, and runner or device ownership where the step acts.
3. Trace each output or artifact to its consumer. Review the names, version source, exact run identity, visibility, and retention. Keep signing or publication permissions scoped to the jobs that need them.
4. Update the usage guide when input values, defaults, guards, or output contracts change. Record source review, compilation, runtime results, and human acceptance individually. The [Android kit operating guides](github-actions/android-kit/README.md#guides) provide the detailed workflow patterns.

A source-only check can verify paths, local links, and repository policies before a build. Find out whether it reads the working tree, staged files, or the committed checkout. Aqaqeer’s source-only checker includes eligible untracked files and reads current file contents, so review the staged diff separately. [Aqaqeer repository check](../../IT%20Projects/Aqaqeer/docs/build.md#setup-and-commands)

## Bind a run or artifact to its source

Record the repository, workflow, selected ref, expected full commit SHA, dispatch time in UTC, and exact submitted inputs. After dispatch, retain the actual run ID, attempt, and source SHA. If the run cannot be found immediately, reconcile recent matching runs before dispatching again. For an artifact, retain its public checksum and, where applicable, its package, version, and signing certificate fingerprint. For local builds with uncommitted input, retain a reviewed description of that input with the receipt. [Reusable Android CI receipt](github-actions/android-kit/snippets/DISPATCH-RECEIPT.md)

If a branch advanced since the run, compare the run's commit with the candidate commit and inspect the relevant changes.

```sh
run_sha=REPLACE_WITH_FULL_RUN_SHA
candidate_sha=REPLACE_WITH_FULL_CANDIDATE_SHA
review_path=path/to/relevant/file
release_tag=v1.2.3

git diff --name-status "$run_sha" "$candidate_sha"
git diff "$run_sha" "$candidate_sha" -- "$review_path"
git rev-parse "${release_tag}^{commit}"
```

Set these variables for the actual run and candidate. The tag command resolves a locally available lightweight or annotated tag to its commit. Check which tag and source the publication receipt identifies. A stale local tag listing only describes refs available in that checkout. Check live refs through an authorized remote read if a release decision depends on the current registry.

For a targeted retry, preserve original failures and carry forward valid passes only when their source, environment, and inputs still support the claim. Check whether a shared workflow input reruns passing jobs too. Determine whether a retry reuses the same artifact or consumes a new version reservation. Keep evidence before its workflow retention expires, and keep public receipts free of secrets. [Verification and recovery guide](../verification-and-recovery/verification-test-scope-evidence-and-recovery.md#preserve-evidence-and-resume-selectively) · [Android signing and retention guide](github-actions/android-kit/guides/05-signing-release-and-retention.md)

### Aqaqeer's release and recovery evidence

The validation record ties the published `0.0.13` APK to source `436022e` and workflow run `46239334828`. That record lists package and signer checks and links the release. The plan tracks startup, representative app behavior, and in-place update acceptance separately. Use the recorded source when reviewing that APK, even after documentation commits advance the branch. [Signing and release procedure](../../IT%20Projects/Aqaqeer/docs/release.md) · [Release validation](../../IT%20Projects/Aqaqeer/docs/validation.md#private-release-preparation) · [Remaining signed APK acceptance](../../IT%20Projects/Aqaqeer/docs/plan.md#rel1--signed-apk-acceptance--p1)

The project adds workflow 16 for recovery boundaries and resource checks. Its selectors and helpers are project-specific. When adopting the pattern elsewhere, use synthetic fixtures, show that the intended fault was reached, verify recovered state, and record individual outcomes. The Android starter provides the [fault precondition pattern](github-actions/android-kit/guides/04-emulators-and-evidence.md#prove-the-injected-boundary). [Aqaqeer workflow 16](../../IT%20Projects/Aqaqeer/.github/workflows/recovery.yml) · [Recovery workflow reference](../../IT%20Projects/Aqaqeer/docs/build.md#hosted-recovery-boundaries)

## Pull requests

From a feature branch with reviewed commits:

```bash
git push -u origin HEAD
gh pr create --base main --title "Describe the outcome" --body-file pr-description.md
```

Keep the description file outside tracked source unless it belongs in the project. Describe the problem, resulting behavior, key decisions, checks actually performed, and limits. Include screenshots when they help review a UI change. Link related issues and cross-repository prerequisites.

Inspect a PR:

```bash
gh pr status
gh pr view PR_NUMBER
gh pr diff PR_NUMBER
gh pr checks PR_NUMBER
```

Review the complete diff and relevant checks before approving another contributor's PR. Request concrete changes when necessary. Merging publishes changes to the base branch; choose the repository's [merge policy](branches-and-conflicts.md#pull-request-merge-choices) and verify the intended PR before using `gh pr merge`.

After merge, update your clean local base branch and create the next feature branch from it. Check squash-merge ancestry before deleting local feature branches.

## Repository conventions

Use issues for tasks and bug reports, Discussions for longer conversations where enabled, and Projects for planning. Common template locations:

```text
.github/pull_request_template.md
.github/ISSUE_TEMPLATE/bug.yml
.github/CODEOWNERS
```

Example CODEOWNERS patterns, with actual eligible accounts or teams substituted:

```text
/frontend/ @FRONTEND_OWNER
/backend/  @BACKEND_OWNER
*.md       @DOCS_OWNER
```

CODEOWNERS requests reviews; branch rules must separately require owner approval if that is intended. Configure rulesets/protection and required checks for the actual project. See [administration](#put-each-control-where-it-takes-effect).

## Inspect CI

```bash
gh run list --branch feat/short-description
gh run view RUN_ID
gh run view RUN_ID --log-failed
gh run watch RUN_ID
```

Use the failed job's logs to diagnose it. Fix reproducible failures in the PR; rerunning is appropriate for a transient failure. Local success does not prove hosted CI passed. Workflow logs and uploaded artifacts can expose sensitive data; handle them as part of an incident review.

Choose verification commands and runtime versions from the project's own documentation. Do not install a generic workflow that assumes nonexistent scripts or triggers unauthorized builds. In monorepos, path filters can limit work to affected components, but shared files and required-check behavior need deliberate handling.

## Tags and releases

If the project follows Semantic Versioning, `MAJOR.MINOR.PATCH` means breaking change, compatible feature, and compatible fix, respectively, relative to its declared public API. A pre-release can use `1.0.0-rc.1`. Follow the project's own version policy; these examples do not request a version change.

For an approved release, tag the exact reviewed commit:

```bash
git tag -a v1.2.3 REVIEWED_COMMIT -m "Release v1.2.3"
git show v1.2.3
git push origin refs/tags/v1.2.3:refs/tags/v1.2.3
```

An annotated tag has metadata and a message; a lightweight tag is a simple ref. Pushing commits does not generally publish every tag. Push the intended tag explicitly rather than all local tags. Do not move or reuse a published release tag without an exceptional coordinated reason.

A GitHub Release adds release notes and optional assets to a tag. When authorized to publish it:

```bash
gh release create v1.2.3 --verify-tag --notes-file release-notes.md
```

Review repository, tag, audience, and assets first. Keep generated binaries in a release/artifact channel rather than ordinary source history. Record source commit, validation, relevant toolchain, checksums, and signing identity for distributed assets. A source merge or release entry alone does not prove deployment or runtime correctness.

## References

[GitHub CLI PR creation](https://cli.github.com/manual/gh_pr_create), [release creation](https://cli.github.com/manual/gh_release_create), [CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners), [Semantic Versioning](https://semver.org/).

## Inspect administration and ownership

Use repository roles and organization teams to grant the access needed. In an authorized checkout, `gh repo view`, `gh pr status`, and `gh run list` help inspect context. Review plan and repository visibility before relying on a security feature. Review actual bypass permissions and required checks in the active rules. Publishing actions such as `gh pr merge`, `gh repo create`, and `gh release create` follow the project's approved process.

[Git and GitHub guide index](README.md)
