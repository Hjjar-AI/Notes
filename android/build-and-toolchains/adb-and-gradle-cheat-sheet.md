# ADB and Gradle cheat sheet

Command reference for working with a device and a build. Use the adopting project's wrapper and documented versions for exact build behavior; see [Android toolchains](android-toolchains-shared-sdks-and-gradle-caches.md) and [Build and cache troubleshooting](build-cache-troubleshooting.md).

- [Connect a device](#connect-a-device)
- [Install and manage apps](#install-and-manage-apps)
- [Logs and diagnostics](#logs-and-diagnostics)
- [Files and screen](#files-and-screen)
- [Reach a local server from the device](#reach-a-local-server-from-the-device)
- [Gradle tasks](#gradle-tasks)
- [Gradle diagnostics](#gradle-diagnostics)
- [Common errors](#common-errors)

## Connect a device

On the phone: enable **Developer options**, then **USB debugging**. Accept the computer's key prompt when it appears.

```bash
adb devices                  # list connected devices and their state
adb -s SERIAL shell          # target one device when several are connected
adb kill-server && adb start-server
```

| State shown | Meaning |
| --- | --- |
| `device` | Connected and authorized |
| `unauthorized` | Accept the prompt on the phone, or revoke USB debugging authorizations and reconnect |
| `offline` | Reconnect the cable, restart the server, or toggle USB debugging |
| (not listed) | Cable or data mode problem; on Linux check udev rules and group membership |

Wireless debugging (Android 11 and later):

```bash
adb pair HOST:PAIRING_PORT         # enter the pairing code shown on the phone
adb connect HOST:PORT              # use the port from the Wireless debugging screen
adb disconnect
```

The addresses and ports come from the phone's screen and change; the computer and phone must be on the same network. Network details for this setup are in [Device diagnostics and network connections](../devices-and-ui/device-diagnostics-and-network-connections.md).

## Install and manage apps

| Goal | Command |
| --- | --- |
| Install an APK | `adb install app-debug.apk` |
| Reinstall, keeping data | `adb install -r app-debug.apk` |
| Allow a version downgrade (debug builds) | `adb install -r -d app-debug.apk` |
| Uninstall | `adb uninstall com.example.app` |
| Uninstall but keep data | `adb shell cmd package uninstall -k com.example.app` |
| List packages | `adb shell pm list packages \| grep example` |
| Clear app data | `adb shell pm clear com.example.app` |
| Start an activity | `adb shell am start -n com.example.app/.MainActivity` |
| Stop an app | `adb shell am force-stop com.example.app` |
| Grant a runtime permission | `adb shell pm grant com.example.app android.permission.CAMERA` |
| App version and signing info | `adb shell dumpsys package com.example.app \| grep -E "versionName|versionCode"` |

An update fails with `INSTALL_FAILED_UPDATE_INCOMPATIBLE` when the new APK is signed with a different key than the installed one. Uninstalling fixes it but deletes the app data. Signing practice is in [Android signing keys and GitHub secrets](../signing-and-release/android-signing-keys-and-github-secrets.md), and the shared debug key setup is in [Shared debug signing across accounts](../signing-and-release/shared-debug-signing-across-accounts.md). Installing for end users is in [Install on a device](../devices-and-ui/install-on-a-device.md).

## Logs and diagnostics

```bash
adb logcat                               # everything, noisy
adb logcat -c                            # clear the buffer
adb logcat *:E                           # errors and above
adb logcat -s MyTag:D                    # one tag at debug level and above
adb logcat --pid=$(adb shell pidof -s com.example.app)   # only this app
adb logcat -d > logcat.txt               # dump to a file and exit
adb shell dumpsys activity               # activity manager state
adb bugreport bugreport.zip              # full diagnostic report
```

Logs can contain personal data and tokens. Review a file before sharing it. Use `adb shell dumpsys connectivity` and `adb shell ip addr` for network state.

## Files and screen

```bash
adb push local.txt /sdcard/Download/
adb pull /sdcard/Download/file.txt .
adb shell screencap -p /sdcard/screen.png && adb pull /sdcard/screen.png
adb shell screenrecord /sdcard/demo.mp4      # stop with Ctrl+C, max 3 minutes by default
```

An app's private data directory is not readable on a production build. On a debuggable build use `adb shell run-as com.example.app ls files/`.

## Reach a local server from the device

```bash
adb reverse tcp:8000 tcp:8000
```

The phone's `localhost:8000` now reaches port 8000 on the computer, which avoids exposing a development server on the network. The Android emulator reaches the host at `10.0.2.2`. Related cleartext, TLS and certificate settings for local development are in [Self-signed certificates](../../backend/security/self-signed-certificates.md).

## Gradle tasks

Always use the project's wrapper: `./gradlew` on Linux and macOS, `gradlew.bat` on Windows.

| Goal | Command |
| --- | --- |
| List tasks | `./gradlew tasks` |
| Build a debug APK | `./gradlew assembleDebug` |
| Build a release artifact | `./gradlew assembleRelease` or `bundleRelease` |
| Install on the connected device | `./gradlew installDebug` |
| JVM unit tests | `./gradlew testDebugUnitTest` |
| Instrumented tests on a device | `./gradlew connectedDebugAndroidTest` |
| Lint | `./gradlew lintDebug` |
| Run one test class | `./gradlew testDebugUnitTest --tests "com.example.UtilTest"` |
| Delete build outputs | `./gradlew clean` |
| Show signing configurations | `./gradlew signingReport` |
| Stop background daemons | `./gradlew --stop` |

Output APKs are under `app/build/outputs/apk/`. Task and variant names depend on your build types and flavors, so `./gradlew tasks --all` is the authority. Release signing belongs in protected secrets, not in the repository; see [Release automation reference](../signing-and-release/release-automation-reference.md).

## Gradle diagnostics

| Goal | Command |
| --- | --- |
| Full stack trace on failure | `./gradlew assembleDebug --stacktrace` |
| More logging | `--info` or `--debug` |
| Why a task ran or was skipped | `--info`, or compare with `--rerun-tasks` |
| Force all tasks to run again | `./gradlew assembleDebug --rerun-tasks` |
| Dependency tree | `./gradlew app:dependencies --configuration releaseRuntimeClasspath` |
| Who needs a dependency | `./gradlew app:dependencyInsight --dependency okhttp --configuration releaseRuntimeClasspath` |
| Re-download dependencies | `--refresh-dependencies` |
| Work without network | `--offline` |
| Build scan for deep analysis | `--scan` (uploads data to a service; check policy first) |
| Disable the daemon for one run | `--no-daemon` |
| Confirm Java and Gradle versions | `./gradlew --version` |

The build uses the JDK named by `JAVA_HOME` or the Gradle toolchain configuration, which may differ from `java -version` in your shell. Check with `./gradlew --version`. Setting up the JDK is covered in [Java setup for Android projects on Linux](java-setup-for-android-projects-on-linux.md). On a low-memory machine, limit daemon memory with `org.gradle.jvmargs=-Xmx1g` in `gradle.properties`, and stop the daemon between builds.

## Common errors

| Message | Typical cause |
| --- | --- |
| `SDK location not found` | Missing `local.properties` (`sdk.dir=...`) or `ANDROID_HOME` |
| `Unsupported class file major version` | The JDK is newer or older than the Gradle or Android Gradle Plugin version supports |
| `Could not resolve ...` | Network or repository issue. Retry with `--refresh-dependencies`, check the proxy or offline state. |
| `Execution failed for task ':app:kaptDebugKotlin'` or KSP errors | Stale generated metadata. See [Build and cache troubleshooting](build-cache-troubleshooting.md). |
| `INSTALL_FAILED_VERSION_DOWNGRADE` | Installed version code is higher. Use `-d` on debug builds, or uninstall. |
| `INSTALL_FAILED_INSUFFICIENT_STORAGE` | Free space on the device |
| `INSTALL_PARSE_FAILED_NO_CERTIFICATES` | The APK is unsigned |
| Device not detected | Cable, USB mode, authorization prompt; see [Connect a device](#connect-a-device) |

For compatibility across API levels see [Android compatibility](../compatibility/README.md). [Android index](../README.md)
