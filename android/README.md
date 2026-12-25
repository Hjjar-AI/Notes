# Android development and signing

| If you want to | Read |
| --- | --- |
| Identify the JDK, SDK and wrapper selected by a build | [Toolchain and build preflight](build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md#source-toolchain-and-build-preflight) |
| Reuse dependency downloads across Linux accounts | [Gradle cache and read-only seed reference](build-and-toolchains/android-toolchains-shared-sdks-and-gradle-caches.md#source-gradle-caches-across-linux-accounts) |
| Set up a signing identity, protect its keys or verify an update | [Android signing keys and GitHub secrets](signing-and-release/android-signing-keys-and-github-secrets.md) |
| Diagnose build output, incremental metadata or KSP failures | [Build and cache troubleshooting](build-and-toolchains/build-cache-troubleshooting.md) |
| Lower `minSdk` and verify the supported API range | [Android compatibility](compatibility/README.md) |
| Review adaptive layouts, RTL and device evidence | [Native UI and device checks](devices-and-ui/native-ui-and-device-checks.md) |
| Consolidate a screen set's hierarchy, spacing and shared components | [Android UI consolidation review](devices-and-ui/android-ui-consolidation-review.md) |
| Review a hard path: backups, schema, revocation, exports, offline and error states | [Native app resilience review](devices-and-ui/native-app-resilience-review.md) |
| Look up ADB device commands, Gradle tasks and common build errors | [ADB and Gradle cheat sheet](build-and-toolchains/adb-and-gradle-cheat-sheet.md) |
| Design or install hosted workflows | [GitHub Actions workflow guides](../git/github-actions/README.md) |

Use the adopting repository's build instructions for its exact paths, versions, package names and release procedure. [Main index](../README.md)

## Notes and guides

- [Kotlin Android Development - Learning Roadmap and Project Plan](kotlin-android-learning-roadmap.md)
- [Android - Device Diagnostics and Network Connections](devices-and-ui/device-diagnostics-and-network-connections.md)
- [Android - Install on Your Phone](devices-and-ui/install-on-a-device.md)
- [Java Setup for Android Projects on Linux](build-and-toolchains/java-setup-for-android-projects-on-linux.md)
- [Android release automation reference](signing-and-release/release-automation-reference.md)
- [Android - Shared Debug Signing Across Accounts](signing-and-release/shared-debug-signing-across-accounts.md)

## Related topics

For wrapper, signing-override and output-location patterns, use [build wrapper controls](build-and-toolchains/project-build-wrapper-controls.md).

## More in this folder

- 📁 [Build and toolchains](build-and-toolchains/README.md) (4 files)
- 📁 [Devices and UI](devices-and-ui/README.md) (7 files)
- 📁 [Signing and release](signing-and-release/README.md) (3 files)
- 📁 [System images](system-images/README.md) (4 files)
