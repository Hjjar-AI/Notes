# GitHub Actions: builds, artifacts and releases

Prepared 15 November 2026. Project-independent guidance extracted from reviewed build/operations documentation. Example workflows and commands were not executed. Check the selected actions, host support and repository policy before adopting them.

## Understand what runs where

| Term | Meaning |
| --- | --- |
| Workflow | YAML under `.github/workflows/` describing an automation |
| Event | Trigger such as manual dispatch, push or pull request |
| Run | One invocation of a workflow |
| Job | Ordered steps assigned to a runner |
| Runner | The execution machine; hosted jobs do not inherit your local tools/files |
| Action | Reusable executable automation selected with `uses` |
| Artifact | A run's retained files, subject to retention and access controls |
| Cache | Reusable dependency/tool state; it is not a release archive |
| Release | A publication page and assets associated with a tag; separate from run artifacts |

Workflow names and numeric labels do not order jobs or workflows. Use explicit `needs` dependencies, artifact transfers and the appropriate trigger design. Each `run` step starts a new shell; separate hosted jobs should be treated as separate machines.

## Establish the project's real build contract

Read its wrapper, scripts, lockfiles, required runtimes, variants and output layout before writing YAML. Identify packaging side effects: version reservation, signing, Desktop copies, generated metadata and publication. Use the supported entry point rather than bypassing it with a global tool.

