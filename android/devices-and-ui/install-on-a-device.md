---
title: Android - Install on Your Phone
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Android - Install on Your Phone

For shared signing identity, network diagnostics and current build/release boundaries, see the [Android guide index](../README.md).

Make sure the phone is connected via USB with **USB debugging** enabled.

## One-liner (build + install + launch)

```bash
./gradlew :app:installDebug && adb shell am start -n com.hos.rushdpatients/.MainActivity
```

That's the command to use 99% of the time. `installDebug` builds the APK if needed and installs it in one step. The second half launches the app so you don't have to tap the icon.

## Split into steps (if you prefer control)

```bash
# 1. Verify the device is visible
adb devices

# 2. Build the APK
./gradlew :app:assembleDebug

# 3. Install it
adb install -r app/build/outputs/apk/debug/app-debug.apk

# 4. Launch it
adb shell am start -n com.hos.rushdpatients/.MainActivity
```

`-r` means "replace" — it reinstalls over an existing copy, keeping the app data. If you want a **fresh install** with no prior state (useful when you're testing bootstrap or migrations), add `-t` and uninstall first:

```bash
adb uninstall com.hos.rushdpatients
adb install app/build/outputs/apk/debug/app-debug.apk
```

## Full clean install with data wipe

When you changed Room schema, changed DataStore keys, or changed the encrypted DB key derivation, a fresh install is the safest. This nukes the encrypted DB, sessions, and everything else:

```bash
adb shell pm clear com.hos.rushdpatients
./gradlew :app:installDebug
adb shell am start -n com.hos.rushdpatients/.MainActivity
```

`pm clear` alone is often enough; you don't need to uninstall.

## If `adb` is not on your PATH

You have it at the SDK location from `local.properties`:

```bash
~/Android/Sdk/platform-tools/adb devices
```

Or add it to your shell once:

```bash
export PATH="$HOME/Android/Sdk/platform-tools:$PATH"
```

## If the device is not listed

```bash
adb kill-server
adb start-server
adb devices
```

On the phone, revoke and re-grant USB debugging authorization if the "Allow USB debugging?" dialog never appeared.

## Useful during testing

Live log filtered to your app:

```bash
adb logcat -s Rushd:V AndroidRuntime:E
```

Or everything for your process:

```bash
adb logcat --pid=$(adb shell pidof -s com.hos.rushdpatients)
```

## Signed release APK (if you ever need it)

```bash
./gradlew :app:assembleRelease
adb install -r app/build/outputs/apk/release/app-release.apk
```

The release APK is signed with the debug keystore unless you set up a real signing config, so it will install on your dev device but is not suitable for the Play Store.
