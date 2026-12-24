---
title: Android Projects - Tooling and Override Map
---

# Android Projects - Tooling and Override Map

[Project index](README.md) · [Reusable Android guides](../android/README.md)

Source snapshot checked 26 October 2026 under `/mnt/Common/IT Projects/`. This is a cross-project reference for implemented custom controls, not a claim of current successful builds, installed tools or device updates. No launcher/helper was executed. Recheck source before using it after later changes.

## Toolchain choices in the source documentation

| Project | Launcher / documented pins | Runtime versus target |
| --- | --- | --- |
| Mukhtabir Android | Customized POSIX `Android/gradlew`, pinned Gradle 8.7/checksum, SDK 34 | Helper accepts installed JDK 17/21; Java/Kotlin target 17; API 23 minimum |
| ShiftReport | Customized `android/gradlew`, pinned Gradle 8.7/checksum, SDK 34 | Recorded JDK 21 runtime; Java/Kotlin target 17; API 23 minimum |
| Lects / Munassiq | `operations/scripts/build_android.sh` selects `/opt/android-shared/gradle/gradle-8.13/bin/gradle`, SDK 35/build-tools 35.0.0 | Documented installed JDK 21 versus target 17; API 24 minimum |

Do not install/change these versions merely to use the general guides. A wrapper distribution check is different from verifying a manually selected executable's authenticity. The Mukhtabir launcher checks executable and pinned launcher-JAR name, not cryptographic authenticity of the whole installed distribution.

## Writable caches, output and read-only seeds

| Control | Mukhtabir | ShiftReport | Lects |
| --- | --- | --- | --- |
| Gradle user home | POSIX wrapper injects `--gradle-user-home "$HOME/.gradle"`, overriding inherited shared selection; explicit CLI `-g` can override | If unset/default, conditionally selects `/opt/android-shared/.gradle` only when root and existing daemon directories are accessible; preserves a custom user home | Direct versioned Gradle inherits user-home choice; documented work-account command explicitly uses its personal `~/.gradle` |
| Checkout namespace | First 16 hex characters of SHA-256 of physical checkout path | Per-account fixed namespace, **not per-checkout** | Source Android `build/` output in the checked workflow; avoid simultaneous shared-checkout builds |
| Project cache | `~/.gradle/mukhtabir/CHECKOUT_HASH/project-cache` | `~/.gradle/shiftreport-project-cache`; explicit `--project-cache-dir` wins | Standard selected Gradle behavior unless separately configured |
| Generated output | Gradle derives sibling `build` from selected project-cache parent, then `root`/module paths | `-Pshiftreport.buildRoot`; POSIX default `~/.gradle/shiftreport-project-cache/build-output`, mapping `root`/modules | Expected APK under `android/app/build/outputs/apk/...` |
| Read-only dependency seed | `GRADLE_RO_DEP_CACHE`, otherwise ignored `gradle.readOnlyCache`; nonempty environment wins | Standard `GRADLE_RO_DEP_CACHE`; no local alias documented/implemented in the inspected launcher | Standard Gradle feature if deliberately selected; no source-specific seed alias established |
| Maintained Gradle executable | `MUKHTABIR_GRADLE_HOME`, otherwise `gradle.home` in ignored local properties | Normal pinned wrapper lookup in the inspected launcher | `MUNASSIQ_ANDROID_TOOLS_ROOT` changes the shared-tools root used by its script |

For Gradle 8.7, source snapshot guidance uses `modules-2/files-2.1` plus `metadata-2.106`. Seeds are selected at the directory above `modules-2`. A malformed/inaccessible Mukhtabir seed fails launcher validation before Gradle, including when requesting `--stop`; no daemon-stop/build result can be inferred. Both projects document quiescent read-only snapshots with per-account writable caches as the safer multi-account pattern, even though ShiftReport's existing default still conditionally uses a shared writable home.

For separate ShiftReport checkouts, supply distinct project-cache **and buildRoot** paths. Merely changing the dependency home does not isolate its fixed output namespace. Moving Mukhtabir's checkout changes its hash; recompute rather than pointing at an old path by guesswork.

## Desktop APK copies

- Mukhtabir helper copies to account/XDG Desktop `Mukhtabir/VARIANT` or `Mukhtabir/bundles/VARIANT`; override with `-Pmukhtabir.desktopDir` or `MUKHTABIR_DESKTOP_DIR` as the source helper/build logic supports. Preserve existing copies.
- ShiftReport's POSIX wrapper resolves XDG Desktop, falling back to `$HOME/Desktop`, and injects `-Pshiftreport.apkExportDir=.../ShiftReport`. Explicit property wins; variants have subfolders and descriptive versioned names. Direct Gradle/Studio paths do not run POSIX XDG discovery; inspect their Gradle export defaults.
- Lects expects the standard module APK path and has a separate `publish_apk.py` for an **existing** verified artifact. A normal build is not publication.

Compile-only does not create an APK. Old exported files do not prove the latest invocation packaged anything. Preserve actual artifact paths, hashes, unsigned/split distinctions and the source revision.

## Version reservation controls

