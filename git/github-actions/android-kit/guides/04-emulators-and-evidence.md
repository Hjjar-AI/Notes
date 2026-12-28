# Emulators, instrumentation and evidence

- [11. Emulator evidence and device ownership](#11-emulator-evidence-and-device-ownership)
- [12. Artifacts, summaries and provenance](#12-artifacts-summaries-and-provenance)

## Define the question and the evidence

| Gate | What a pass means | What remains outside the gate |
| --- | --- | --- |
| Startup smoke | Selected APK installs and exposes the configured app-owned visible marker | Broader feature and accessibility coverage |
| Capture review | Media shows expected localized state, layout and timing for inspected paths | Assertions and keyboard/screen-reader outcomes without a separate check |
| Offline instrumentation | Exact allowlisted methods or classes ran with matching results in the chosen API/variant | Live account, backend and cross-device behavior |
| Upgrade acceptance | Verified signed update over representative existing installation and state | Fresh install, recovery and rollout for other channels |

Workflow 07 provides the first gate. It chooses lower, upper or both configured emulator APIs. The optional PNG contains app UI, so set `emulator.screenshot=true` only with synthetic data. The default retains structured evidence. Add independent media and instrumentation phases only when that evidence answers a concrete question.

## Select a defensible API matrix

Choose the lower API for the oldest meaningful supported environment with a viable CI image. Select the upper API for current platform behavior or another explicit target. Install a supported ABI or universal APK. Choose Google APIs or Play image only if the app needs it and the target runner/job owns that setup. For locale checks, choose an exact marker per locale and record which locale the app used. An app need not declare an Internet permission to be interesting. Prefer its actual local/demo graph and a distinctive, stable visible label.

Run the default two APIs serially, then rerun only affected entries after a narrow failure. Record independent results from each API. Distinguish system-image setup, boot, deploy, test launch, assertion failure and cleanup. A task limited by host prerequisites did not reach the next Android gate. Keep the other API’s result if the subsequent code/configuration change cannot affect it.

## Cache images, recreate devices

Workflow 07 caches only `$ANDROID_HOME/system-images/android-API/default/x86_64` through the shared image-cache action. Exact keys include runner OS/architecture and the API/target/image architecture. There is no cross-image fallback. Successful default-branch runs save only when `ANDROID_CI_WRITE_CACHE=true`; other runs restore only. The installer automatically includes this shared action when optional workflow 07 is selected.

The first successful run populates each image cache. Missing or evicted entries download normally. The emulator runner still checks SDK metadata and can install missing tools; a restored image does not make setup offline. An SDK log showing “Fetching remote repository” alone is not proof that the full image or platform was downloaded. Inspect package installation lines and timings.

No AVD directory, writable userdata, snapshots or app data is cached. `force-avd-creation: 'true'` and `-no-snapshot` preserve fresh-device startup and recovery semantics. Adapt the exact package path and key together if choosing Google APIs, Play images or another ABI. Bump the image-cache key generation when intentionally refreshing a saved package. Keep SDK packages separate from the emulator executable and from dependency caches; avoid uploading the entire Android SDK or preinstalled runner tools by default. See [shared cache limits](02-workflow-design.md#make-cache-hits-useful).

## Own the disposable emulator

Each ADB operation in the smoke helper uses the fixed hosted serial after checking the only attached device, AVD name, expected API, emulator identity, full boot and Android user. Verify the package was absent and compare the installed base APK bytes with the build receipt. Confirm that the app component launches and the hierarchy exposes the exact configured marker on a node owned by that package. The screenshot is optional. The helper stores a sanitized result instead of raw hierarchy or logcat.

The helper asks the emulator to disable Wi-Fi/mobile data and checks those setting values. This is device-state evidence. Strict network isolation needs an independent networking policy or an app with no Internet permission. Fixture credentials and live endpoints should be absent from the job. The finalizer rechecks identity and installed bytes before uninstalling. If install or cleanup becomes ambiguous, report that state and rely on owned ephemeral teardown. Do not adapt the same behavior to a shared workstation, physical device or persistent runner without a separate ownership contract. [Android Debug Bridge](https://developer.android.com/tools/adb).

## Add instrumentation one phase at a time

1. Prefer an explicit synthetic flavor or configurable test fixtures with deterministic servers and no live account requirements. Keep private connections out of Gradle properties, environment, screenshots and output.
2. Identify the app APK, optional instrumentation APK and instrumentation runner. Build the exact variant and validate both target IDs and package/signing relationships. A test APK built successfully has only passed packaging.
3. Start with one bounded offline class or method on one API to establish install, launch and result transport. Configure execution hooks to emit stable identifiers and counts. Set job, subprocess and case timeouts separately.
4. Expand selected cases into a versioned manifest. Keep declared, selected, executed, passed, failed, skipped, interrupted and unobserved counts separate. Confirm exact case outcomes and expected completion status. Empty results must never look green.
5. Retain assertion-time evidence for difficult UI failures, with a separate capture phase when useful. Do not start competing UI automation during instrumentation. Preserve redacted partial output if ADB is interrupted.
6. Keep permission checks, installed package identity, process/UID ownership and cleanup receipts. If testing upgrades, install the approved previous version on a dedicated fixture, independently confirm its identity, and prove retained state after the update.

For older ADB transports, lengthy method filters may exceed shell-command limits. Begin with small batches or a reviewed bounded device-side selector with a unique path and cleanup. If the launch times out, preserve partial stdout/stderr and the exact phase. A missing result cannot determine whether cases began. [Android command-line testing](https://developer.android.com/studio/test/command-line).

### Plan selections before Android work

When adding instrumentation batches, resolve exact allowlisted selectors in a lightweight planning step before SDK setup, APK packaging, KVM changes or emulator launch. Reject unknown or duplicate selectors. Pass the validated selection or its stable identity to execution so planning and execution cannot silently select different cases.

| Selection or result | Expected disposition |
| --- | --- |
| An enabled default or full batch selects zero | Fail planning before Android setup. |
| A valid targeted retry has no matches in one batch | Record zero selected and zero executed. Skip Android setup for that batch. |
| A nonempty batch has missing, skipped, interrupted or incomplete case results | Keep the unverified cases open. Reconcile the report against the exact selection. |

A targeted request must still select work somewhere. Record which other APIs or flavors share its selector and will rerun. This contract applies when the adopter adds instrumentation selection to startup workflow 07.

### Observe resource preconditions

For memory or storage scenarios, record the application process's effective heap limit, relevant observed memory use, available workspace and fixture size before the expensive phase. Emulator configuration alone does not prove the running process received the requested resources. Separate a missing precondition from an application failure, and distinguish controlled allocation pressure, observed system low-memory termination and an explicit process kill.

Choose limits from the adopting application's eligibility contract. Any lab adjustment needs that project's authorization and must verify the owned disposable AVD before mutation, then re-observe the running process afterward. Do not copy a reference project's heap value, root operation or runtime restart into a generic default. Preserve production resource guards and existing shared tools/caches; disclose the qualified environment in the result.

### Prove the injected boundary

For interrupted export, stop the fixture after a nonzero prefix has been written and before the remaining bytes reach the destination. A gate after one full buffer can already leave a complete archive if the fixture becomes smaller. Record the partial-write marker and observed process termination, then reopen in a fresh process. Check incomplete-file rejection and preservation of the prior state or success marker.

For controlled heap pressure, keep the allocations strongly reachable through the application's budget check. Record fixture size, total retained allocation, effective heap limit and observed headroom before the attempt. When the guard depends on the heap ceiling, bound the maximum possible headroom even if garbage collection frees unrelated allocations. Verify the rejected operation preserves state, then release the allocations and prove a retry can succeed.

## Keep usable evidence

Use the [receipt and retention procedure](06-operations-and-maintenance.md#store-configuration-decisions-with-the-project) with the artifact fields below to record source, run attempt, app/fixture identity, API, result counts and cleanup. Clip media to the intended action and review large text, RTL, focus and reduced-motion with app-specific assertions. Human acceptance of layout and accessibility still needs a reviewer. Before expiring or deleting artifacts, copy allowed minimal evidence to the designated repository or private storage and verify it belongs to the exact run. Keep failure evidence that remains diagnostically useful.

## 11. Emulator evidence and device ownership

Recommended lifecycle:

1. Build the selected app and, when applicable, its real instrumentation APK without unintended version changes.
2. Launch a specifically named fresh hosted AVD using a reviewed image/API/architecture.
3. Bind every ADB command to its explicit serial. Verify emulator identity, expected AVD/API and intended Android user.
4. Refuse to replace an existing package unless replacement is an explicit, identity-bound update scenario.
5. Record artifact/source/signer/package/version and installed UID/path/bytes where feasible.
6. Apply and read back selected prerequisites such as font scale, locale or radio settings.
7. Execute the named capture or functional selection once, with bounded waits and clear discovery/results accounting.
8. Capture evidence while the relevant activity/state is alive; retain failure fallbacks too.
9. Recheck ownership before stopping recorders, removing temporary files or uninstalling owned packages.
10. Record cleanup success, uncertainty or failure. Let the emulator lifecycle owner shut down the AVD.

These are recommended ownership controls for automation, not a claim that all projects must test every API or all devices. [ADB documentation](https://developer.android.com/tools/adb) describes serial selection and device operations; emulator tooling still needs an explicit ownership policy.

Use fake/local data for offline smoke checks. Disabling Wi-Fi/mobile data is evidence about those controls, not packet-level isolation proof. A live backend/Telegram/payment/storage-provider campaign needs its own environment and cleanup boundaries. Never let a hosted helper fall back to an attached physical device.

Visual evidence should include the scenario name, source revision, device/API, locale, font scale, theme and expected state. A 30- or 45-second clip covers only that window. A PNG header or nonempty MP4 proves very little about readability, TalkBack, RTL layout or correct interaction; human review and behavioral assertions remain separate.

For instrumentation, require the expected runner/class/method and meaningful discovered-case counts. Retain per-case transcripts and distinguish framework success from assertions that actually executed. For a capture-only helper, state that limitation in the summary and do not claim a regression suite pass.

Stop only a recorder belonging to the current scenario, ideally matched by its unique remote output path/PID. Recheck package identity before delayed force-stop/uninstall. If installation or ownership verification is interrupted, record uncertainty instead of deleting a package by name alone.

## 12. Artifacts, summaries and provenance

Select public output deliberately. Do not upload the entire repository, Gradle home, signing workspace, device storage or arbitrary failure directory. Some diagnostics are sensitive even when the build artifact is public.

Example artifact names:

```text
verification-debug-<RUN_ID>-<ATTEMPT>
emulator-api<API>-<SCENARIO>-<RUN_ID>-<ATTEMPT>
release-unsigned-<RUN_ID>-<ATTEMPT>
release-signed-<RUN_ID>-<ATTEMPT>
```

Give dependent signing/publishing jobs the exact run, attempt and artifact identity to download. An artifact called `latest.apk` is not enough to establish which source was verified. Check transfer integrity and the expected producer context; a hash stored alongside malicious bytes does not establish trusted provenance by itself.

Useful public receipt fields include source commit, repository/run/attempt, selected operation/task/variant, package/version, APK checksum, public certificate fingerprint, platform/API, result classification and cleanup status. Avoid credentials, private paths and unnecessary user/device data.

Retain reports and diagnostics on failure without masking the original exit code. Differentiate an optional diagnostic from required proof: `if-no-files-found: warn` is appropriate for some setup failures, but missing required release evidence should make delivery fail. A failed report uploader must not be described as a fully delivered evidence bundle.

One-day retention is a useful starting point for large routine clips/logs; release/failure evidence may need a different documented retention policy. CI artifacts, caches and GitHub Release assets have different lifecycles. Repository/organization limits can constrain requested artifact retention. [Artifact documentation](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts) explains transfers and retention settings.
