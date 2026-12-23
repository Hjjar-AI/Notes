# GitHub workflow design

- [2. Understand the execution model](#2-understand-the-execution-model)
- [6. Manual inputs and dispatch](#6-manual-inputs-and-dispatch)
- [7. Triggers, dependencies and concurrency](#7-triggers-dependencies-and-concurrency)
- [14. Permissions and trust boundaries](#14-permissions-and-trust-boundaries)

## Trigger and trust model

Use `workflow_dispatch` while establishing a new project’s baseline. Typed inputs let the maintainer see the requested effect. The kit jobs require `confirm=true`, a repository opt-in, and the live default branch from the event. Manual dispatch requires a workflow file on the default branch. Selecting a ref still affects the exact commit that runs. Keep secret-bearing code and privileged jobs on reviewed source. [GitHub manual workflows](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).

For an established team, consider a separate `pull_request` workflow with read-only permissions for source checks and affordable build checks. Treat PR build code, dependency files, Gradle settings and reports as contributor-controlled data. Supply no signing secrets. Avoid self-hosted runners with persistent state for untrusted work. If using `pull_request_target` to label or comment from trusted code, keep it separate from any nontrusted checkout, build, script or artifact. A later privileged run must bind artifacts to an approved trust boundary and exact source. [GitHub Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use).

| Activity | Trusted input | Token / secret boundary |
| --- | --- | --- |
| Source integrity | Checked-out config and repository files | `contents: read` |
| Build, JVM and lint | Configuration and reviewed build logic | Read-only token with no signing secrets |
| CodeQL upload | Reviewed source and configured production compile tasks | `security-events: write` inside that analysis job |
| Signing | Exact approved build artifact, manifest and expected identity | `actions: read` plus the signing environment’s narrowly scoped secrets |
| Publication extension | Verified signed artifact receipt and explicit publication mode | Separate job with `contents: write` and no keystore |
| Retention preview | Live repository, age and ownership filters | Read-only |
| Optional future cleanup | Fresh identity checks and explicit destructive decision | Dedicated write permission for only the resource being removed |

Store signing secrets in environments restricted to the trusted ref. Confirm whether branch restrictions, required reviewers and protection rules are available on the actual plan. Keep action pins and workflow permissions under review. External actions use full SHAs, including actions inside local composites. A checksum pin on a scanner archive protects that archive, while separate source review determines the trust of the scanner and its configuration. [GitHub deployment environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

## Runner, caches and concurrency

The kit chooses `ubuntu-24.04` to make changes easier to attribute and sets a job time limit. The hosted image still changes underneath that label. Record observed tool versions and missing SDK packages in operational evidence. Confirm x86-64 emulator image availability, KVM access and dependency network needs on the intended runner model. Self-hosted or GHES adoption requires deliberate action, artifact-service, workspace isolation and SDK changes.

Use the project’s wrapper and a compatible JDK. The pinned Gradle action validates wrapper JARs in build jobs and uses `cache-provider: external` so the explicit GitHub archive steps own Gradle User Home caching. The Gradle distribution checksum remains pinned in wrapper properties. [Gradle setup action](https://github.com/gradle/actions/blob/8da46b539cd8fe6ab27ca75128919a18d757604c/docs/setup-gradle.md).

The kit serializes heavy operations in an `android-ci-gradle` workflow group and sets `cancel-in-progress: false`. This protects the running job. GitHub’s default queue for a group can replace a pending run with a newer one. Dispatch deliberately and inspect the actual run state. Where available, GitHub exposes an explicit queued mode with different bounds. Verify compatibility with the project’s GitHub hosting and lint tool before adopting it. Within a device matrix, `max-parallel: 1` bounds parallel resource use and `fail-fast: false` allows other selected APIs to retain evidence after one fails. [Workflow syntax and concurrency](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency).

### Make cache hits useful

| Reuse target | Cache contents and key |
| --- | --- |
| Gradle distribution | `~/.gradle/wrapper/dists`, exact key by runner OS, architecture and the configured Gradle root’s wrapper-properties SHA-256. |
| Downloaded dependencies | `modules-2/files-2.1` and `modules-2/metadata-2.*`, rolling keys by OS, architecture, run, attempt, job and matrix index. The shared prefix restores the newest accessible snapshot. Dedicated Android test compilation can prefer an instrumentation prefix before the shared fallback. |
| Emulator image | Exact SDK package key. A fresh AVD uses the restored image. See [emulator setup](04-emulators-and-evidence.md#cache-images-recreate-devices). |

On a writable wrapper-cache miss, the starter runs the checksum-pinned wrapper with `--version` from the configured Gradle root, then saves the distribution before the build. This uses the existing cache key and lets later jobs restore it even if compilation fails. Parallel cold jobs can compete to save that key. Dependency snapshots still save after successful jobs.

When a dedicated job compiles Android test sources, set `instrumentation-cache: 'true'` on its call to the shared setup action. Successful jobs save under that prefix. Until a dedicated snapshot exists, restore uses the shared prefix. During a migration, a project can insert a known successful instrumentation key between those two restore entries after checking its branch, platform and archive paths. Keep that seed project-specific. Verify the restored key, successful compilation, and the next run’s direct hit. [GitHub restore order](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching#cache-key-matching).

The archive excludes `*.lock` and `gc.properties` during save. Each runner manages those files locally. A cache hit means one archive was restored. Gradle can still fetch missing modules, repository metadata or incompatible metadata for a different Gradle version. The template uses the standard Ubuntu Gradle home. Adapt both cache paths when moving it. [Gradle dependency caching](https://docs.gradle.org/current/userguide/dependency_caching.html#sec:copying-the-dependency-cache).

The **Gradle build cache** reuses outputs from cacheable tasks. Try `--build-cache` on an explicitly selected task or configure `org.gradle.caching=true` in the adopting project. Compare a repeated clean or fresh checkout and check task-level `FROM-CACHE` results. A local Gradle build cache needs its own persistence to survive a fresh runner. For a shared remote build cache, review determinism, permissions, write access and cost first. The **configuration cache** stores the configured task graph and has its own compatibility and evidence workflow. [Gradle build cache](https://docs.gradle.org/current/userguide/build_cache.html) · [Configuration cache](https://docs.gradle.org/current/userguide/configuration_cache.html).

All cache writers require `ANDROID_CI_WRITE_CACHE=true` **and** the live default branch. Other eligible jobs use restore-only. Signing-only jobs skip both Gradle caches. The kit itself dispatches only trusted default-branch jobs; restore-only behavior also matters if a project later adds reviewed branch checks. Restrict cache contents to approved public dependencies, with no credentials, keys or private application data.

GitHub currently includes **10 GB per repository**, shared across workflows. The default limit evicts older entries rather than providing unlimited storage. Configuring more than 10 GB can incur charges; do not increase it implicitly. Rolling dependency snapshots and system images compete for the same space. Monitor usage and eviction before deciding whether each cache saves more time than its restore/upload cost. [Cache limits and billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [Dependency caching reference](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching).

## Build reusable interfaces

Prefer a shared composite for setting up tools. Prefer a reusable workflow when the interface spans jobs, permissions, runners or environment approvals. Define typed arguments, outputs, secrets and failure conditions explicitly. Callers should not have to guess secret names or whether artifacts are uploaded. Keep manual human input choices descriptive enough to use from the web form without custom editor behavior.

Use job outputs for small authenticated-by-run metadata such as an API matrix or artifact ID. Use artifacts for files. Choose artifact names by operation, target, API and run attempt. Bind privileged consumers to the producer’s exact SHA and artifact manifest. Validate that empty output, skipped prerequisites, failure and cancellation produce distinct results. Use same-run `needs` and explicit status predicates. Passing a job result and a file to another step does not prove the content is valid. [Sharing data with artifacts](https://docs.github.com/en/actions/tutorials/store-and-share-data).

## Treat strings as data

Pass Actions expressions through an environment variable, then use shell quoting or argv arrays. Use an allowlist for operation names, task paths, output patterns, and emulator selectors. A workflow input should select reviewed configuration, not become a shell fragment. Avoid putting secrets directly on command lines or enabling shell tracing. Keep a written contract for optional value omission and default selection so web, CLI and IDE dispatch all agree.

## Separate workflow navigation from automation

Numbered workflow names make the Actions pane easier to read. Use `needs` inside a workflow to establish real ordering, or a reviewed cross-workflow promotion contract to link independent runs. Consolidate the default interface before adding schedules, required checks or automatically triggered promotion. Store decisions about those features with the target repository, since new teams may have different budgets and review rules.

## 2. Understand the execution model

| Term | Meaning in this guide |
| --- | --- |
| Workflow | A YAML definition in `.github/workflows/`, with triggers and jobs. |
| Job | An execution unit, usually on its own runner. Files from another job are not automatically present. |
| Step | A shell command or action within a job. |
| Action | Reusable implementation referenced by `uses:`; may be remote or a local composite action. |
| Reusable workflow | Another workflow called through `workflow_call`; useful for sharing whole jobs and their permission boundaries. |
| Matrix | Multiple job instances for selected variants, API levels, languages or platforms. |
| Artifact | Explicitly uploaded output such as an APK, report, recording or receipt. |
| Cache | Reusable build/dependency state intended to accelerate work, not a release archive. |
| Environment | A named deployment/signing context that can hold secrets, variables and protection settings. |
| Release | A GitHub distribution entry with a tag and assets; distinct from an Actions artifact. |

Jobs can run concurrently unless dependencies or concurrency controls constrain them. A later numbered workflow does not wait for earlier numbers. A manual build does not establish that a separately dispatched test workflow passed for the same revision.

Define the question each result answers: source consistency, compilation, selected test behavior, package inspection, device startup, visual review, signer continuity or successful publication. A green result in one category must not stand in for evidence in another.

## 6. Manual inputs and dispatch

Use typed inputs and explain exact tokens, meanings and defaults. Numeric inputs still need application-level range/integer validation. Choice prose is documentation; the YAML `options` list is the allowed-value contract.

```yaml
on:
  workflow_dispatch:
    inputs:
      confirm:
        description: 'Options: false = skip; true = authorize the selected build. Default: false.'
        type: boolean
        default: false
      operation:
        description: 'Options: compile = production compilation; package = create a debug APK. Default: compile.'
        type: choice
        options: [compile, package]
        default: compile
```

For booleans, use `inputs.confirm` as a boolean. A string such as `'false'` is not the same thing as boolean `false` in an expression; avoid relying on string truthiness. Validate any environment-variable representation explicitly. See the [workflow input syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onworkflow_dispatchinputs).

For free text, document format, blank handling and whether it is required. Never use a free-text shell command input when a small allowlisted operation will do. Pass inputs through quoted environment variables, then validate them in the helper; do not interpolate untrusted text directly into a generated shell body.

To dispatch manually, the workflow definition must be available on the default branch. Select the intended ref and review every meaningful input. The Actions tab, CLI and supported editor interface are alternatives. See [manual dispatch instructions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow).

The companion VS Code guide explains why an editor may display descriptions/pickers differently. Completing its Run workflow prompts can dispatch immediately; an input demonstration should be cancelled before completion when no real dispatch is intended.

## 7. Triggers, dependencies and concurrency

### Choose triggers by trust and cost

| Trigger | Good initial use | Design concern |
| --- | --- | --- |
| `workflow_dispatch` | Explicit maintenance, builds, device checks, signing, release | Defaults and effects must be clear. |
| `pull_request` | Safe bounded checks for proposed changes | Untrusted source must not gain signing secrets or privileged writes. |
| `push` | Selected branch verification or a carefully designed release event | Avoid duplicate runs and accidental packaging/version increments. |
| `schedule` | Mature advisory checks or reviewed retention maintenance | No manual inputs; give it explicit independent policy defaults. |
| `workflow_call` | Reuse a trusted job graph | Declare input/secret/permission contracts. |
| `workflow_run` / `pull_request_target` | Specialized privileged orchestration | Do not turn untrusted source/artifacts into a trusted signing/deployment job. |

Required PR status checks must match the actual trigger/filter policy; a manual-only check is not automatically produced for every PR. Be careful when changing stable job names or path filters used by branch protection. [GitHub's trigger guide](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow) explains event/filter behavior.

### Express the job graph

```mermaid
flowchart LR
  S[Source checks] --> B[Build intended artifact]
  B --> I[Inspect packaged output]
  I --> E[Optional owned-emulator selection]
  I --> K[Protected signing job]
  K --> P[Explicit publication mode]
```

This is a recommended dependency model, not a claim that separate YAML files automatically form a chain. Use `needs`, a reusable workflow, or explicit provenance-aware artifact transfer. Require a same-revision evidence policy if separate manual runs are used for a release candidate.

If a second independent selection should run after a failed first selection, encode that deliberately with the appropriate status condition, while still honoring cancellation. Never use an unconditional cleanup/summary step to label an unexecuted functional selection passed.

### Control contention without overpromising a queue

Use `cancel-in-progress: true` for replaceable PR checks when cancellation is safe. Use non-cancelling groups for signing, reservation, publication and destructive maintenance. Share a group across workflows only when they really share a resource. Do not acquire the same group at both a parent workflow and one of its dependent jobs in a way that can make them wait on one another.

By default, a concurrency group has one pending slot; a newer pending run can replace it even when the running run is not cancelled. GitHub currently documents `queue: max` for a larger bounded pending queue; it cannot be combined with `cancel-in-progress: true`. Validate support in the service and your workflow validator before adopting it. Dispatching one maintenance operation at a time is a simple alternative. [Concurrency reference](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency).

## 14. Permissions and trust boundaries

Suggested permission starting points; confirm the actual endpoint/action requirements:

| Job | Typical permission scope |
| --- | --- |
| Source, lint, compilation and ordinary build | `contents: read` |
| Download protected/another run's artifacts | Applicable `actions: read` plus matching repository/token access; verify the downloader's requirements |
| Code-scanning result upload | `security-events: write` on that analysis job |
| GitHub Release creation | `contents: write` only on the publisher |
| Completed-run deletion | `actions: write` only on the cleanup job |
| Owned Release/tag deletion | `contents: write` only on that cleanup job |
| OIDC/attestation or other optional integration | Additional permissions only when the integration is deliberately configured |

Set read-only workflow defaults and grant exceptions at the narrowest useful job boundary. Disabling persisted checkout credentials reduces one persistence path; it does not remove every action's access to the workflow token. [GITHUB_TOKEN guidance](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token) explains token availability and permission configuration.

Pin external actions to reviewed full commit SHAs, and verify the repository/commit rather than trusting a comment with a version label. Maintain those pins through reviewed proposals. Pin downloaded executables with verified digests; action pins alone do not cover arbitrary `curl | sh` or unpinned package installation.

Untrusted PR code, build scripts and artifacts must not gain production secrets or write-capable publication simply by passing a preceding job. Treat `pull_request_target` and `workflow_run` privilege boundaries carefully. Pass untrusted data through an environment variable or structured argument and quote it in shell; avoid injecting expressions directly into shell source. [GitHub secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use) covers these boundaries.

Environment names are not themselves protections. Verify actual branch rules/reviewers and which roles can alter workflows, secrets and settings. CODEOWNERS can request review, but required enforcement needs the matching server-side rule. Do not add a personal access token when the scoped workflow token already serves the intended operation.
