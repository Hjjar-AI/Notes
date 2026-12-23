# Verify and roll out an Android API floor change

[Android compatibility index](README.md)

- [14. Testing and CI](#14-testing-and-ci)
- [15. Documentation, governance and rollout](#15-documentation-governance-and-rollout)
- [Appendix A: pre-flight checklist](#appendix-a-pre-flight-checklist)
- [Appendix B: done criteria](#appendix-b-done-criteria)
- [Appendix D: project plan template](#appendix-d-project-plan-template)
- [Appendix E: commands cheat sheet](#appendix-e-commands-cheat-sheet)

## 14. Testing and CI

### 14.1 Test pyramid for the floor

| Level | What it proves | Where it runs |
|---|---|---|
| JVM unit tests | Fallback logic is correct (compare against the JDK as oracle) | Every pull request |
| Lint at the new floor | No platform call above the floor without a gate | Every pull request |
| Instrumented tests on the floor | Crash sites and flows work on the oldest version | A dedicated, small CI job |
| Instrumented tests on newest and middle versions | No regression | Existing jobs |
| Cross-version data tests | Backups, verifiers and databases move between versions | A scheduled or release job |
| Manual smoke on a real old device | Things emulators miss (keystore, TLS, speed, memory) | Before each release |

### 14.2 Matrix

Use at least: the floor, one middle version, and the newest. Keep the floor job small because old emulators are slow.

```yaml
strategy:
  matrix:
    api: [23, 29, 35]
```

Check that a system image exists for the floor and the architecture your runner uses. Cache images by version.

### 14.3 Fixtures and test code

Tests often use the same blocked APIs directly. Search `androidTest` and shared test folders for the same patterns as production (3.2). Route fixtures through the same helper as production. Keep one independent oracle on the JVM.

### 14.4 Lint rules

- `NewApi` is an error by default. Do not downgrade it.
- Review every `@SuppressLint("NewApi")`, `tools:targetApi` and `@RequiresApi`. Each must have a gate and a comment.
- Do not keep a lint baseline that hides new API errors.

### 14.5 CI and helper scripts

Scripts written for new emulators may use shell commands that do not exist on old images. Examples to check (**VERIFY**): `cmd` subcommands, `am get-current-user`, `cmd power`, `pidof`, newer `settings` keys, `screenrecord` options. Read the device's `ro.build.version.sdk` and gate each command.

```python
SDK = int(adb('shell', 'getprop', 'ro.build.version.sdk').stdout.decode().strip())
def is_owner_user():
    if SDK < 24:   # single-user image; command not available
        return True
    return adb('shell', 'am', 'get-current-user').stdout.strip() == b'0'
```

If your repository enforces CI shape with a policy script or expected counts (test totals, matrix entries), update those in the same change.

### 14.6 Device smoke test (adapt to your app)

- [ ] Install the signed release APK
- [ ] Cold launch, splash, fonts and weights, layout direction
- [ ] Open every screen
- [ ] Every flow that uses crypto: set up, unlock, wrong attempt, lockout, reboot
- [ ] Import and export; restore a file created on a newer device
- [ ] Any picker (date, time zone, files)
- [ ] Any generated document (PDF, spreadsheet)
- [ ] Real network call to your real server
- [ ] Airplane mode on and off
- [ ] Keyboard open in each form
- [ ] Light and dark themes, system bar icon contrast
- [ ] Screen reader pass
- [ ] Reboot and relaunch, data still readable

### 14.7 Test devices

- At least one real device at or near the floor, with low RAM, and the CPU architecture most users have.
- An emulator at the floor for CI.
- A cloud device lab if you cannot own devices.

## 15. Documentation, governance and rollout

### 15.1 Update every statement of the support policy

Search for the old floor in all of these and change them together:

| Place | What to change |
|---|---|
| Build files | `minSdk`, desugaring |
| README and build docs | Supported versions, SDK table, CI matrix |
| Requirements and architecture docs | The stated floor and reasoning |
| Validation and test inventory docs | Matrix wording, test counts |
| User documentation | Version requirement, which APK to download, background-delay notes |
| Security policy and threat model | The older-OS risk statement |
| Changelog and release notes | The new floor |
| Dependency and licence inventory, notices | New libraries (desugaring), new fonts |
| Dependency update and vulnerability scan config | New dependency entries |
| CI policy scripts and expectations | Matrix, counts, literals |

### 15.2 Treat it as a new release candidate

If your process signs and verifies artifacts, code, resource, dependency, notice or build changes after signing mean the earlier artifact only proves its original source. Re-verify after the floor change.

### 15.3 Support policy

Write down: the new floor, what is tested at the floor, what is best-effort, what happens when a dependency stops supporting the floor, and when you will raise the floor again.

### 15.4 Pull request plan

| PR | Content |
|---|---|
| 1 | `minSdk`, desugaring, compat package with all version helpers |
| 2 | Crypto and KDF fallback with tests |
| 3 | Reboot or timing fallbacks and tests |
| 4 | Resources, fonts, UI changes |
| 5 | CI, scripts, lint |
| 6 | Docs, notices, release notes |

Each should build and pass tests alone.

### 15.5 Staged rollout and monitoring

- Ship to a small group first. Watch crash reports filtered by Android version.
- Keep the ability to stop the rollout.
- Add the Android version to crash and diagnostic reports.

### 15.6 Maintenance rules after release

- Every new API call must pass lint at the floor.
- Review checklist item: "Does this work on the lowest supported version?"
- Review the floor yearly. Raise it when usage drops below your threshold or a dependency forces it.

## Appendix A: pre-flight checklist

Print this and tick it off.

**Decision**
- [ ] Named user group or requirement
- [ ] Target level chosen deliberately
- [ ] No dependency blocks the target (manifest merge passes)
- [ ] Owner and a real old device available
- [ ] Security trade-off accepted and written down

**Build**
- [ ] `minSdk` lowered, `targetSdk` unchanged
- [ ] Core library desugaring enabled and its dependency recorded
- [ ] ABIs include the old-phone architectures
- [ ] Lint at the new floor reviewed

**Code**
- [ ] Every item in the catalog ([Part 6](runtime-and-data.md#6-reference-catalog-api-cut-offs-and-fixes)) searched for
- [ ] Algorithm names, settings keys and string-based lookups searched manually
- [ ] Java default methods on Kotlin collections searched
- [ ] All gates live in one `compat` package
- [ ] Each fallback has a test and, for crypto, a known-answer vector

**Behaviour**
- [ ] Fonts, themes, icons, splash checked on the oldest version
- [ ] Keyboard and system bars checked
- [ ] Generated documents checked
- [ ] Secrets are not placed on the clipboard on versions that allow background reads
- [ ] Performance and memory measured on a low-end device

**Tests and CI**
- [ ] Floor job added to CI
- [ ] Scripts gated by API level
- [ ] Test fixtures no longer use blocked APIs
- [ ] Cross-version data tests pass
- [ ] Manual smoke test passed on a real old device

**Release**
- [ ] v1 signature verified on the signed APK, install tested on an old device
- [ ] Docs, notices, policy and changelog updated together
- [ ] Release notes say which APK to download
- [ ] Staged rollout and crash monitoring by Android version ready

## Appendix B: done criteria

The work is done when:

1. The app builds and passes lint at the new floor with no suppressions that hide real API calls.
2. A CI job runs a meaningful test set at the floor.
3. The signed release artifact installs and passes the smoke test on a real old device.
4. Every flow that creates data on one version works on the other (cross-version tests).
5. All documents, policy scripts and notices agree on the new floor.
6. The security trade-off is written in the security document.
7. Someone owns keeping the floor working.

## Appendix D: project plan template

Copy this structure for each project.

```
# <App>: plan to support <Android version> (API <N>)

0. Reliability of this plan (what was verified, what was not)
1. Summary (floor, decision, number of blockers)
2. Master checklist
   - Blockers: # | problem | where | needs API | effort | fix
   - High:     # | problem | fix
   - Medium:   # | problem | fix
   - Low:      # | problem | fix
3. Phase 1: build configuration
4. Phase 2: blocker fixes with small code solutions and tests
5. Phase 3: behaviour fixes
6. Phase 4: tests and CI
7. Phase 5: signing and release
8. Phase 6: docs, policy, notices
9. Device test matrix and manual smoke test
10. Order of work and pull request split
11. Open risks
Appendix: audit commands; things checked and fine
```

## Appendix E: commands cheat sheet

```bash
# 1. find dependency conflicts at the new floor
./gradlew :app:processDebugMainManifest

# 2. lint at the new floor
./gradlew lintDebug

# 3. grep for common blockers
grep -rnE "java\.time|java\.util\.Base64|java\.nio\.file|android\.icu|LocaleList" src/
grep -rnE "PBKDF2With|BOOT_COUNT|areAnimatorsEnabled|registerDefaultNetworkCallback|FontVariation" src/
grep -rnE "putIfAbsent|computeIfAbsent|removeIf|\.stream\(\)" src/

# 4. inspect an APK
aapt2 dump badging app.apk | grep -E "sdkVersion|native-code"
apksigner verify -v --print-certs app.apk
zipalign -c -v 4 app.apk

# 5. list available emulator images for the floor
sdkmanager --list | grep "system-images;android-23"

# 6. device facts
adb shell getprop ro.build.version.sdk
adb shell getprop ro.product.cpu.abi
adb shell getprop ro.build.version.security_patch
```
