# Adoption and configuration

## Inventory the repository

Fill in the table from the target checkout’s actual Gradle files and existing build commands. Keep each row with the project’s build notes so future maintainers can reconcile the workflow against source.

| Required fact | Where to verify it | Why it matters |
| --- | --- | --- |
| Git root and Gradle root | Checkout, `settings.gradle(.kts)`, wrapper files | A nested `android/` checkout still stores Actions in the Git root |
| Gradle, AGP, Kotlin and daemon JDK | Wrapper properties, plugin management, version catalog, JDK compatibility tables | The daemon JDK, compiler toolchain and emitted bytecode target may differ |
| Application IDs per variant | `defaultConfig`, flavor config, suffixes, merged manifest | Namespace and source package can differ from packaged identity |
| Exact task paths and outputs | Existing commands and previously built output metadata | Flavors and redirected build directories change task and report paths |
| `compileSdk`, `minSdk`, `targetSdk` and ABI | Module configuration and packaged output | Determines SDK install requirements, valid AVDs and APK coverage |
| Version owner and update rules | Build logic, tag/version files, previous releases, Play Console if relevant | CI should avoid consuming a local counter unless explicitly designed to reserve a release |
| Signing identity per channel | Public certificate fingerprint and release records | Same-package Android updates require compatible signing lineage |
| Production dependencies | Runtime variants, buildscript classpaths, KSP/KAPT configurations if used | A narrow graph states which packages were considered |
| Test and evidence boundaries | Suite ownership, fixture and server config, privacy policy | Controls which commands can run and what reports or media can be stored |

