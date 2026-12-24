# Build checks and diagnostics

## Choose the smallest verification that answers the question

| Question | Select | Evidence |
| --- | --- | --- |
| Does the workflow have valid YAML, expressions, job wiring and action inputs? | 00 | actionlint output for the installed tree |
| Are tracked configuration, links and pins in order? | 01 | Tracked-source results, wrapper properties and redacted pattern findings |
| Do production sources compile on the selected variants? | 03 with `compile-debug` or `compile-release` | Gradle task results for the configured variant set |
| Do existing JVM suites pass? | 03 with `jvm` | Per-module JUnit counts and report status |
| Do production resources and code meet lint policy? | 04 | Configured lint tasks and XML findings by severity |
| What will ship? | 06, 08, 10 or 11 | APK bytes, version, package, platform targets, certificate/unsigned status and receipt |
| Does it start on a real Android runtime? | 07 | Owned emulator, byte-matched install, exact visible marker and cleanup |
| Can Gradle reuse configuration? | 12 | Two `help` invocations and an assembly task-graph dry-run |

Choose `all` in 03 only when all configured operations are in scope. It stops at the first failed operation. The kit never treats a dry-run as assembly or a JVM pass as device acceptance. Investigate the relevant stage before broadening the run to a larger task graph.

## Gradle wrapper and build invariants

