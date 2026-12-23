# Android workflow YAML patterns

Adapt the fragments to the adopting repository. Use the kit catalog for installable workflows. [Kit index](../README.md#workflow-catalog)

## 15. YAML and implementation patterns

These examples show **patterns**, not a complete ready-to-run Android suite. The command examples require adaptation to the actual application and local authorization policy. The action SHAs below are fixed reviewed examples, not a promise that those releases are newest or appropriate for every runner.

### A small source-only manual workflow

This standalone example checks whether a conventional Android repository declares a wrapper distribution checksum. It does not invoke Gradle or validate the wrapper JAR/distribution itself.

```yaml
name: 01 - Checks - Wrapper checksum declaration

on:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: false

jobs:
  source:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - name: Check out repository
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          persist-credentials: false
      - name: Check declaration only
        shell: bash
        run: |
          python3 - <<'PY'
          from pathlib import Path
          import re
          path = Path('gradle/wrapper/gradle-wrapper.properties')
          text = path.read_text()
          if not re.search(r'^distributionSha256Sum=[0-9a-fA-F]{64}$', text, re.M):
              raise SystemExit('Missing or malformed distribution checksum declaration')
          print('Checksum declaration exists; wrapper authenticity/execution not verified.')
          PY
```

Add a public-repository-only job guard if that is the chosen billing/trust policy, rather than assuming all general Android repositories must be public. A default-branch guard is useful for privileged maintenance; ordinary PR verification normally needs a different condition.

### Confirmed maintenance guard

This is a job fragment, to combine with a declared boolean `confirm` input. It does not enforce an environment reviewer or grant mutation permission by itself.

```yaml
if: ${{ inputs.confirm && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) }}
runs-on: ubuntu-24.04
timeout-minutes: 20
```

### Shared setup fragment

Use a project-compatible JDK value supplied by the caller or selected in the repository's setup contract. The version `21` below is an illustration; verify the project's Gradle/AGP compatibility before adopting it.

```yaml
steps:
  - name: Set up selected JDK
    uses: actions/setup-java@77dd5b2ce225ea11469928ac317850245a74ae78
    with:
      distribution: temurin
      java-version: '21'
  - name: Configure reviewed Gradle caching
    uses: gradle/actions/setup-gradle@8da46b539cd8fe6ab27ca75128919a18d757604c
    with:
      cache-provider: basic
      cache-read-only: ${{ github.ref_name != github.event.repository.default_branch }}
```

This fragment does not install the project's SDK/NDK packages, run Gradle or solve a custom output-path/version policy. Add those explicit prerequisites to the chosen setup implementation. Do not put signing secrets into the shared setup step.

### A bounded serial matrix

API values below illustrate a small selection, not a universal compatibility matrix. The shown `needs` is a fragment requiring a real `build` job in the complete workflow.

```yaml
needs: build
strategy:
  fail-fast: false
  max-parallel: 1
  matrix:
    api: [29, 35]
```

### Preserve a command failure through logging

```bash
set -euo pipefail
mkdir -p ci-output/lint
./gradlew --console=plain :app:lintDebug 2>&1 | tee ci-output/lint/gradle.log
```

This is a real Gradle command if executed; it is shown only to explain `pipefail`. Without that behavior or equivalent exit-status handling, a successful `tee` can hide a failed build command.

### Upload selected diagnostics

```yaml
- name: Retain diagnostics
  if: ${{ !cancelled() }}
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9
  with:
    name: lint-${{ github.run_id }}-${{ github.run_attempt }}
    path: ci-output/lint/
    retention-days: 1
    if-no-files-found: warn
```

This fragment's warning is suitable for optional diagnostics when an earlier setup failure can prevent their creation. Required signed delivery evidence needs stricter checks. Verify the actual uploader's artifact/hidden-file behavior before relying on broad patterns.
