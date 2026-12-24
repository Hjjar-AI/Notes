# Plan and build for an older Android API

[Android compatibility index](README.md)

- [1. Decide first: should you lower `minSdk`?](#1-decide-first-should-you-lower-minsdk)
- [2. The process in phases](#2-the-process-in-phases)
- [3. Phase 0: inventory and discovery](#3-phase-0-inventory-and-discovery)
- [4. Phase 1: build configuration](#4-phase-1-build-configuration)
- [5. Dependencies and their own floors](#5-dependencies-and-their-own-floors)
- [Appendix C: severity rubric](#appendix-c-severity-rubric)
- [Appendix F: Android version map](#appendix-f-android-version-map)

## 1. Decide first: should you lower `minSdk`?

Lowering `minSdk` is a long-term cost, not a one-off task. Every new feature afterwards needs an old-version check, every release needs old-device testing, and the oldest devices have the fewest security fixes.

### 1.1 Questions to answer before you start

| Question | Why it matters |
|---|---|
| Who exactly needs the older version, and how many of them? | Use Play Console statistics, your own analytics, or direct user requests. Do not guess. |
| Is the need a hard requirement (a customer fleet, a regulated device) or a nice-to-have? | Hard requirements justify more cost. |
| What is the lowest version your dependencies allow? | If a key library needs API 23, API 21 is impossible without replacing it ([Part 5](#5-dependencies-and-their-own-floors)). |
| What does the older range cost in security? | Old devices stop receiving patches. State this to users and in your threat model. |
| Can the older users be served another way (a separate legacy build, a web app)? | A separate flavor is sometimes cheaper than a permanent compromise. |
| Who will test and maintain it? | Without a real old device and CI job, support will silently rot. |

### 1.2 Pick the target level on purpose

Each level removes or adds a set of blockers. Going one level lower is not always a small step.

| Lowering to | What you give up or must fix (typical) |
|---|---|
| API 24 (Android 7.0) | Mostly `java.time`/Base64-style API 26 problems, API 26+ crypto names, adaptive icons, notification channels, font features |
| API 23 (Android 6.0) | All of the above, plus API 24 items: `LocaleList`, `registerDefaultNetworkCallback`, `android.icu`, `BOOT_COUNT`, `Map`/`Collection` default methods, and signing must include the v1 scheme |
| API 21 (Android 5.0) | All of the above, plus runtime-permission model absence (no runtime prompts below 23), keystore AES/HMAC absence (below 23), different background scheduling with releases that support 21–22, and dependency floors such as WorkManager 2.11 |
| Below 21 | Treat as a different project: no native multidex, vector drawables rasterize, many libraries unsupported |

Rule of thumb: **go to the lowest level a real user group needs, and no lower.**

### 1.3 Go or no-go

Proceed only if all of these are true:

- There is a named user group or requirement.
- The manifest merger shows no dependency blocking the target ([Part 5](#5-dependencies-and-their-own-floors)).
- You can run the smoke tests on at least one real device at or near the target level.
- You accept the maintenance and security trade-off, and have written it down.

## 2. The process in phases

| Phase | Goal | Output |
|---|---|---|
| 0. Inventory | Know every blocker before changing anything | Findings list ranked by severity |
| 1. Build config | Lower `minSdk`, enable desugaring, find library conflicts | A project that builds at the new floor |
| 2. Blockers | Fix everything that crashes or breaks a feature | Version-gated helpers plus tests |
| 3. Behaviour | Fix everything that works but behaves wrongly or insecurely | Fixed behaviour, documented trade-offs |
| 4. Tests and CI | Prove it on the oldest supported version | A CI job at the floor, a device smoke list |
| 5. Signing and release | Make sure the APK installs and verifies on old devices | Verified signed artifact |
| 6. Docs and rollout | Update every statement of the support policy | Updated docs, notices, release notes |
| 7. Maintain | Keep the floor working | Lint in CI, review checklist, periodic review |

Keep the work in several small pull requests ([Part 15.4](verification-and-rollout.md#154-pull-request-plan)). Do not mix this with feature work.

## 3. Phase 0: inventory and discovery

Do this before touching `minSdk`. The goal is a complete, ranked list.

### 3.1 Static audit steps

1. **Record the current state.** Current `minSdk`, `targetSdk`, `compileSdk`, AGP, Kotlin, Java level, and every dependency version.
2. **Lower `minSdk` on a scratch branch** and run the manifest merge ([Part 5](#5-dependencies-and-their-own-floors)). It names any library that blocks you.
3. **Run lint at the new floor.** `NewApi` errors list platform calls that do not exist at the floor. Fix nothing yet; collect them.
4. **Grep for what lint misses** ([Part 3.2](#32-what-lint-does-not-catch)).
5. **Read every `values-vNN`, `drawable-vNN` and `mipmap-anydpi-vNN` folder.** Resource qualifiers show what the project already gates.
6. **Read build, signing and CI scripts** for hard-coded API levels, adb commands and expectations ([Part 14.5](verification-and-rollout.md#145-ci-and-helper-scripts)).
7. **Read test code and fixtures.** Tests often call the same blocked APIs directly.
8. **List documents and policy files** that state the supported version ([Part 15.1](verification-and-rollout.md#151-update-every-statement-of-the-support-policy)).

### 3.2 What lint does not catch

Lint checks method and class references against the API database. It does **not** reliably catch:

| Gap | Example |
|---|---|
| Algorithm names passed as strings | `SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")` throws only at runtime on old versions |
| Setting keys and constants that get inlined | A `Settings.Global` key that exists only on newer versions |
| Behaviour differences between versions | Different provider, buffering, line breaking, Unicode data |
| Platform default methods on Java interfaces called from Kotlin | `Map.putIfAbsent`, `getOrDefault`, `removeIf` before API 24 (unless desugared) |
| Class verification and inlining problems | A gated call in a lambda that old devices still verify |
| Resource attributes used in the wrong qualifier folder | A theme attribute only valid on a newer version |
| Manifest or script assumptions | A CI script that calls a shell command missing on old images |
| Library behaviour | A library switching implementation by API level |

Grep for these patterns in addition to lint:

```bash
# crypto and algorithm names
grep -rnE "getInstance\(\"[A-Za-z0-9/_-]+\"" src/
# new framework areas commonly gated at 24 and 26
grep -rnE "java\.time|java\.util\.Base64|java\.nio\.file|android\.icu|LocaleList|registerDefaultNetworkCallback" src/
grep -rnE "areAnimatorsEnabled|BOOT_COUNT|FontVariation|NotificationChannel|AdaptiveIcon|Typeface\.Builder" src/
# Java default methods on Kotlin collections
grep -rnE "putIfAbsent|computeIfAbsent|computeIfPresent|\.merge\(|\.removeIf|\.stream\(\)|\.replaceAll\(" src/
```

### 3.3 Rank findings

Give every finding a severity ([Appendix C](#appendix-c-severity-rubric)) and an effort estimate. Typical order:

1. Crashes on launch or first screen.
2. Broken core flows (login, unlock, data import and export).
3. Security regressions (weaker crypto, exposed secrets).
4. Wrong behaviour that users notice (fonts, layout, formatting).
5. Test, CI and documentation updates.
6. Polish.

## 4. Phase 1: build configuration

### 4.1 Lower `minSdk`

```kotlin
// app/build.gradle.kts
android {
    defaultConfig {
        minSdk = 23
    }
}
```

If your CI scripts read `minSdk` with a regular expression, keep the literal one-line form they expect, and update the scripts only deliberately.

### 4.2 Enable core library desugaring

Desugaring lets older Android run newer Java library classes by bundling them (for example `java.time`, `java.util.function`, streams, and in recent versions `java.util.Base64`).

```kotlin
android {
    compileOptions {
        isCoreLibraryDesugaringEnabled = true
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:<latest 2.x>")
}
```

Notes:

- Check the current supported-API table in the Android documentation before relying on a class. **VERIFY** each class you use. Some Java APIs are supported only in part. [Android desugaring support](https://developer.android.com/studio/write/java8-support)
- Use the newest compatible 2.x version. Some APIs (for example `java.util.Base64`) arrived in later 2.x releases.
- Desugaring increases APK size and adds notices and scanner entries. Add the library to your dependency inventory.
- Desugared `java.time` carries its own time zone database. Do not mix it with platform `TimeZone`/`Calendar` for the same value.
- Instrumented tests may need the same desugaring applied to the test APK. **VERIFY** for your AGP version.

### 4.3 Multidex, vector drawables and native libraries

| Topic | At API 21 and above | Below API 21 |
|---|---|---|
| Multidex | Built in (ART) | Needs the multidex library |
| Vector drawables | Framework support (some features need later levels, see [9.1](runtime-and-data.md#91-drawables-and-icons)) | Build tools rasterize or you use the support library |
| Native libraries | Fine | Fine |

Since API 23, uncompressed native libraries can be loaded directly from the APK. AGP uses this by default for `minSdk` 23 and above. If a device fails to load a native library, you can fall back to legacy packaging (`packaging { jniLibs { useLegacyPackaging = true } }`) at the cost of APK size.

### 4.4 ABIs

Older phones are mostly 32-bit ARM (`armeabi-v7a`), some are 64-bit (`arm64-v8a`), and a few are x86. Keep `armeabi-v7a` in your ABI list. The 16 KB page-size requirement applies only to 64-bit libraries.

### 4.5 Do not raise `targetSdk` by accident

Lowering `minSdk` does not require changing `targetSdk`. Changing both in one pull request hides which change caused which problem.

## 5. Dependencies and their own floors

Each library declares its own `minSdk`. If it is higher than yours, the build fails at manifest merge.

### 5.1 Find the blockers

```bash
./gradlew :app:processDebugMainManifest
```

The error names the library and its floor, for example `uses-sdk:minSdkVersion 23 cannot be smaller than version 24 declared in library [...]`.

### 5.2 Choose a strategy per blocker

| Strategy | When to use |
|---|---|
| Pin an older version of the library | The older version still has the features and security fixes you need |
| Replace the library | An alternative supports your floor |
| Keep the library, raise your floor | The library is essential and the older users are not |
| Replace with your own small code | The need is tiny (for example a single helper) |
| Use a compatibility artifact | Some libraries ship a compat sibling that supports older versions |

Check pinned versions for known vulnerabilities after pinning. Old versions may be end-of-life.

### 5.3 Libraries whose floors commonly matter

Floors rise over time and differ per version. **VERIFY** the current numbers. As a guide, many current AndroidX libraries (UI toolkits, lifecycle, activity, work, data storage, database layers) and encrypted-database libraries sit at API 23, which is why API 23 is often the practical lowest floor. WorkManager 2.11 raised its floor from API 21 to 23. [WorkManager release notes](https://developer.android.com/jetpack/androidx/releases/work/)

## Appendix C: severity rubric

| Severity | Definition | Examples |
|---|---|---|
| Blocker | Crash, install failure, or a core flow broken at the floor | Missing class at launch, missing algorithm, no v1 signature |
| High | Data loss, security weakness, or major flow broken in some cases | Secrets on clipboard, wrong fallback output, key loss without recovery |
| Medium | Feature works but looks or behaves wrongly | Font weights, line breaks, keyboard overlap |
| Low | Cosmetic or rare | Splash size, rare Unicode differences |
| Process | Docs, CI, policy, notices | Matrix, counts, licence inventory |

## Appendix F: Android version map

| API | Version | API | Version |
|---|---|---|---|
| 21 | 5.0 | 30 | 11 |
| 22 | 5.1 | 31 | 12 |
| 23 | 6.0 | 32 | 12L |
| 24 | 7.0 | 33 | 13 |
| 25 | 7.1 | 34 | 14 |
| 26 | 8.0 | 35 | 15 |
| 27 | 8.1 | 36 | 16 |
| 28 | 9 | | |
| 29 | 10 | | |
