# Diagnose Android build and cache failures

1. Capture the first failing task, error and exact variant. Resolve the effective wrapper, JDK, SDK, Gradle user home, workspace output, account and launcher before interpreting generated files. [Android toolchains](android-toolchains-shared-sdks-and-gradle-caches.md)
2. For unresolved declarations that are present in source, compare package, source set, generated symbols and compiled metadata for the selected module. In an authorized scratch or isolated build, try one targeted non-incremental compilation when the evidence points to incremental state. Keep the same source and variant so the result separates code changes from cache state. [Kotlin compiler and cache documentation](https://kotlinlang.org/docs/gradle-compilation-and-caches.html)
3. For KSP or daemon problems, identify the failing process, JVM and lookup/output directory. A JVM access error and a corrupt generated-state error are different diagnoses. Match any worker flags to the process that needs them. Before quarantining a cache, confirm the exact directory is generated and isolated, that writers have stopped, and that commands will use the intended workspace.
4. Rerun only the check needed to distinguish the failure. Preserve the original log, generated-state path, toolchain diagnosis and unresolved risks. Keep packaging, signing, and real-device acceptance separately identifiable.

ShiftReport records historical Kotlin metadata and KSP cases as worked evidence, including a proposed recovery with its execution status. Match the linked case to the actual toolchain before borrowing flags or paths. (Examples: ShiftReport and Mukhtabir.)

<a id="source-build-and-ksp-troubleshooting"></a>

<a id="source-build-and-ksp-troubleshooting--android---build-and-ksp-troubleshooting"></a>

## Android - Build and KSP Troubleshooting

[Android guides](../README.md) · [Preflight](android-toolchains-shared-sdks-and-gradle-caches.md#source-toolchain-and-build-preflight) · [Caches](android-toolchains-shared-sdks-and-gradle-caches.md#source-gradle-caches-across-linux-accounts)

Locate the failing stage before changing settings: launcher validation, wrapper download, dependency resolution, Gradle configuration, code generation, compilation, packaging, signature verification, installation, or runtime. Supplied logs authorize analysis; follow the project's separate rules for reruns.

<a id="source-build-and-ksp-troubleshooting--common-distinctions"></a>

### Common distinctions

| Symptom | Focused next step |
| --- | --- |
| Wrapper downloads despite system Gradle | Confirm the selected user home, wrapper distribution pin, and supported custom installation selection |
| POM cached but offline resolution fails | Check the exact JAR/AAR, transitives, repository metadata, and cache-format compatibility |
| Cache/daemon/output permission denied | Inspect the exact failing path, owner, traversal and ACLs; isolate private writes |
| Seed validation fails even for `--stop` | Custom launcher stopped before Gradle; no daemon-stop or compile result follows |
| Configuration cache cannot serialize a script object | Inspect task closures/providers capturing script state; source project export code uses artifact providers and built-in rename operations |
| Configuration cache invalidated after version-counter change | Expected input change can cause recalculation; distinguish invalidation from corruption |
| `libsqlcipher.so` cannot be stripped, packaged as-is | Check actual task outcome; that warning alone is not a failed package |
| Newer-Gradle deprecation warning under a pinned release | Inspect warning context; do not upgrade toolchains merely to silence it |
| Android update signature mismatch | Compare actual old/new APK certificates; cache deletion will not align keys |

<a id="source-build-and-ksp-troubleshooting--ksp-reflection-access-to-filteroutputstreamout"></a>

### KSP reflection access to `FilterOutputStream.out`

The source project had `InaccessibleObjectException` for unopened `java.io`. Its documented targeted setting was:

```properties
kotlin.daemon.jvmargs=--add-opens=java.base/java.io=ALL-UNNAMED
```

This configures the **Kotlin daemon**, where that affected KSP run executed. Do not assume adding an option to an unrelated JVM fixes it, and do not apply this workaround to every build. Confirm the stack, installed plugin versions, execution strategy, and existing JVM arguments. Preserve existing arguments when adapting the setting. A prior successful build on the affected source does not prove a newer source revision passes. [Kotlin daemon argument guidance](https://kotlinlang.org/docs/gradle-compilation-and-caches.html).

<a id="source-build-and-ksp-troubleshooting--ksp-lookup-cache-read-failure"></a>

### KSP lookup-cache read failure

The source report recorded `NegativeArraySizeException` through `IOUtil.readString`, `LookupSymbolExternalizer`, or `FileToSymbolsMap`. The underlying cause was not proven; do not label every such exception “cache corruption”.

1. Keep the complete trace, exact generated-output path, source revision, and compiler/plugin versions.
2. Check no writer uses the affected account/checkout output. Do not stop unrelated work.
3. With authorization, quarantine only that generated `app/kspCaches/debug` directory to a fresh sibling; preserve it for diagnosis.
4. Retry the smallest authorized task with the project's version-preserving options. Do not erase dependency caches, another user's output, Android app data, or the entire shared installation.

Disabling Kotlin/KSP incremental processing appeared in specific later source-project build receipts. Treat it as a bounded diagnostic choice requiring the actual version's supported properties, not a global cure. [KSP incremental processing](https://kotlinlang.org/docs/ksp-incremental.html).

<a id="source-build-and-ksp-troubleshooting--resource-and-source-errors"></a>

### Resource and source errors

Read the first relevant diagnostic and trace actual callers/imports/resources. Preserve bilingual resource parity, escaped XML strings, Compose experimental opt-ins, accessible serialization companions, nullable/fractional contract fields, and compatible Kotlin/KSP versions. Do not invent an API to make a compiler error disappear. No static string/delimiter check establishes Kotlin compilation.

<a id="source-build-and-ksp-troubleshooting--before-retrying"></a>

### Before retrying

Recheck machine activity and RAM, retain durable downloads, and capture one local log/exit status. Do not regenerate customized wrappers, force-refresh dependencies, change versions, or run broad “clean everything” commands without an evidenced reason and the required scope.

Source trail: [extraction map](../../library/guide-sources-and-checks.md#historical-project-extraction), primarily ShiftReport's build/troubleshooting guides, with Mukhtabir and Lects toolchain boundaries. No workaround was applied or executed here.

<!-- Original source metadata
---
title: Android - Build and KSP Troubleshooting
---
-->

## Lessons from a coordinated toolchain upgrade

These are observations from one project (AGP 8.13.2, Gradle 8.14.8, Kotlin 2.4.21, Hilt 2.58), not a recommended set. Check current compatibility tables first.

- Upgrade Kotlin, KSP, the Compose compiler, Room and Hilt as one reviewed change.
- Hilt's Java processor can reject newer Kotlin metadata; the project added a processor-only `kotlin-metadata-jvm` dependency.
- A Compose lint detector crashed until the Compose BOM was raised. The detector was not disabled.
- Newer Kotlin may need a newer R8 than the one bundled with AGP.
- `compileDebugSources` can omit Hilt's final Java step; run `hiltJavaCompileDebug` as well in compile-only checks.
- Different Gradle versions write different dependency metadata formats. Never merge them by hand.
- Before sharing an APK, check signer and version code with `apksigner verify --print-certs` and `aapt dump badging`, and 16 KB ZIP alignment with `zipalign -c -P 16 4`.

*From ShiftReport documents supplied on 23 December 2026; not re-tested here.*