The Gradle wrapper distribution SHA-256 belongs in `gradle/wrapper/gradle-wrapper.properties`. Confirm it against the published digest for the exact archive and keep wrapper scripts and JAR under review. An established repository can defer Gradle downloads during static review. [Gradle Wrapper documentation](https://docs.gradle.org/current/userguide/gradle_wrapper.html).

## Choose the version authority

Identify the authority for each application/update channel: version-controlled metadata, a local packaging counter, a hosted reservation registry, store records or a coordinated combination. Distinguish the numeric update code, displayed version, source commit and workflow run number. Decide whether variants share a sequence; the kit does not choose that policy for the adopter.

Document how local and hosted packaging stay coordinated. A remote allocator cannot discover an offline counter or an unregistered distributed/store-uploaded version. Reconcile those floors through the project's synchronization mechanism or an explicit higher override before distribution. Serialize concurrent reservations and bind the chosen code to the exact source and artifact receipt. Verification-only jobs must retain their existing version-preservation contract.

The configured `version_files` check observes files, not remote allocations or a distributed lock. Projects wanting a registry can adopt the [optional automatic-numbering pattern](05-signing-release-and-retention.md#optional-automatic-numbering); this adds no required configuration field or counter to the starter.

## Map project source into the configuration

| JSON field | Configure it as |
| --- | --- |
| `configured` | False in a template and true after reviewing project-specific values |
| `gradle_root` | Directory relative to Git root, such as `.` or `android` |
| `java` | Quoted Java major compatible with the actual Gradle and AGP pins |
| `compile_sdk`, `build_tools` | Installed stable SDK platform and tool revision required by the checkout |
| `max_workers` | Runner memory budget, initially conservative for Kotlin and emulator work |
| `gradle_args` | Simple trusted `-Pname=value` values checked against the project. Set an existing no-auto-version switch here if the project has one |
| `tasks` | Explicit fully-qualified task list per supported operation. Only call operations that are supported by the app |
| `reports` | Module label to one Gradle-root-relative XML glob per JVM or lint check. Explicitly declare each expected report |
| `apps` | Required `primary.debug` and optional `secondary.debug`. Add `primary.release` for release inspection/signing |
| `apps.*.*.apk` | Exactly one APK glob per selected variant. Resolve stale outputs or split artifacts at the source |
| `apps.*.*.package_id`, `min_sdk`, `target_sdk` | Packaged values expected for that exact variant |
| `apps.*.*.mapping` | Path for that variant’s current mapping if its distribution requires one. Use null for a deliberate absence |
| `apps.*.*.require_no_internet` | True for an APK that must omit Internet permission, typically an offline demo |
| `emulator` | App selector, two increasing compatible APIs, explicit activity, exact visible synthetic UI marker and optional screenshot |
| `dependency_scopes` | Project path to configuration names such as flavor-specific runtime classpaths. Include only coordinates approved for disclosure to OSV |
| `version_files` | Git-root-relative source files governing versions. List every authority used by the project where it is a file |
| `retry_dependency_429` | Enable only when confirmed transient Maven rate limits justify bounded retries |

The sample uses `:app`, standard debug/release task names, a root wrapper and a single APK per variant. A library-only checkout can adopt 00, 01, 03, 04 and 05 with an empty apps object and the library’s actual Gradle tasks. Omit 06 and any optional artifact or emulator workflows until an installable sample target exists. A build with multiple ABI splits, density splits, dynamic features or multiple outputs should specify an APK set receipt or a single explicitly selected universal artifact. Leave the default exact-one check in place until that contract is designed.

### Nested build and flavors

Suppose the Git root contains `android/gradlew` and the Android module is `:mobile` with a `demoDebug` variant. Configure `gradle_root` as `android`, use `:mobile:assembleDemoDebug`, make the artifact glob relative to `android/`, and enter the actual demo package ID including any flavor/build-type suffix. Use the actual lint and test task/report names for that variant. Keep `version_files` Git-root relative, for example `android/mobile/build.gradle.kts`. Keep `.github` at Git root.

### Two installable targets

A secondary target may be a separate application module or another installable variant. Assign its exact task, output glob, identity and SDKs, then pick the target explicitly. Include both applications’ production tasks in compile and CodeQL lists if both will ship. Include shared library checks whose results are needed, once per relevant variant. If only the demo can run safely with fake data, choose `secondary` in `emulator.application` and record the marker for that app. A shared library is a report/build module, not an installable target.

### Version-preserving jobs

The helper snapshots configured version files and checks Git’s tracked diff after Gradle. Keep the checkout clean before running the workflow. Identify version changes that happen in shell wrappers, plugin hooks, Git tags, generated files or external release records too. Disable them in verification with the target project’s real mechanism. A worktree check cannot observe a remote reservation, an untracked counter or a side effect outside the checkout. Use a separate release procedure for those mechanisms.

## Configure GitHub

1. Review who can write to the default branch and edit or dispatch workflows. Add `CODEOWNERS` entries for maintainers and activate the review policy through repository settings where supported.
2. Approve the target’s standard runner usage, minutes and retention. Use repository variable `ANDROID_CI_ENABLED=true` to opt into the kit. Confirm budget for the repository/account rather than inferring it from visibility.
3. Leave `ANDROID_CI_WRITE_CACHE` unset unless cache writes are acceptable. Set it to `true` to allow writes from reviewed default-branch jobs, including the pinned wrapper distribution, rolling dependency snapshots and the optional emulator workflow’s system images. They share the existing repository cache allowance; no storage-limit increase is configured. Raw artifacts likewise require `ANDROID_CI_UPLOAD_RAW_REPORTS=true` after a content audit.
4. Set optional `ANDROID_CI_PUBLIC_DEPENDENCIES=true` only for coordinates approved for OSV. Set `ANDROID_CI_CODEQL_READY=true` after confirming code-scanning eligibility and intended SARIF visibility.
5. Set up protected signing environments only if adopting 10 or 11. Start with the [signing guide](05-signing-release-and-retention.md).
6. Migrate one workflow at a time when the target already has CI. Keep job names used by branch protection stable until required checks are deliberately updated. Record the initial baseline and limits in the project’s work records.

[GitHub repository Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) · [Android build command-line reference](https://developer.android.com/build/building-cmdline) · [Android Gradle Plugin releases and compatibility](https://developer.android.com/build/releases/gradle-plugin).

## 5. Repository layout and shared setup

One possible layout:

```text
.github/
  workflows/                 # Triggers, job graph, permissions, inputs
  actions/setup-android/      # Shared JDK/Gradle/SDK setup after checkout
  scripts/                   # Explicit operations, inspection and policy helpers
  codeql/                    # Optional scanner configuration
  dependabot.yml             # Reviewed update proposals
  requirements-ci.txt        # Optional hash-pinned helper dependencies
  ci-tools.json              # Downloaded-tool versions and trusted checksums
docs/ci/                     # Commands, artifact contracts, setup and limits
ci-output/                  # Ignored, explicitly selected public diagnostics
local/                      # Ignored private workstation state, if used
```

Use a composite action for repeated setup steps within jobs. Use a reusable workflow when sharing whole job graphs or centralized workflow contracts. Neither construct should hide an unexpected build, version increment, signing operation or deployment.

The shared Android setup should select the project-compatible JDK, honor the committed wrapper/checksum, prepare the chosen cache policy, install only required SDK packages and expose the real output namespace. Keep package/version/resource inspection in an explicit operation rather than making setup perform it implicitly.

Never copy workstation-specific Gradle/SDK/output paths into hosted runners. Prefer one helper that resolves actual build outputs for report upload, APK inspection and signing. If the project redirects `layout.buildDirectory`, a hard-coded `app/build/outputs/...` path may be wrong.
