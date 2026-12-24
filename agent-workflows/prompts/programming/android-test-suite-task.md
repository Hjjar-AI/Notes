# Android test suite task

Android test-suite task (Codex agent). Scope: WHOLE APP. Unit + instrumented. Physical phone only, no emulator.
GOAL: Create a comprehensive test suite across the entire app, compile + run it on the connected device, fix failures, and report.
0. BEFORE WRITING TESTS — inspect the repo and confirm choices with me:
   - Mocking lib (MockK vs Mockito) → detect what's already used; if ambiguous, propose one with a one-line rationale and ASK.
   - DI framework (Hilt / Koin / manual) → detect setup so tests use the correct test rules/builders; if unclear, ASK.
   - Lint tooling (./gradlew lint only, or also detekt/ktlint) → detect what's configured; if unclear, ASK.
     Wait for my answers before proceeding.
1. GENERATE tests:
   - Unit → src/test/ (JUnit, chosen mock lib, Robolectric/Coroutines/Flow/Turbine as needed)
   - Instrumented → src/androidTest/ (Espresso + Compose UI test) on the connected phone via ADB
   - Cover ALL layers and tricky paths: happy paths, edge cases, error paths, boundaries, coroutines/flows, DI, network, DB, serialization — every public class/method in scope.
   - Do not modify production code. If a real bug is found: report it, and apply a minimal fix ONLY if required to make the test pass, then continue.
2. COMPILE + RUN in ONE batch (never per-file/per-module):
   ./gradlew --continue test connectedAndroidTest
   If failures occur, fix test-side issues (or minimal prod fix per above), then RE-RUN ONLY THE FAILED PART (e.g. --tests / -Pandroid.testInstrumentationRunnerArguments.class=...) — not the whole batch — until green. Use the single batch only for the initial full run.
3. LINT: OFF during development. When the entire suite is green AND everything else is finished, STOP and ask me for explicit permission before running the final lint batch. Do not run lint unprompted.
CONSTRAINTS:
- No emulator; target the connected physical device.
- Report special notes only: skips/waivers, anything unusual.