Run the checked-in wrapper from the Gradle root. Align the runner’s daemon JDK with the Gradle and AGP compatibility ranges, then inspect Kotlin/Java toolchains and bytecode targets separately. SDK setup checks the declared platform, Build Tools, package IDs and required files on the runner. It requests only missing packages. Add platform extras and emulator images only for tasks that need them. Native projects should pin `ndkVersion` and install the matching side-by-side `ndk;<version>`, plus a pinned CMake version where required. Confirm that a build actually compiles native code before adding NDK setup. [sdkmanager](https://developer.android.com/tools/sdkmanager) · [Install and configure the NDK](https://developer.android.com/studio/projects/install-ndk). Keep checks in a fresh checkout with a clean tracked tree so a source mutation is visible.

For multi-module apps, set explicit task paths. Use separate data for debug and release when minification, code generation, resources, manifest merges or permissions diverge. The lint init script covers standard AGP application/library plugins and excludes test sources. Keep mandatory lint checks enabled. A baseline should track known issues with a cleanup owner. Compare new issues and changes in rule coverage when AGP or lint tooling changes.

Distinguish dependency authenticity from advisory status. Wrapper checksum and wrapper JAR validation establish build-tool integrity. Dependency-verification metadata and lockfiles need their own review and carefully approved updates. Use secure repositories with expected content filters. Protect mutable build caches across trust boundaries. [Gradle dependency verification](https://docs.gradle.org/current/userguide/dependency_verification.html) · [Gradle Wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html).

## Budget runner memory

Measure cold and warm runs using the same tasks, runner class and test options. Record elapsed time, JVM GC pressure and peak memory across the process tree or job cgroup. Check available memory and leave room for the emulator, native tools, worker processes and the operating system. Hosted labels and repository visibility can affect the runner’s available capacity. [GitHub-hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners).

Tune the Gradle daemon with `org.gradle.jvmargs`, the Kotlin daemon with `kotlin.daemon.jvmargs`, and JVM test workers with the Gradle `Test` task’s `maxHeapSize` and `maxParallelForks`. Apply CI overrides through the adopting project and explicitly budget each parallel process. Kotlin may inherit Gradle’s heap setting when its own setting is absent. Keep `max_workers` fixed during comparisons. Recheck emulator jobs separately. [Android build speed](https://developer.android.com/build/optimize-your-build) · [Kotlin compiler daemon](https://kotlinlang.org/docs/gradle-compilation-and-caches.html#the-kotlin-daemon-and-how-to-use-it-with-gradle) · [Gradle test execution](https://docs.gradle.org/current/userguide/java_testing.html#sec:test_execution).

## Read reports without overstating coverage

The starter expects conventional Gradle JUnit `testsuite` XML and Android lint `issues` XML. Update the module globs to match actual redirected outputs. If another reporter uses an aggregate `testsuites` document, configure per-suite files or adapt the parser deliberately. Avoid counting both aggregate and individual XML. Keep distinct totals for report files, unique cases, parameter rows, skips and executions across flavors/APIs. Treat missing, unreadable or zero-executed JVM evidence as incomplete. Preserve Gradle’s nonzero result even when some modules produce useful reports.

A structured module summary is suitable for most operators. Raw Gradle logs and XML can contain command lines, stack traces, paths, test names, captured data or responses. Audit representative output before opting in. The workflow variable `ANDROID_CI_UPLOAD_RAW_REPORTS=true` enables short-lived raw artifact uploads where defined. Raw data remains in the runner workspace when uploads are disabled. Keep retention long enough to review failures, then preserve the minimal useful evidence with SHA, workflow attempt and environment.

## Retain results across repairs

Keep a case-to-result record identifying the source SHA, variant, API, fixture/configuration and run attempt for each retained pass. Review the actual change before deciding which results it invalidates: production behavior, resources, dependencies, fixtures and selectors can affect different checks. Documentation outside build inputs does not automatically invalidate compiled or runtime results. Retry failed or unexecuted checks and checks affected by the repair; retain independent passes and the original failures.

Reconcile the current selection against the retained records. Changing a selector does not turn an earlier unexecuted case into a pass. Report a combined result as evidence across revisions, with remaining gaps, rather than calling it one successful full-suite run. A changed prerequisite or interrupted host can require another attempt without establishing an application defect. Keep warnings and intentional skips visible alongside errors and passes.

## Resolve dependencies before scanning

Workflow 02 enumerates explicit resolvable Gradle scopes and available buildscript classpaths. Include each shipped variant’s runtime classpath, including standalones and dynamic features where appropriate. Add the specific production KSP/KAPT or plugin scope if it can be resolved and is meaningful. A version catalog lists requested versions. A resolved graph gives actual selected public Maven coordinates. Neither inventory automatically describes every embedded native library, secondary build, local JAR, downloaded binary or bundled dependency.

The scanner checks Maven coordinates in OSV batches and follows each returned page token. A malformed, incomplete or failed resolution/scan fails the workflow. Count outputs and review the inventory before claiming coverage. External disclosure includes dependency names and versions. Review the selected configurations and their transitive and plugin coordinates before enabling the OSV workflow. Private Maven graphs can use a separately approved private scanner. [OSV API](https://google.github.io/osv.dev/api/).

An exception applies to the exact `group:artifact:version` and advisory in `.github/osv-exceptions.json`. Use a dated expiry, reason and separate review of the actual runtime exposure. Example shape:

```json
[
  {
    "coordinate": "org.example:library:1.0.0",
    "advisory": "EXAMPLE-ADVISORY",
    "reason": "Reviewed mitigation and tracked removal",
    "expires_utc": "2030-01-01"
  }
]
```

The example values are illustrative. Use the real identifier, a short expiry and an accountable owner. A scan pass only describes known advisories for the submitted scope at that time.

## Keep retry policy narrow

The helper can repeat compilation-only or APK packaging after a confirmed dependency-resolution HTTP 429. The option is off in the sample; enable it once the project’s Maven failure logs support the matcher. Every reported failure section must be recognizable as dependency resolution and each leaf must show the exact rate-limit evidence. Mixed compiler or dependency failures and ambiguous output stop immediately. Jobs can make at most three attempts with 120- and 240-second waits (six minutes of waiting in total); include that budget in the job timeout. Each attempt’s log has a distinct name. Combined/JVM, lint and analysis checks run once.

For a dependency failure, distinguish throttling from invalid credentials, unavailable artifacts, wrong repository routing and an ordinary compiler failure. Keep cache state, exact task, first failed coordinate and runner context. A retry may resume previously completed Gradle work. Keep the original task and inputs. Check version bytes before and after each attempt. Avoid replay of signing, publication, deployment, version reservations and cleanup.

### Extend retries without replaying side effects

Before enabling packaging retries, inspect the wrapper as well as Gradle tasks. This kit assumes version-preserving builds and verifies configured version files after each attempt. That does not detect an untracked or remote reservation. A wrapper that reserves a new code on every invocation must not be replayed automatically. Its project-specific integration can reserve once, then retry the already-constructed Gradle command with that same code. Never reset a counter or manually reuse a consumed reservation after an exhausted run. This mechanism is not supplied by the portable kit.

When broadening retry coverage to JVM, lint, dependency inventory, tooling or CodeQL, inspect each operation's reporting and side effects first. Preserve original tasks, init scripts, time budgets and per-attempt evidence. Distinguish task-level dependency failures from configuration/plugin resolution failures; unrecognized output must stop, not trigger a broad network retry. Do not rerun whole workflows, instrumentation, signing, publication or cleanup to repair a dependency download. CodeQL still needs fresh compilation for extraction; disabling task-output reuse is independent of downloaded-dependency caching.

## Compiled analysis

Workflow 05 initializes CodeQL before a fresh production compilation. For Java/Kotlin, choose manual build mode and capture all intended modules. Ensure cached tasks and incremental compilers do not skip extraction. Keep caches out of sensitive jobs. Validate extraction logs and languages before interpreting the alerts. The optional matrix can add Actions and Python. Exclude generated, fixture, archived and private paths through a reviewed target-specific CodeQL configuration where appropriate. GitHub eligibility, actual upload and visible alerts are a separate check. [CodeQL compiled-language documentation](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/codeql-for-compiled-languages).

## 8. Toolchains, Gradle and caches

Record a compatibility set: Gradle wrapper and distribution checksum, AGP, Kotlin/Compose tooling, JDK runtime, Java/Kotlin target, compile/target/min SDK, Build Tools and any NDK/CMake versions. These are related settings, not a single universal Android version.

Keep source-controlled pins stable during unrelated CI work. Do not upgrade dependencies just to avoid a missing cache. Use the project wrapper; replacing a customized wrapper may remove version or path logic. Verify wrapper JAR authenticity separately from checking that a distribution checksum field exists.

Use explicit task selection. The commands below illustrate common task names for a conventional `:app` debug/release project; they are not universal or authorization to execute them. Confirm current tasks and flavor names under the project's policy before use.

```bash
./gradlew :app:testDebugUnitTest
./gradlew :app:lintDebug
./gradlew :app:assembleDebug
./gradlew :app:assembleRelease
./gradlew :app:bundleRelease
```

`tasks`, `help`, `--dry-run` and test commands still invoke Gradle, configure the project and can resolve dependencies or trigger custom behavior. A test command can compile application and test source. `--offline` does not by itself prevent wrapper-distribution downloads or network access in custom setup/tasks. Follow local resource/download/authorization policies instead of treating these flags as universal no-effect guarantees. See [Android command-line builds](https://developer.android.com/build/building-cmdline).

| Cache/state | What it can improve | Evidence needed |
| --- | --- | --- |
| Dependency cache | Reuse of previously resolved artifacts | Required artifacts/metadata exist and an intended later resolution reuses them. |
| Gradle build cache | Reuse of cacheable task outputs | Task outcome and provenance show an actual applicable cache hit. |
| Configuration cache | Reuse of compatible configuration state | A repeat invocation reports reuse and still produces correct behavior. |
| Wrapper distribution cache | Gradle startup without refetching its distribution | Correct pinned distribution is present and validated. |
| Persistent workstation directories | Reuse across local runs/accounts | Ownership, isolation, compatibility and locking have been reviewed. |

Avoid having multiple caching actions manage the same Gradle state. Prefer one well-understood policy, with restricted writes from trusted/default-branch work and read-only behavior where appropriate. With setup-gradle versions that support provider selection, choose the intended provider explicitly; provider availability and licensing can change. [Gradle's setup action documentation](https://github.com/gradle/actions/blob/main/docs/setup-gradle.md) is authoritative for that action's current inputs.

On local/shared workstations, check active builds and memory before starting another heavy operation. Do not kill unrelated jobs, delete live locks or clear useful caches to make space. On hosted runners, bound job/matrix parallelism, worker count, emulator resources and timeouts. Check cold-cache behavior intentionally at least once; a warm-run result does not prove a fresh runner is ready.
