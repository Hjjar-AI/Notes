# Android GitHub Actions workflow kit

A configurable starting point for new Android repositories, with sixteen manual workflows, a shared Android setup action, reusable helpers, and operating guides. The recommended starter covers source integrity, compilation, JVM tests, lint, and debug APKs. Optional workflows add release inspection, signing, emulator evidence, supply-chain scans and repository maintenance.

The examples assume GitHub.com, a Git checkout with a Gradle wrapper, standard Linux x86-64 hosted runners, and a supported Android Gradle Plugin. Task paths, variants, SDKs, signing identities, runner entitlement and evidence policy belong to the adopting project.

For Git branch and tag policy, workflow review, and recording exact source versions, read the [GitHub repository controls and CI provenance guide](../../github-repository-and-ci.md). For editor input presentation, see the [VS Code workflow picker guide](../../../VS%20Code%20GitHub%20Actions%20-%20Hints%20and%20Pickers.md).

## Get started

1. Read the [adoption guide](guides/01-adopt-and-configure.md). Inventory Gradle modules, variants and outputs before selecting workflow coverage.
2. Preview the copy from this folder. The installer lists absent files, accepts byte-identical existing files, and stops at differing files.

   ```sh
   python3 -B install.py /path/to/android-repository
   python3 -B install.py /path/to/android-repository --include 02 07 08
   python3 -B install.py /path/to/android-repository --include 02 07 08 --apply
   ```

   Use any subset of optional numbers. Use `--omit 06` for a library starter and `--optional-only --include 07` to add a workflow to an already configured install. For an existing repository, merge differences by hand. You can also copy the contents of [starter](starter/) and individual [optional workflows](optional-workflows/) into `.github/workflows/`. Merge selected [Git snippets](snippets/) separately.
3. Edit the installed `.github/android-ci.json`. It starts with sample values and `configured: false`. Set the flag to true once tasks, versions, artifact paths and identities match the checkout. Run `python3 -B .github/scripts/android_ci.py validate` and `python3 -B .github/scripts/repository_ci.py` from that checkout. The repository check scans tracked files, so review the staged/committed install before treating that check as coverage of the new files.
4. Review GitHub Actions permissions, runner availability and cost. Commit the reviewed files to the default branch when ready. Set the repository variable `ANDROID_CI_ENABLED=true`. In Actions, choose the workflow and set `confirm=true`. Builds, signing, Java analysis and artifact handling are then scoped by the selected workflow. Cross-check default branch, exact SHA and selected inputs before relying on results.

## Workflow catalog

Numbers are navigation labels. Job dependencies are defined by `needs` inside each workflow. Use the [workflow design catalog](guides/catalog-design.md) for alternate designs, per-workflow evidence and optional capabilities beyond the shipped set.

| No. | Workflow | First useful result |
| --- | --- | --- |
| 00 | [Workflow syntax](starter/.github/workflows/00-workflow-syntax.yml) | Checksum-pinned actionlint validates the installed workflow set |
| 01 | [Repository integrity](starter/.github/workflows/01-repository-integrity.yml) | Wrapper pin, tracked source, links and action pins |
| 02 | [Dependency scan](optional-workflows/02-dependency-scan.yml) | Resolved public Maven inventory and OSV matches |
| 03 | [Compilation and JVM](starter/.github/workflows/03-compile-and-jvm.yml) | Explicit compilation or per-module JVM evidence |
| 04 | [Production lint](starter/.github/workflows/04-production-lint.yml) | Per-module lint XML counts and missing-report status |
| 05 | [CodeQL](optional-workflows/05-codeql.yml) | Manual Java/Kotlin extraction and optional Actions/Python analysis |
| 06 | [Debug APKs](starter/.github/workflows/06-debug-apks.yml) | Separately inspected primary, secondary or both debug builds |
| 07 | [Emulator startup](optional-workflows/07-emulator-startup.yml) | Selected APIs, installed-byte check and a real UI assertion |
| 08 | [Release inspection](optional-workflows/08-unsigned-release-inspection.yml) | Unsigned APK, packaged metadata, checksums and optional mapping |
| 09 | [Run retention preview](optional-workflows/09-run-retention-preview.yml) | Eligible completed-run IDs for operator review |
| 10 | [Signed debug artifact](optional-workflows/10-sign-debug-apk.yml) | APK signed with the expected approved debug certificate |
| 11 | [Signed production artifact](optional-workflows/11-sign-production-apk.yml) | Verified APK and receipt from isolated release signing |
| 12 | [Build tooling](optional-workflows/12-configuration-cache.yml) | Configuration-cache reuse evidence and debug dry-run |
| 13 | [History secret scan](optional-workflows/13-secret-history.yml) | Count-only report over reachable fetched history |
| 14 | [Debug Release retention preview](optional-workflows/14-debug-release-preview.yml) | Candidates matching an adopting publisher’s ownership marker |
| 15 | [Actionlint pin review](optional-workflows/15-actionlint-pin-review.yml) | Upstream stable version proposal for manual review |

The shared setup checks installed SDK packages, saves new wrapper archives before compilation on authorized writes, and supports an instrumentation-first dependency restore. Optional workflow 07 reuses downloaded system images while creating fresh devices. Cache writes remain opt-in and default-branch-only; see [cache design and limits](guides/02-workflow-design.md#make-cache-hits-useful).

## Guides

| Read | Use it for |
| --- | --- |
| [Adoption and configuration](guides/01-adopt-and-configure.md) | Single apps, flavor variants, standalone demos, nested and multi-module builds |
| [GitHub workflow design](guides/02-workflow-design.md) | Triggers, trust boundaries, runner policy, dependency caches and job contracts |
| [Build checks and diagnostics](guides/03-build-checks-and-diagnostics.md) | Gradle validation, dependencies, JVM/lint XML, retries and CodeQL |
| [Emulators, instrumentation and evidence](guides/04-emulators-and-evidence.md) | Device selection, startup assertions, instrumentation expansion and result receipts |
| [Signing, release and retention](guides/05-signing-release-and-retention.md) | APK/AAB choices, certificate continuity, safe publication and cleanup boundaries |
| [Operations and maintenance](guides/06-operations-and-maintenance.md) | Rollout, troubleshooting, safeguards and updating the kit |
| [Reference and verification](guides/07-reference-and-verification.md) | Lessons from Aqaqeer, ShiftReport and Mukhtabir, upstream docs and verification limits |
| [Workflow catalog design](guides/catalog-design.md) | Design rationale and evidence for each numbered workflow |
| [Workflow YAML patterns](guides/yaml-patterns.md) | Small examples for manual dispatch, guards, shared setup, serial matrices and diagnostics |
| [AGENTS](AGENTS.md) | Maintenance rules for this reusable collection |

The templates use manual dispatch and opt-in hosted operation. Signing jobs produce artifacts. The kit’s retention jobs preview candidates with read-only tokens. Projects that add a publisher or destructive cleanup need the project-specific contracts in the operating guides. Hosted runtime and signing acceptance are recorded separately for each adopting project.