Choose an explicit compatible runner/runtime combination. Select the hosted release from GitHub’s supported labels independently of your workstation version. Hosted images continue to receive package updates. A JDK running a build can differ from the bytecode target. For self-hosted runners, take ownership of updates, persistent state and isolation before running contributor code. [Hosted runner images](https://github.com/actions/runner-images) · [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners)

For a monorepo, identify each module's working directory, shared inputs and output paths before configuring triggers or caches. For example, start with the manifest and lockfile for a Node app, `pyproject.toml` for a Python package, the wrapper and module definitions for Java or Android, or compiler and platform requirements for a native project.

## Read and validate workflow YAML

Place each workflow directly under `.github/workflows/` with a `.yml` or `.yaml` extension. Use spaces for indentation, `-` for list entries, and `|` for a multiline shell command. Quote string versions such as `'21'`. Values supplied under `with` must match the selected action's documented inputs.

| Key | What it controls |
| --- | --- |
| `on` | Events and their filters or inputs |
| `permissions` | Access requested for the job's automatic token |
| `jobs` and `runs-on` | Job definitions and their runner selection |
| `steps` | Ordered commands and actions inside a job |
| `uses`, `with`, `run`, and `env` | Reusable action or workflow, its inputs, shell commands, and process environment |

Use an Actions-aware validator and a loader that preserves `on` as a mapping key and rejects duplicate keys. YAML syntax, workflow semantics, and actual execution each require their own check. [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

When designing automatic checks, `pull_request.branches` filters the target branch. Combine branch and path filters deliberately and include shared inputs such as wrapper scripts and lockfiles. A workflow skipped by a filter can leave a required check pending. Treat scheduled runs as approximate and choose their behavior independently from manual-input defaults. [Workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

Review an external action's behavior, inputs, runner requirements and permissions. Resolve its release to the full commit SHA in the official action repository. Keep the human-readable release in a comment if useful. On checkout, `persist-credentials: false` avoids leaving checkout's authentication configured for later Git commands. Review every action and script that runs in a privileged job. [Secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)

## A small manual workflow

Save this example as `.github/workflows/manual-report.yml` to create and retain a text report. Review the pinned action revisions and runner compatibility before enabling it in a repository.

```yaml
name: Manual report

on:
  workflow_dispatch:
    inputs:
      label:
        description: "Report label; plain text. Default: preview."
        type: string
        required: true
        default: preview

permissions:
  contents: read

jobs:
  report:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          persist-credentials: false
      - name: Write report
        shell: bash
        env:
          REPORT_LABEL: ${{ inputs.label }}
        run: |
          set -euo pipefail
          mkdir -p output
          printf '%s\n' "$REPORT_LABEL" > output/report.txt
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9
        with:
          name: manual-report-${{ github.run_id }}-${{ github.run_attempt }}
          path: output/report.txt
          if-no-files-found: error
          retention-days: 1
```

Before the first run, check the repository or organization’s Actions policy, allowed actions, token defaults, and runner access. After the file reaches the default branch, open **Actions → Manual report → Run workflow**, choose the intended ref and label, and inspect the job and its downloadable report. Use the corresponding [CLI commands](#operate-and-maintain) if you prefer a terminal.

Set `working-directory` on command steps when the build lives in a subdirectory. Review each action’s own path inputs independently. Enable pipeline failure propagation for commands that write logs through `tee`.

Pass input data through `env` and quote it. Do not interpolate untrusted titles, branch names or arbitrary input directly into shell code, and do not use `eval` to interpret it. When selecting build tasks, use an explicit allowlist.

## Inputs and configuration

| Channel | Intended use |
| --- | --- |
| `inputs` | Typed manual/reusable-workflow choices |
| `env` | Values passed to a workflow/job/step process |
| `vars` | Non-secret repository/environment configuration |
| `secrets` | Credentials exposed only to their intended consumer |
| Step/job outputs | Small metadata passed explicitly between steps/jobs |
| Artifacts | Files transferred between jobs or retained for download |

For choice/boolean descriptions, list every exact token and its meaning: `Options: false = skip reports; true = create reports. Default: false.` Describe ranges, formats and blank behavior for text/numbers. Typed YAML determines the choices; prose explains them. Editor clients can render inputs differently; see the [VS Code guide](../../VS%20Code%20GitHub%20Actions%20-%20Hints%20and%20Pickers.md).

A shell `export` applies to the current step. Write `NAME=value` to `$GITHUB_ENV` for later steps in the same job. Write an executable-directory path to `$GITHUB_PATH` for later steps, and Markdown to `$GITHUB_STEP_SUMMARY` for an operator-facing summary. Keep credentials out of outputs and caches. [Workflow commands](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands)

## Pass a value between jobs

The producing step writes a small value to `$GITHUB_OUTPUT`. The job maps that step output to a job output, and the consumer reads it through `needs`. Add this fragment under a workflow with an appropriate trigger.

```yaml
jobs:
  identify:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    outputs:
      label: ${{ steps.metadata.outputs.label }}
    steps:
      - id: metadata
        run: printf '%s\n' 'label=manual-preview' >> "$GITHUB_OUTPUT"
  report:
    needs: identify
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - env:
          BUILD_LABEL: ${{ needs.identify.outputs.label }}
        run: printf '%s\n' "$BUILD_LABEL"
```

Use an artifact for files. Give it a unique name for each producer in a matrix, explicitly select it on download, and audit the upload path for incidental or hidden files. Include the relevant variant or environment in the name. [Job outputs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/pass-job-outputs) · [Workflow artifacts](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts)

## Choose how to reuse workflow code

| Use | Where to put it |
| --- | --- |
| A command used by developers and CI | A repository script called with `run` |
| Repeated steps inside several jobs | A composite action, called from a step |
| A shared job or job graph | A reusable workflow, called from a job |
| A starting point that adopters customize | A workflow template |

For a composite action, save the following as `.github/actions/write-label/action.yml`. The caller first checks out the intended source, then uses the action as a step.

```yaml
name: Write label
description: Write a caller-provided report label
inputs:
  label:
    description: Plain-text label
    required: true
runs:
  using: composite
  steps:
    - shell: bash
      env:
        LABEL: ${{ inputs.label }}
      run: |
        mkdir -p output
        printf '%s\n' "$LABEL" > output/label.txt
```

```yaml
- uses: ./.github/actions/write-label
  with:
    label: preview
```

To share the whole job, save a separate definition as `.github/workflows/reusable-report.yml` and call it from the caller's `jobs` map. The example uses the same-repository action above.

```yaml
name: Reusable report
on:
  workflow_call:
    inputs:
      label:
        type: string
        required: true
      artifact_name:
        type: string
        required: true
permissions:
  contents: read
jobs:
  report:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          persist-credentials: false
      - uses: ./.github/actions/write-label
        with:
          label: ${{ inputs.label }}
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9
        with:
          name: ${{ inputs.artifact_name }}-${{ github.run_attempt }}
          path: output/label.txt
          if-no-files-found: error
          retention-days: 1
```

```yaml
jobs:
  report:
    uses: ./.github/workflows/reusable-report.yml
    with:
      label: preview
      artifact_name: preview-label
```

Pass a distinct artifact name for each call in a run. A same-repository workflow call follows the caller's commit. Pin external calls to reviewed commits. A called workflow runs within the caller's token permission ceiling. Pass only named secrets the callee needs and review environment-secret behavior for deployed jobs. [Composite actions](https://docs.github.com/en/actions/tutorials/create-actions/create-a-composite-action) · [Reusable workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)

## Bound the job graph

Use `needs` for execution dependencies. Ordinary steps run after success. Use `failure()` for failure-specific diagnostics or `${{ !cancelled() }}` for a bounded follow-up that should run after success or failure. Keep deliverable uploads gated on successful production and verify the expected file exists.

A matrix expands one job to a set of combinations. Two platforms and three runtimes create six jobs before exclusions. Use `include` and `exclude` to shape the coverage, `max-parallel` to limit simultaneous jobs, and `fail-fast: false` when independent cases should continue after one fails. Include the matrix identity in artifact names. [Matrix jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations)

Review what happens when a new run enters the same concurrency group. Cancel superseded previews only where interruption is safe. Keep a recoverable procedure for operations that modify external state. [Workflow concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)

## Separate verification, building and publication

A practical release pipeline is:

```mermaid
flowchart LR
    C[Source and configuration checks] --> B[Build without signing secrets]
    B --> U[Retain exact unsigned output and metadata]
    U --> S[Trusted signing job]
    S --> V[Verify signer, package, version and checksums]
    V --> P[Publish reviewed artifacts]
```

The exact jobs depend on the project. Keep ordinary compilation free of permanent credentials. A trusted signing job must verify the origin of consumed artifacts; signing bytes from an untrusted contributor run would cross that security boundary. A green build does not establish successful signing, publication, installation or data-preserving updates.

Keep code and artifacts from untrusted pull requests outside jobs with write permissions or signing secrets. If a cloud deployment uses OpenID Connect, scope both the workflow’s token permissions and the provider’s trust policy to the intended repository/ref/environment. [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect)

Use a narrowly scoped signing/deployment environment. Its branch/tag rules must match the repository's intended trusted refs, including after branch renames. Reviewer gates are a deliberate team policy. Keep ordinary tokens read-only and grant write permissions only to jobs needing a specific mutation. A human CLI token and a workflow's temporary `GITHUB_TOKEN` are different credentials.

## Caches, artifacts and version identity

Cache compatible dependencies with keys covering the relevant toolchain and build inputs. A cache hit can still require missing dependencies or SDK packages; a cache miss is not proof of a defect. Do not create parallel cache homes to hide permission errors, cache signing material, or rely on a cache as the only copy of a release.

Transfer exact build artifacts with source/run/attempt identity, checksums and matching metadata. Avoid broad workspace uploads. A file's presence is not evidence it came from the current build. Align artifact retention with the intended retry window; release assets have a different lifecycle from run artifacts.

Keep these identifiers separate: source commit, workflow run/attempt, application version code/name, reservation tag, publication tag, certificate fingerprint and artifact checksum. If packaging reserves a code, retain consumed reservations after failure instead of recycling them. Coordination across machines needs an explicit policy; workflow concurrency alone is not a durable release registry.

## Failure, retry and cleanup

| Failure stage | Appropriate response |
| --- | --- |
| Trigger/policy/tool setup | Diagnose that prerequisite; do not assume an app bug |
| Compilation/packaging | Fix the cause and follow the project's version-reservation rules |
| Signing | Inspect names, access and expected identity without printing secrets |
| Publishing after a successful build | Reuse the exact verified artifact only if the workflow supports that retry |
| Artifact expired | Rebuild intentionally; do not substitute a similarly named old binary |
| Cancellation or uncertain remote write | Inspect remote identity/result before repeating mutation |

Timeouts, `needs`, conditions and concurrency are operational decisions. Avoid blanket `continue-on-error` or `|| true` that makes failures look successful. Preserve failure diagnostics with explicit conditions; avoid long cancellation-blocking cleanup. A concurrency group is not an assumed FIFO queue or a transaction spanning external services.

Temporary-file cleanup can be interrupted by runner loss. Use isolated storage, exclude secrets from artifacts/caches and remove only owned resources. Preview destructive release/run cleanup and recheck target ownership before deletion. Keep durable publication assets, release records and signing backups separate from short-lived job diagnostics.

## Operate and maintain

Make a manual workflow available on the repository's actual default branch, then choose only a ref its guards permit. Before dispatch, check scope, inputs, target environment and side effects. Completing an editor's prompts can start execution immediately.

For the manual example, authenticate GitHub CLI to the intended repository and substitute its default branch if needed. The first command dispatches the workflow. Substitute the confirmed run ID in the view and download commands.

```sh
gh workflow run manual-report.yml --ref main -f label=preview
gh run list --workflow manual-report.yml
gh run view 123456789 --log-failed
gh run download 123456789 --dir ./downloaded-artifacts
```

A GitHub rerun uses the original source SHA and ref. Use a new dispatch for a workflow or source fix, after checking its side effects. [Rerunning workflows](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) · [GitHub CLI workflow dispatch](https://cli.github.com/manual/gh_workflow_run)

Inspect the first failing step. Preserve original failures, successful earlier phases and unexecuted cases. If you enable debug logging for an investigation, review its output for sensitive material before sharing it. [Debug logging](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging)

| Symptom | First check |
| --- | --- |
| Run button missing or job never starts | Default-branch workflow, dispatch trigger, repository policy, runner availability and account limits |
| Wrapper or SDK package missing | The tracked executable mode, correct working directory and exact installed package ID |
| Build succeeds but the artifact is absent | Actual producer path, variant name, upload condition and storage or retention error |
| Downstream job cannot see a file | Expected artifact transfer and the producing job's result |
| Required check remains pending | Branch/path filters and the check name configured in the ruleset |
| APK cannot update an installation | Package, signer, and version identities. Preserve the existing installation data. |

Review action pins, compatible runtimes, dependency proposals and account usage. Check runner minutes, artifact storage and cache storage separately. Inspect the account’s current policy and availability before relying on a budget limit. Determine whether a budget sends alerts or also stops usage. Preserve necessary downloads before artifact expiry or run deletion. [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [Budgets and alerts](https://docs.github.com/en/billing/concepts/budgets-and-alerts)

Related: [signing keys](../../android/signing-and-release/android-signing-keys-and-github-secrets.md), [toolchains](../../android/build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md), [verification evidence](../../verification-and-recovery/verification-test-scope-evidence-and-recovery.md).

## Practices from multi-platform and Android projects

**Validate the workflows themselves.** A small read-only job can download a checksum-verified `actionlint`, parse the YAML for duplicate keys, check that external actions use full commit SHAs and syntax-check embedded scripts without running them.

**Concurrency.** Cancel superseded automatic runs within the same workflow, event and branch. Give scheduled and manual runs unique groups so nothing replaces them. Leave release jobs serialized and uncancelled.

**Two repositories.** To check compatibility, pass an exact commit SHA for the other side. A pinned reusable workflow definition and the source SHAs passed into it are separate things: choosing newer source does not update the definition.

**Dependency audits.** Run them on manifest changes and on a schedule, keep reports even when the job fails, never auto-fix, and treat an advisory-service error as a failure, not a clean scan.

**Summaries and caches.** Record the checked-out commit at once, and write an `always()` summary with revisions, step results and artifact IDs. Cache downloads only, not installed environments or audit results.

**Android specifics.**

- Save Gradle and emulator-image caches only from successful default-branch runs. Cache each API level separately.
- Retry only a confirmed temporary dependency failure, such as HTTP 429 from the repository (at most 3 attempts, waiting 120 then 240 seconds) or a plugin that could not be resolved before any task ran (once, after 30 seconds). Never retry compiler or assertion failures, and reuse the reserved version code.
- Key the Gradle wrapper cache exactly; let the dependency cache restore from a rolling prefix.
- Expose signing secrets only to the final signing job.
- Pass a numeric `0` input through as a string so a falsy-value fallback cannot replace it.
- If one emulator API level fails, still run the others and report each separately.
- Package an unsigned APK first, then sign that exact payload in an isolated job.
- Reserve a version code with a tag bound to the commit only after the required checks on that commit have passed. A later failure consumes the code.
- Give debug previews their own application ID, label and storage, and use them only with disposable data.
- Lint baselines: generate them in a job, review the XML diff and commit it by hand. Fix new warnings instead of adding them to the baseline.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Keep evidence, then clean up

Download evidence before artifacts expire or runs are deleted:

```bash
run=RUN_ID
dir=$(mktemp -d "actions-$run-XXXXXX")
gh api "repos/OWNER/REPO/actions/runs/$run" > "$dir/run.json"
gh run download "$run" --repo OWNER/REPO --dir "$dir/artifacts"
gh api "repos/OWNER/REPO/actions/runs/$run/logs" > "$dir/logs.zip"
```

Check every exit status, compare the downloaded folders with the run's artifact list and keep the files private.

For cleanup workflows:

- Default to a preview. A preview does not approve a later deletion run.
- Recheck each candidate just before deleting, and report an uncertain result without repeating the request.
- Deleting a run also deletes its logs and artifacts.
- Delete only debug releases that carry your own ownership marker, keep the newest few and never touch production, draft or foreign releases.

An opt-in `pre-push` hook (`git config --local core.hooksPath .githooks`) can reject private files in outgoing commits before they leave the machine. It complements review and secret scanning; it does not replace them.

*From project documents supplied on 23 December 2026; not re-tested here.*

## Staying within free limits

One public repository used manual dispatch, standard runners, bounded timeouts, one-day artifact retention and a single scheduled job that deletes runs older than seven days. Release assets are retained separately. Storage quota can block an upload while logs still appear, so download what you need quickly. Alerts do not stop spending: if a payment method exists, set a budget that stops usage. Check current GitHub billing terms before relying on any of this.

*From Aqaqeer documents supplied on 23 December 2026; not re-tested here.*
