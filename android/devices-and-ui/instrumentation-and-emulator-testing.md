# Instrumentation and emulator testing

## Isolate the test app

Give test runs their own application ID and FileProvider authority, so databases, preferences, keystore and background work cannot touch the installed app. Disable automatic version increments. Use synthetic data and intercepted HTTP; keep hardware, live-service and private-file probes opt-in.

## Keep a reviewed inventory

- List the selected test methods and the excluded ones, each exclusion with a reason. Fail planning on unknown, duplicate or unreviewed new methods.
- Run large sets in deterministic batches with a limit on parallel emulators.
- Count failures, errors and skips from the JUnit XML. A skip, timeout or missing result is not a pass. Do not retry a failed case automatically.
- Count method definitions separately from repeated runs across API levels.
- Build the APKs once and verify their checksums before and after installing on each emulator.

## Prove that the screen is visible

A live process, a populated view hierarchy or a successful screenshot command does not show that text was drawn. Check for contrasting pixels inside the expected heading bounds, and make sure a uniform background fails. For large-text checks, require the measured heading to grow and the two images to differ.

## Old and optimized builds

- Compare minified and unminified builds of the same source when a crash looks like shrinking. Retrace with the mapping from that exact build.
- On API 23, `captureToImage` is unavailable (it needs API 26); use a window screenshot.
- Use camelCase device test names: names with spaces can produce invalid coroutine class names for the dexer.

Two emulator quirks reported by one project:

- On API 24, install with `adb install --no-streaming` if a streamed install fails.
- The `heap-size` input of `ReactiveCircus/android-emulator-runner` writes `hw.heapSize` to the AVD configuration, which the project found the emulator ignored. It used `vm.heapSize`; an API 35 guest could also need `dalvik.vm.heapgrowthlimit`. Read the heap value inside the guest before trusting either setting.

## Make cleanup run

Test the failure path of device-test scripts. In one project (Aqaqeer) an undefined variable stopped the `finally` block, leaving a credential file on the phone and test messages in the group. Make the device serial and workstation paths parameters.

## Coverage and mutation

Keep JaCoCo coverage and a few deliberate-defect (mutation) checks as opt-in jobs. Only an observed test failure kills a mutant: compile errors, missing reports and timeouts fail the job. Ordinary builds stay uninstrumented.

## Real devices and providers

Controlled callbacks do not prove URI permission grants; try the system file picker with a dummy file. TalkBack, real keyboards, folding, printing, biometrics and two-phone sync need manual checks that record the model, API level and settings.

*From project documents supplied on 23 December 2026; not re-tested here.*

[Android index](../README.md)

## Baseline Profile generation

Keep generation opt-in and outside ordinary builds, release signing and version reservations. Drive deterministic journeys (startup, browsing, search, section switching, a detail screen) with public or demo data, and check that each reaches its screen. Ship profiles from the real variant's journeys, confirm the profile is inside the artifact and keep it with its source and regeneration instructions. Generation is not a speed measurement.

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*