| Control | Mukhtabir | ShiftReport |
| --- | --- | --- |
| Disable custom reservation | `-Pmukhtabir.autoVersion=false` | `-Pshiftreport.autoVersion=false` |
| Explicit override | Both `mukhtabir.versionCode` and `mukhtabir.versionName` | Both `shiftreport.versionCode` and `shiftreport.versionName` |
| Counter | `gradle/app-version.properties` | `android/gradle/app-version.properties` from repository root |
| Source mechanism | POSIX/helper packaging invocation reserves once; paired overrides required | POSIX packaging invocation reserves once; paired overrides required |

Source documentation defines `major.minor.patch.YYYYMMDD` using Asia/Damascus date, one reservation shared across variants, failure/cancellation retaining consumed numbers, directory lock and atomic counter replacement. Help/version/dry-run skip reservation. Mukhtabir's launcher also recognizes install tasks as packaging; do not assume an install is version-neutral. Preserve counters when copying checkouts. Offline machines need coordination to prevent duplicate future version codes; the local file lock is not a distributed allocator.

IDE/direct Gradle/Windows can bypass these POSIX reservation/default blocks and use stored versions. These properties are implemented by the projects; they are not general Gradle switches. Lects' release guide does not reserve a new version automatically; preserve its existing code/name until the owner requests a change.

## Shared debug and protected release signing

| Setting | Mukhtabir | ShiftReport |
| --- | --- | --- |
| Ignored property | `debug.keystore` in root `local.properties` | `debug.keystore` in Android-root `local.properties` |
| Environment override | `MUKHTABIR_DEBUG_KEYSTORE` | `SHIFTREPORT_DEBUG_KEYSTORE` |
| Blank environment behavior in current source | A present blank value shadows the property before trimming; unset it for property fallback | Blank ignored; falls back to nonblank property |
| Selected unreadable path | Fails explicitly | Fails explicitly |
| Absent selection | Standard account-local debug signing | Standard account-local debug signing |

The common source selection is `.signing/debug.keystore`, with trusted-group traversal/read access and protected backup. Neither group's name nor shared caches establishes certificate identity. Compare SHA-256 of the selected key, each generated APK and the installed build; second-account update remains a separate verification step.

ShiftReport production inputs: `SHIFTREPORT_KEYSTORE_FILE`, `SHIFTREPORT_KEYSTORE_PASSWORD`, `SHIFTREPORT_KEY_ALIAS`, `SHIFTREPORT_KEY_PASSWORD`, or protected `keystore.properties` fields `storeFile`, `storePassword`, `keyAlias`, `keyPassword`. Its source requires actual release values, without debug fallback.

Lects release input names: `MUNASSIQ_KEYSTORE_FILE`, `MUNASSIQ_KEY_ALIAS`, `MUNASSIQ_STORE_PASSWORD`, `MUNASSIQ_KEY_PASSWORD`; its release script rejects validation mode. Prompt for real passwords privately; do not copy them into this map. [General signing](../android/signing-and-release/android-signing-keys-and-github-secrets.md#source-release-signing-and-apk-distribution).

## Source-specific helper and connection boundaries

**Mukhtabir** `build.py --check` is documented as a no-Gradle JDK/SDK/wrapper check; source option/JDK selection were inspected, not executed. Its menu offers dry-run/offline/debug/release/APK/AAB/install operations, but their presence is not permission to run them. Actual Gradle source reads **`MUKHTABIR_API_BASE_URL` as a Gradle property** (`-PMUKHTABIR_API_BASE_URL=...`), then `server.properties` `api.base.url`, then local properties/default. Do not assume an ordinary environment export with that name changes BuildConfig. Saved phone server selection has its own precedence.

**ShiftReport** opens `android/` in Studio. Its launcher/output/signing/export/counter changes must be carried together when adapting the pattern to a new project. Actual shell and IDE behavior can differ. `kotlin.daemon.jvmargs`/KSP generated-cache diagnoses are in the [troubleshooting guide](../android/build-and-toolchains/build-cache-troubleshooting.md#source-build-and-ksp-troubleshooting); don't copy them globally.

**Lects** setup installer retains checksummed resumable downloads, installs side by side, and does not change global Java/SDK/PATH or automatically accept licenses. Its build script selects exact SDK/Gradle for that process. `--validation` prepares reserved-address **non-connecting debug** configuration; `--release` needs real config and signing, and rejects validation. Source order is `--release` before forwarded options. The ordinary build preparation writes ignored deployment text resources; preparation is not a compile or TLS handshake.

Lects `deployment.properties` requires `server.origin` as HTTPS origin without an API path; optional `server.certificate` is public PEM/CA, never a private key. Mukhtabir phone input accepts its own origin/API-prefix forms. Firebase Android client config is separate from backend service-account secrets. Do not mix these app-specific connection formats.

## IDE, Windows and evidence

Studio/direct Gradle do not automatically run a customized POSIX wrapper. Configure JDK/user home/seed/output/signing deliberately; restart to inherit changed environment/groups. Windows paths and ACLs need native equivalents; Linux aliases/`/opt` do not transfer automatically. Preserve project identities, pins, version policy and output isolation when porting.

No Gradle, build helper, compiler, package, suite, installer, permission command, key operation or device action was run for this map. Source code checked: both `gradlew` files, wrapper properties, root/application Gradle output/signing selections, Mukhtabir helper declarations and Lects build script. [Source inventory and mapping](../library/guide-sources-and-checks.md#historical-project-extraction).
