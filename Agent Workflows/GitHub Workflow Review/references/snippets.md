# Snippets to adapt

Minimal examples. Adjust names, paths and pins to the project; verify option names against current docs before presenting them as exact. Replace `<sha>` with a real full commit SHA and keep a version comment beside it.

## Automatic triggers for cheap checks

```yaml
on:
  pull_request:
    paths-ignore: ['docs/**', '**.md']
  push:
    branches: [main]
  workflow_dispatch:
    inputs:
      confirm:
        type: boolean
        default: false

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}

permissions:
  contents: read

jobs:
  check:
    # Automatic events run; manual dispatch still needs the confirm flag.
    if: ${{ github.event_name != 'workflow_dispatch' || inputs.confirm }}
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@<sha> # vX.Y.Z
        with:
          persist-credentials: false
```

If this check is required by a ruleset and uses `paths-ignore`, add an always-running gate job and require that job instead (see pitfalls).

## Dependency cache without per-run keys

```yaml
- uses: actions/cache@<sha> # vX.Y.Z
  with:
    path: |
      ~/.cache/<tool>/downloads
    # One entry per manifest hash and per operation; saved only on an exact-key miss.
    key: deps-v1-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('<manifests>') }}-${{ inputs.scope }}
    restore-keys: |
      deps-v1-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('<manifests>') }}-
      deps-v1-${{ runner.os }}-${{ runner.arch }}-
```

Bump `v1` to force a refresh. Give every workflow its own `scope` value so one job's partial snapshot cannot hide another's needs.

## Dependabot with grouping, cooldown and a toolchain guard

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule: { interval: weekly }
    cooldown: { default-days: 7 }
    groups:
      actions: { patterns: ['*'] }
  - package-ecosystem: <ecosystem>   # npm, pip, gradle, cargo, gomod, docker, ...
    directory: /
    schedule: { interval: weekly }
    cooldown: { default-days: 7 }
    groups:
      libraries: { patterns: ['*'] }
    ignore:
      # Coupled toolchain pieces are bumped by hand, together.
      - dependency-name: '<compiler-or-framework>*'
```

Check the first proposals and adjust `ignore` names.

## Split a matrix so rate-limit-free legs run in parallel

```yaml
jobs:
  heavy:            # uses the shared, rate-limited resource
    strategy:
      max-parallel: 1
      matrix: { include: [ { language: java-kotlin } ] }
  light:            # no shared resource
    strategy:
      matrix: { include: [ { language: python }, { language: actions } ] }
```

## Issue form config and release notes grouping

`.github/ISSUE_TEMPLATE/config.yml`:

```yaml
blank_issues_enabled: false
contact_links:
  - name: Report a security issue
    url: https://github.com/<owner>/<repo>/security/advisories/new
    about: Please report vulnerabilities privately.
```

`.github/release.yml`:

```yaml
changelog:
  categories:
    - title: Features
      labels: [enhancement]
    - title: Fixes
      labels: [bug]
    - title: Other
      labels: ['*']
```

## Git config

```ini
[init]
    defaultBranch = main
[fetch]
    prune = true
[push]
    autoSetupRemote = true
[pull]
    rebase = true
[rebase]
    autoStash = true
[rerere]
    enabled = true
[merge]
    conflictstyle = zdiff3
```

Enable repo-tracked hooks for one clone: `git config core.hooksPath .githooks`. SSH commit signing: `git config gpg.format ssh`, `git config user.signingkey <path-to-public-key>`, `git config commit.gpgsign true`.

## Attestation and staged-secret scan (describe, then confirm exact usage in docs)

- Provenance: add GitHub's build-provenance attestation action to the signing or publishing job only; that job needs `id-token: write` and `attestations: write`. Consumers verify with `gh attestation verify <file> --repo <owner>/<repo>`.
- Staged-secret scan: run the secret scanner's staged-changes mode from a pre-commit hook using the same pinned version CI uses.

## Editor files to commit and ignore

`.gitignore` additions:

```gitignore
.vscode/*
!.vscode/extensions.json
!.vscode/tasks.json
```

`.vscode/extensions.json`:

```json
{
  "recommendations": [
    "github.vscode-github-actions",
    "github.vscode-pull-request-github",
    "editorconfig.editorconfig"
  ]
}
```

`.vscode/tasks.json` (run the project's own integrity check):

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Repository check",
      "type": "shell",
      "command": "<project check command>",
      "problemMatcher": []
    }
  ]
}
```
