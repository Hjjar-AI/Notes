# GitHub Actions cheat sheet

Short syntax reference. For design, artifacts and release handoff see [GitHub Actions builds, artifacts, and releases](GitHub%20Actions%20-%20Builds,%20Artifacts%20and%20Releases.md). For auditing see [GitHub workflow review](../../Agent%20Workflows/github-workflow-review.md). Check the current major version of every action you use; the `@v4` and `@v5` tags below are examples, not recommendations.

- [Minimal workflow](#minimal-workflow)
- [Triggers](#triggers)
- [Permissions and security](#permissions-and-security)
- [Matrix builds](#matrix-builds)
- [Caching and artifacts](#caching-and-artifacts)
- [Conditions, outputs and environment](#conditions-outputs-and-environment)
- [Reusable workflows](#reusable-workflows)
- [Debugging a failing run](#debugging-a-failing-run)

## Minimal workflow

Save as `.github/workflows/ci.yml`:

```yaml
name: ci
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: python -m pip install -r requirements.txt
      - run: python -m pytest -q
```

## Triggers

| Trigger | Example | Notes |
| --- | --- | --- |
| Push | `push: { branches: [main], paths: ["src/**"] }` | Filter by branch, tag or changed path |
| Pull request | `pull_request: { types: [opened, synchronize] }` | Runs on the merge result. Workflows from forks have no secrets. |
| Manual | `workflow_dispatch: { inputs: { env: { type: choice, options: [dev, prod] } } }` | Adds a **Run workflow** button |
| Schedule | `schedule: [{ cron: "0 3 * * 1" }]` | UTC time, may be delayed, disabled automatically on inactive repositories |
| Called by another workflow | `workflow_call:` | Makes the workflow reusable |
| Tag push | `push: { tags: ["v*"] }` | Typical release trigger |

Avoid `pull_request_target` unless you understand that it runs with repository secrets in the base context; never check out and run untrusted pull request code under it.

## Permissions and security

- Set `permissions: contents: read` at the top, then grant more per job only when needed (for example `contents: write` to publish a release).
- Store credentials in **Settings, Secrets and variables**. Reference them as `${{ secrets.NAME }}`. Do not echo them.
- Pin third-party actions to a full commit SHA for sensitive workflows: `uses: owner/action@<40-char-sha>`. Tags can be moved; SHAs cannot.
- Never interpolate untrusted text (issue titles, branch names, pull request bodies) directly into `run:`. Pass it through an environment variable instead:

```yaml
- name: Print the pull request title safely
  env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "$TITLE"
```

- Use `environment:` with required reviewers to gate deployments.

## Matrix builds

```yaml
jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        python: ["3.11", "3.12"]
        exclude:
          - os: windows-latest
            python: "3.11"
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
      - run: python -m pytest -q
```

`fail-fast: false` lets the remaining combinations finish after one fails, which gives a full picture.

## Caching and artifacts

```yaml
- uses: actions/cache@v4
  with:
    path: ~/.gradle/caches
    key: gradle-${{ runner.os }}-${{ hashFiles('**/*.gradle*', '**/gradle-wrapper.properties') }}
    restore-keys: |
      gradle-${{ runner.os }}-

- uses: actions/upload-artifact@v4
  with:
    name: test-report
    path: build/reports/
    retention-days: 7
```

| Concern | Guidance |
| --- | --- |
| Cache key | Include everything that should invalidate it, usually a hash of lock or build files |
| Secrets in caches or artifacts | Never store them. Artifacts are downloadable by anyone with read access. |
| Artifact names | Must be unique per job in `upload-artifact@v4` |
| Passing files between jobs | Upload in one job, `download-artifact` in the next |

## Conditions, outputs and environment

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    outputs:
      version: ${{ steps.ver.outputs.version }}
    steps:
      - uses: actions/checkout@v4
      - id: ver
        run: echo "version=1.2.${{ github.run_number }}" >> "$GITHUB_OUTPUT"
      - if: github.ref == 'refs/heads/main'
        run: echo "main branch only"
      - if: failure()
        run: echo "runs only when an earlier step failed"
  publish:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - run: echo "Version ${{ needs.build.outputs.version }}"
```

Common contexts: `github.ref`, `github.sha`, `github.event_name`, `runner.os`, `env.NAME`, `secrets.NAME`, `vars.NAME`, `needs.<job>.outputs.<name>`. Concurrency control prevents overlapping runs:

```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

Do not use `cancel-in-progress` for deployment jobs that must finish.

## Reusable workflows

Callee, `.github/workflows/test.yml`:

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        default: "3.12"
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "Testing on ${{ inputs.python-version }}"
```

Caller:

```yaml
on: [push]
jobs:
  call-test:
    uses: ./.github/workflows/test.yml
    with:
      python-version: "3.11"
```

## Debugging a failing run

| Step | How |
| --- | --- |
| Read the log of the first failing step | Later errors are often consequences |
| Re-run with debug logging | Re-run jobs and tick **Enable debug logging** |
| Check syntax before pushing | Parse the YAML with the [shared loader](yaml-validation.md); also try `actionlint` if available |
| Reproduce a step locally | Copy the `run:` command into a clean checkout with the same tool versions |
| Confirm which commit ran | Look at the run header SHA, not the branch tip |
| Inspect workspace state | Add a temporary `run: ls -la && git status` step, then remove it |

Related: [workflow YAML validation](yaml-validation.md), [Android workflow YAML patterns](Android/guides/yaml-patterns.md). [Workflows index](README.md)
