---
title: Kotlin Android Development - Learning Roadmap and Project Plan
created: 2026-12-25
---

# Kotlin Android Development: Learning Roadmap and Project Plan

A structured path from zero to a released Android app, using the current official stack (Kotlin-first, Jetpack Compose), followed by a plan for turning the learning into a real project. Project-neutral: keep your app's exact package names, versions and release evidence in the adopting repository.

Related: [Build and release an Android app](../library/learning-paths.md#build-and-release-an-android-app) (the release-focused path), [Java setup on Linux](build-and-toolchains/java-setup-for-android-projects-on-linux.md), [ADB and Gradle cheat sheet](build-and-toolchains/adb-and-gradle-cheat-sheet.md), [Android signing keys](signing-and-release/android-signing-keys-and-github-secrets.md). For a finished screen set, the [UI consolidation review](devices-and-ui/android-ui-consolidation-review.md) and [resilience review](devices-and-ui/native-app-resilience-review.md) are the next steps.

## Contents

- [1. Stage 0 - Environment](#1-stage-0---environment)
- [2. Stage 1 - Kotlin fundamentals](#2-stage-1---kotlin-fundamentals)
- [3. Stage 2 - First app with Jetpack Compose](#3-stage-2---first-app-with-jetpack-compose)
- [4. Stage 3 - Core Android architecture](#4-stage-3---core-android-architecture)
- [5. Stage 4 - Essential libraries](#5-stage-4---essential-libraries)
- [6. Stage 5 - Testing and quality](#6-stage-5---testing-and-quality)
- [7. Stage 6 - Turn learning into a project](#7-stage-6---turn-learning-into-a-project)
- [8. Stage 7 - Release](#8-stage-7---release)
- [9. Official resources](#9-official-resources)
- [10. Stage goal checks](#10-stage-goal-checks)
- [11. Common pitfalls in the first milestones](#11-common-pitfalls-in-the-first-milestones)

---

## 1. Stage 0 - Environment

1. **Install Android Studio** (official IDE, bundles the SDK, emulator and Gradle integration) from `developer.android.com/studio`. Check the system-requirements page first — the emulator is the hungriest part; on modest Linux boxes you will mostly test on a real device over ADB anyway.
2. **JDK**: Android Studio ships a compatible JetBrains Runtime; command-line builds need a JDK 17+ (AGP requirement for current versions — AGP 9.x as of late 2026 still requires JDK 17, and pairs with Gradle 9.x). On Linux, pin it explicitly — see [Java setup for Android projects on Linux](build-and-toolchains/java-setup-for-android-projects-on-linux.md).
3. **Understand what the toolchain is doing**: [toolchain and build preflight](build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md) explains how a build picks its JDK, SDK and wrapper — read it once so later build errors are diagnosable.
4. **First commands**: `adb devices`, `./gradlew tasks`, `./gradlew assembleDebug` — drill them in the [ADB and Gradle cheat sheet](build-and-toolchains/adb-and-gradle-cheat-sheet.md).
5. Optional but valuable: a working [VS Code](../ide/README.md) or terminal setup for reading code alongside Android Studio.

## 2. Stage 1 - Kotlin fundamentals

You do not need to master Kotlin before starting an app, but you need these before week two of any serious project:

| Topic | What to be able to do |
| --- | --- |
| Variables and types | `val` vs `var`, type inference, basic types |
| Null safety | `?`, `!!`, `?.`, `?:`, `let` — Android code is full of nullable platform types |
| Functions | Default/named arguments, extension functions, expression bodies |
| Classes and data | `data class`, `object`, `sealed class`/`sealed interface`, composition over inheritance |
| Lambdas and higher-order functions | `let`, `run`, `apply`, `also`, collections (`map`/`filter`/`groupBy`) |
| Collections | `List`/`Map`/`Set`, immutable vs mutable |
| Coroutines basics | `suspend`, `launch`/`async`, `Dispatchers` — enough to read the Stage 3 material |
| Strings and interpolation | Template strings, `buildString` |

Resources: the official Kotlin docs (`kotlinlang.org/docs/home.html`), the Kotlin track inside *Android Basics with Compose* (below), and the free Kotlin playground for snippets without project setup.

## 3. Stage 2 - First app with Jetpack Compose

**Choose Jetpack Compose, not XML layouts.** Compose is Google's declarative UI toolkit: UI is Kotlin functions driven by state, with no XML files and no `findViewById`-style wiring. XML Views remain in older codebases — learn to *read* them later, but do not start a new project on them.

**Compose is one moving target — pin the BOM and read the release notes.** Compose ships through the BOM on a rolling cadence. The current stable baseline requires **Kotlin 2.2+ and compileSdk 37.1** and makes the flexbox and grid layouts stable for the first time. As of the latest stable release, the **Value-based field APIs** (the Material 2 text field and value-based `BasicTextField`), **Material 2** as a whole, and **ConstraintLayout/MotionLayout for Compose** are deprecated — learn state-backed fields (`TextFieldState`) and current Material 3 patterns instead of patterns from older tutorials. The official release notes, not blog walkthroughs or codelab videos that lag the library, are the source of truth for what is stable today.

Start with the official first codelab: **"Create your first Android app"** ([developer.android.com/codelabs/basic-android-kotlin-compose-first-app](https://developer.android.com/codelabs/basic-android-kotlin-compose-first-app)) — it walks through creating a project from a template, the Compose Preview, and state-driven UI in a greeting-card app.

Then continue through the course structure:

1. **Unit 1 – Your first Android app**: project template, Composable functions, Preview, strings/resources.
2. **Unit 2 – Building app UI**: state (`remember`/`mutableStateOf`), state hoisting, layouts (`Column`/`Row`/`Box`), lists (`LazyColumn`), material components.
3. **Unit 3 – displaying images and architecting a multi-screen app**: Navigation Compose, ViewModels, repositories — this unit is where Stage 3 begins in earnest.

Key Compose ideas to internalize early:

- **State hoisting**: state lives as low as possible, callbacks flow down — this is the single most important Compose pattern.
- **Recomposition**: the framework re-runs composables when state changes; write side-effect-free composables and push effects into `LaunchedEffect`/`rememberCoroutineScope`.
- **One source of truth**: UI state objects held in a ViewModel, not scattered across composables.

## 4. Stage 3 - Core Android architecture

### Lifecycle and process survival

- Activity/Fragment lifecycle vs **ViewModel**: the ViewModel survives configuration changes (rotation) and holds UI state; the process can die at any time — never store required state only in memory.
- `StateFlow`/`LiveData` from ViewModel → collected in Compose with `collectAsStateWithLifecycle()`.

### Architecture pattern: MVVM (recommended default)

```
UI (Compose)  ← observes state —  ViewModel  ←  Repository  ←  Room DB / Retrofit API / DataStore
```

- **ViewModel**: screen-level state and event handlers; no Android framework references where avoidable.
- **Repository**: single source of truth per data domain; decides network-vs-cache.
- **Unidirectional data flow**: events go up (user intents), state comes down. Compose + StateFlow gives you UDF naturally.

### Asynchrony: coroutines and Flow

- All I/O off the main thread; `viewModelScope` for UI-scoped work, `Dispatchers.IO` for disk/network.
- `Flow` for streams of data (DB queries that re-emit, search-as-you-type with `debounce`).
- Structured cancellation matters: collecting flows must be lifecycle-aware or you leak work.

### Navigation

- Navigation Compose with a type-safe routes pattern (strings today, sealed-class/serialized routes in newer projects).
- Pass arguments via route patterns; hold per-screen state in that screen's ViewModel, not in the nav graph.

### Persistence ladder

1. **DataStore** (Preferences or Proto) for settings/key-value — replaces SharedPreferences.
2. **Room** for structured local data: entities, DAOs, migrations, compile-time query checks.
3. **Files/media** via scoped storage (no raw external-storage paths on modern APIs).

### Background work and entry points

- WorkManager for deferrable guaranteed work (sync, uploads).
- Notifications via the current permission model (POST_NOTIFICATIONS runtime permission on API 33+).
- Read [native UI and device checks](devices-and-ui/native-ui-and-device-checks.md) before you claim a screen is done — adaptive layouts, RTL and real-device evidence are part of "working".

## 5. Stage 4 - Essential libraries

| Need | Library | Notes |
| --- | --- | --- |
| HTTP | **Retrofit** + OkHttp | Annotation-defined interfaces; pair with kotlinx.serialization or Moshi/Gson for JSON |
| Local DB | **Room** | Compile-time verified SQL; always write migrations, never `fallbackToDestructiveMigration` in production data |
| Dependency injection | **Hilt** | `@HiltViewModel`, `@Inject` — removes manual service-locator boilerplate |
| Image loading | **Coil** | Kotlin-first, Compose-native (`AsyncImage`) |
| Key-value store | **DataStore** | Replaces SharedPreferences; suspend APIs |
| Async | **kotlinx-coroutines** + **kotlinx-coroutines-flow** | Already in every project, but learn `Flow` operators deliberately |
| Serialization | **kotlinx.serialization** | Works with Retrofit converters; multiplatform-friendly |

Learn **Hilt after** you feel the pain of manual dependency passing — introducing it before a second screen exists is premature.

## 6. Stage 5 - Testing and quality

- **Unit tests**: JUnit4/5 + kotlinx-coroutines-test for ViewModels and repositories; mock only at boundaries (Mockk or fakes — prefer fakes).
- **State-flow tests**: `Turbine` makes Flow assertions readable.
- **Compose UI tests**: `createComposeRule()`, semantics selectors (`onNodeWithText`), test state output not implementation.
- **Instrumented/Espresso**: keep to the few flows that need a real device; the emulator is slow — prefer a device over ADB ([install on a device](devices-and-ui/install-on-a-device.md)).
- **Static checks**: Android Lint + (optionally) detekt in Gradle; run them in CI.
- **Gradle hygiene**: understand build variants, build caches and failure triage — [build and cache troubleshooting](build-and-toolchains/build-cache-troubleshooting.md).
- For a reusable test-suite prompt pattern, see the repository's [android test suite task](../agent-workflows/prompts/programming/android-test-suite-task.md) (agent-workflows example).

## 7. Stage 6 - Turn learning into a project

Learning sticks when it serves a real app. Convert the generic roadmap into a project plan:

### 7.1 Pick one small, honest idea

Good first projects: to-do list with local data, flashcards/quiz viewer, personal finance tracker, field-data collection form. Bad first projects: anything requiring a backend you have not built, social features, or real-time sync for v1.

Write a one-paragraph scope: *who uses it, what data it stores, what "done" means for v1* — the pattern in [pre-project checklist](../vibe-coding/pre-project-checklist.md) applies directly.

### 7.2 Milestone plan

| Milestone | Scope | Proof |
| --- | --- | --- |
| **M0 – Skeleton** | Project builds; one screen renders on a real device | `assembleDebug` + screenshot on device |
| **M1 – Single-screen MVP** | One flow, local persistence (Room or DataStore), state in ViewModel | Unit tests for the ViewModel pass |
| **M2 – Multi-screen** | Navigation, 2–3 screens, repository layer | Compose UI test for the main flow |
| **M3 – Hardening** | Error/empty/loading states, offline behavior, permission handling | Lint clean; failure-path tests |
| **M4 – Release candidate** | Release build, signing, versioning | Signed bundle installed as an update (see Stage 7) |

### 7.3 Repo discipline from day one

- Git from the first commit; conventional commit messages ([commit messages and pull requests](../git/commit-messages-and-pull-requests.md)).
- `.gitignore` for `local.properties`, keystores and `.gradle/` — never commit signing keys ([signing keys guide](signing-and-release/android-signing-keys-and-github-secrets.md)).
- Record exact commands and versions in the project's README; this roadmap stays project-neutral on purpose.

### 7.4 When to bring in an agent-assisted workflow

If using AI assistance: plan before the first prompt ([pre-project checklist](../vibe-coding/pre-project-checklist.md)), review generated code ([review checklist](../vibe-coding/review-checklist.md)), and treat failing tests with the [test-failure method](../vibe-coding/test-failure-method.md). Generated code still has to pass the Stage 5 gates.

## 8. Stage 7 - Release

The release machinery already exists in this library — follow it rather than reinventing it:

1. [Android signing keys and GitHub secrets](signing-and-release/android-signing-keys-and-github-secrets.md) — create and protect the keystore, wire CI secrets.
2. [Release automation reference](signing-and-release/release-automation-reference.md) and the [Android workflow kit](../git/github-actions/android-kit/README.md) — tagged builds producing signed artifacts.
3. [Compatibility planning](compatibility/README.md) — choose `minSdk`/`targetSdk` deliberately and verify the supported range.
4. [Install on a device](devices-and-ui/install-on-a-device.md) — prove the signed build installs and upgrades over the previous one.
5. Distribution decisions (Play Store vs direct APK vs internal track) live with the adopting project; keep the evidence (version code, cert SHA-256, test results) in its release record.

## 9. Official resources

| Resource | Use it for |
| --- | --- |
| Android Basics with Compose course (`developer.android.com/courses/android-basics-compose/course`) | The structured beginner path — do it in order |
| "Create your first Android app" codelab | First hands-on project |
| "Learn Kotlin for Android" campaign page | Kotlin-for-Android overview |
| Kotlin docs (`kotlinlang.org/docs/home.html`) | Language reference |
| "Now in Android" (GitHub, Android samples) | Production-grade architecture reference once M2 is done |
| "Pokedex Compose" / Sunflower samples | Smaller Compose reference apps |
| Android developer guides: Architecture, Navigation, Room, Coroutines | Per-topic depth as each milestone needs it |

## 10. Stage goal checks

- **Stage 1**: you can read and write null-safe Kotlin with lambdas and data classes without looking up syntax every line.
- **Stage 2**: the codelab app runs, and you can explain state hoisting on a whiteboard.
- **Stage 3**: you can say where state lives for any screen, and why rotation does not lose it.
- **Stage 4**: your app fetches or stores data through a repository with Hilt providing dependencies.
- **Stage 5**: `gradlew test` covers your ViewModels and one Compose UI test exists.
- **Stage 6**: milestone M1 is shipped with its proof recorded.
- **Stage 7**: a tagged commit produces a signed artifact you have installed as an upgrade on a real device.

## 11. Common pitfalls in the first milestones

The mistakes that waste the most days in stages 0–6, and the fix for each:

- **Premature injection.** Adding Hilt before the second screen exists shows "plumbing is ready" while hiding the actual dependency problem. Add Hilt when the second screen exists; before that, manual construction is clearer and cheaper.
- **State in `remember`.** Anything that must survive rotation or language switch lives in the ViewModel; `remember` is for view-only state. If a screen keeps losing its input on rotation, that is the bug, not the ViewModel.
- **I/O on the main thread.** Network and disk I/O freeze animations and can trip ANRs. Use `viewModelScope` with `Dispatchers.IO` for I/O; keep the main thread for rendering.
- **Skipping error/empty/loading states.** Every list has three states; ship them with the screen, not in hardening. A failed load must never look like an empty list.
- **One big composable with 40 parameters.** A composable that needs "too many parameters" is telling you its sub-composables own different state — split by concern, hoist state, pass callbacks.
- **Hardcoded strings.** Every user-facing string in `strings.xml` from the first screen, then switch locales as a test. Hardcoded English is invisible until the second locale exists — and RTL flips layout direction silently.
- **No `@Preview`.** One `@Preview` per screen, with theme and device variants, is the fastest way to catch layout problems before a device is even plugged in.
- **Storing business state in the saved-state bundle.** The bundle is for navigation metadata; keep business data and anything sensitive in the ViewModel. The ViewModel survives recreation without serializing it.
- **No migration strategy.** When adding a column or a table (M2), add a Room migration before shipping data. `fallbackToDestructiveMigration` in production loses user data silently.
- **DataStore without reading it first.** DataStore's async suspend APIs are different in feel; read the official migration guide before porting from SharedPreferences.
- **Too many libraries before M1.** Every dependency adds Gradle surface, build time and maintenance. Add a library when a milestone needs it, not when a tutorial suggests it.
- **Testing the happy path only.** A ViewModel test for "loading → error → retry" is worth more than ten assertions for the happy path. Include the empty and slow states in every flow test.
- **Skipping static checks before commit.** Lint/`detekt` in CI catches the issues that survive code review; a failed lint is cheaper to fix than a crash from an unguarded path.
- **Claiming the UI is done without RTL and large-font checks.** Adaptive layouts, RTL and real-device evidence are part of "working" — the [native UI and device checks](devices-and-ui/native-ui-and-device-checks.md) cover the gate.
