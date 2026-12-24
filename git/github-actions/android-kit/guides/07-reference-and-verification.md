# Reference and verification

- [19. Completion and verification checklist](#19-completion-and-verification-checklist)
- [20. Official references and maintenance](#20-official-references-and-maintenance)

## Patterns drawn from the three projects

This kit is independent of those checkouts. Paths below are optional reference links for the shared workstation and can be absent on other machines.

| Reference | Pattern retained | What to decide per project |
| --- | --- | --- |
| [Aqaqeer build and Actions guide](../../../../../IT%20Projects/Aqaqeer/docs/build.md) | Typed dispatch inputs, variant boundaries, fresh production extraction, resolved dependency/advisory checks, short evidence retention and limited HTTP 429 retries | Gradle/KSP scope, version registry, stable signer policy, account budget and any automated retention |
| [ShiftReport workflow guide](../../../../../IT%20Projects/ShiftReport/docs/guides/android/git-and-github.md) | Selectable API coverage, distinct capture and instrumentation, separate signed artifacts, ownership and transport diagnostics | API matrix, old-API shell qualification and exact offline cases for the current app |
| [Mukhtabir workflow guide](../../../../../IT%20Projects/Mukhtabir/Android/docs/guides/git-and-github.md) | Separate primary/demo packages, per-module JVM/lint evidence, version-preserving builds, artifact-first signing and preview-first maintenance | Modules and variants, local version flags, release or application-specific policies |

Rulesets, paid features, schedules, remote counters, release naming, KSP processors, Gradle wrappers and application fixture methods differ across those projects. The kit centralizes all adopter inputs in its JSON template and expects explicit review before enabling jobs. The sample confines cleanup to a preview and signing to artifacts. Add publisher, deletion and instrumentation workflows using the guides after project-specific decisions.

## Upstream references

| Contract | Authoritative reference |
| --- | --- |
| Workflow events, matrices, concurrency and permissions | [GitHub workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) |
| Manual ref dispatch | [GitHub manual workflow runs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) |
| Trust boundaries, tokens and full SHA pins | [GitHub Secure use](https://docs.github.com/en/actions/reference/security/secure-use) |
| Reviewer and environment permissions | [GitHub environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) |
| Wrapper distribution and dependency metadata | [Gradle Wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html) · [Dependency verification](https://docs.gradle.org/current/userguide/dependency_verification.html) |
| Configuration cache and Gradle setup cache | [Configuration cache](https://docs.gradle.org/current/userguide/configuration_cache.html) · [Gradle Actions setup guide](https://github.com/gradle/actions/blob/main/docs/setup-gradle.md) |
| Android packaging, platform and signing | [AGP compatibility](https://developer.android.com/build/releases/gradle-plugin) · [App signing](https://developer.android.com/studio/publish/app-signing) · [apksigner](https://developer.android.com/tools/apksigner) |
| Device command transport and suites | [Android Debug Bridge](https://developer.android.com/tools/adb) · [Android command-line testing](https://developer.android.com/studio/test/command-line) |
| Java and Kotlin extraction | [CodeQL compiled languages](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/codeql-for-compiled-languages) |
| Dependency query batches and pagination | [OSV API](https://google.github.io/osv.dev/api/) |

## Reviewed pin baseline

These are the reviewed starting revisions aligned with the reference workflows as of 24 November 2026. Check releases and advisories when adopting. Tool archive pins target Linux x86-64.

| Tool or action | Upstream references |
| --- | --- |
| Checkout | [v7.0.1 revision](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1) |
| Setup Java | [v6.2.0 release](https://github.com/actions/setup-java/releases/tag/v6.2.0) |
| Gradle setup | [v6.4.1 revision](https://github.com/gradle/actions/commit/8da46b539cd8fe6ab27ca75128919a18d757604c) |
| Artifact upload | [v7.0.2 revision](https://github.com/actions/upload-artifact/commit/cf430e030ddbb5b0abf93d22962f4752f3646cd9) |
| Emulator runner | [v2.38.0 revision](https://github.com/reactivecircus/android-emulator-runner/commit/a421e43855164a8197daf9d8d40fe71c6996bb0d) |
| CodeQL init/analyze | [v4.39.3 revision](https://github.com/github/codeql-action/commit/33d7b85da1a04171e211befe2c739303b9a4c066) |
| actionlint | [v1.7.12 archive release](https://github.com/rhysd/actionlint/releases/tag/v1.7.12) |
| Gitleaks | [v8.30.1 archive release](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) |

## Cache and retry follow-up — 25 November 2026

The kit separates the exact wrapper distribution from rolling dependency archives, checks preinstalled SDK packages before invoking sdkmanager, retains exact system-image caches in optional workflow 07, and uses 120/240-second waits for opt-in dependency-only HTTP 429 retries. Existing `ANDROID_CI_WRITE_CACHE` and trusted-ref guards remain in effect. API choices remain adopter-configured; no Aqaqeer-specific API allowlist, version reservation, credentials or runtime fixtures were copied.

The reference Aqaqeer run `45491829849` restored a 331-MB basic cache, then encountered Maven Central HTTP 429 for missing dependencies; existing-key saves were skipped. This is the motivating observation, not hosted proof of the new kit. The reference repository’s 1.62-GB cache usage is not an allowance or measurement for other adopters. Review cache behavior against the pinned [Gradle setup action](https://github.com/gradle/actions/blob/8da46b539cd8fe6ab27ca75128919a18d757604c/docs/setup-gradle.md) and [cache action](https://github.com/actions/cache/commit/caa296126883cff596d87d8935842f9db880ef25).

This follow-up received Python/JSON/YAML and workflow-shell source checks, local link/anchor checks, and inspection of cache keys, guards, action pins and producer/consumer wiring. No installer execution, synthetic behavior checks, Gradle, tests, lint, SDK downloads, emulator launch or workflow dispatch were performed for this follow-up. First hosted cache population/restoration and current runtime acceptance remain adopter work; the older verification below stays bound to its original source.

### Hosted reference follow-up

Aqaqeer's workflow 03 #22 restored a recent debug-packaging dependency snapshot, then hit Maven Central HTTP 429 for Android test dependencies on all three attempts. In #23, the instrumentation job restored a verified older instrumentation snapshot, compiled both flavors and saved under its new instrumentation prefix. The wrapper had already been saved early and was restored by all four Gradle jobs. These runs concern Aqaqeer. The starter exposes the preference without copying its seed key or job names. Direct warm restore under the new prefix was still pending at this checkpoint. [Failed run #22](https://github.com/Hjjar-AI/Aqaqeer/actions/runs/45594019652) · [Successful run #23](https://github.com/Hjjar-AI/Aqaqeer/actions/runs/45641340692).

The generic starter follow-up was checked for YAML and Python syntax, Bash parsing, cache write guards, restore precedence and local links. Hosted execution of the generic starter remains unverified.

## Backup retry reference — 29 November 2026

Aqaqeer's targeted retries on `436022e` passed Demo backup on APIs 29 and 35, interrupted export and controlled heap pressure. The export fixture now proves the write is partial before process death. The pressure fixture records live retained allocations, checks state preservation on rejection and retries after release. These are adopting-project examples for the [precondition patterns](04-emulators-and-evidence.md#prove-the-injected-boundary). [Demo retry](https://github.com/Hjjar-AI/Aqaqeer/actions/runs/46237002223) · [Recovery retry](https://github.com/Hjjar-AI/Aqaqeer/actions/runs/46237023831)

## Verification record

The kit was assembled and source-reviewed on 24 November 2026. All 16 workflows passed the checksum-verified actionlint 1.7.12 in an isolated scratch checkout. The scratch checkout also passed the tracked-source checker with a synthetic wrapper that was never invoked.

Synthetic checks covered installer preview, copy, omission, optional-workflow addition, idempotence and collision handling. They also exercised example-marker refusal, confirmed and mixed HTTP 429 failures, JVM/lint report counts, missing reports and reported errors. Local links, workflow shell syntax, Python syntax, JSON/YAML structure and active job guards were reviewed at source level.

There was no Gradle or Android test execution, APK signing, emulator operation or hosted workflow dispatch during this verification. Each adopter still needs to verify workflow registration, runner setup, real task/report paths, account permissions and the chosen device/signing profiles.

## 19. Completion and verification checklist

### Source preparation

- Every chosen workflow has a clear purpose, actual tasks and explicit prerequisites.
- Numbering/job names/inputs/defaults agree with documentation and any required-check configuration.
- YAML is parsed correctly, duplicate keys rejected, expressions/actions validated and shell/helper syntax checked.
- Local actions/scripts and `needs` dependencies resolve; external actions/tools use reviewed pins/digests.
- Permissions, trust boundaries, runner choices, timeouts, matrix size and concurrency are deliberate.
- Version behavior and output resolution match the real project.
- Secrets/private outputs cannot enter caches, broad artifacts, summaries or diagnostic error paths.
- Cleanup defaults to preview and has identity, age, retention and uncertainty handling.
- Any partial instrumentation/coverage/history scope is clearly recorded.

### Executed evidence

- Each claimed operation has an actual revision/environment/result and selected scope.
- Required package/report/media artifacts exist and can be downloaded.
- Failure, missing prerequisites, cancellation and cleanup uncertainty are represented honestly.
- Signing checks the intended certificate; distribution/update acceptance is recorded separately.
- Publication/cleanup results reflect actual remote state, including partial success.
- Human visual/accessibility, device behavior and live service integration are not inferred from syntax or compilation.

Keep remaining work in a concise plan and completed checks/limits in a verification record. Preparing this guide does not activate workflows, grant execution permission, configure keys, change versions, publish an app or delete evidence.

## 20. Official references and maintenance

Use the linked primary references when implementing or updating details. The architecture and conservative defaults here are recommendations; service features, action inputs, runner images, tool compatibility, billing and repository eligibility can change.

- [GitHub workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [GitHub manual dispatch](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)
- [GitHub trigger behavior](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow)
- [GitHub concurrency and queues](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
- [GitHub secure workflow use](https://docs.github.com/en/actions/reference/security/secure-use)
- [GITHUB_TOKEN permissions](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token)
- [GitHub secret handling](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)
- [Artifacts and retention](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts)
- [Gradle setup action](https://github.com/gradle/actions/blob/main/docs/setup-gradle.md)
- [Android command-line builds](https://developer.android.com/build/building-cmdline)
- [Android app signing](https://developer.android.com/studio/publish/app-signing)
- [APK signature inspection](https://developer.android.com/tools/apksigner)
- [APK Analyzer](https://developer.android.com/tools/apkanalyzer)
- [ADB](https://developer.android.com/tools/adb)
- [GitHub CLI Release creation](https://cli.github.com/manual/gh_release_create)
- [Workflow-run API](https://docs.github.com/en/rest/actions/workflow-runs)
- [Release API](https://docs.github.com/en/rest/releases/releases)

For a maintenance review, verify new action/tool versions against their own upstream repositories, inspect changed inputs/runtime requirements, update proposed pins deliberately, and repeat the smallest meaningful source/runtime checks. Preserve historical evidence as evidence of its actual revision, not as validation of later code.
