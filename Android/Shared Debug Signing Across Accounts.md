---
title: Android - Shared Debug Signing Across Accounts
---

# Android - Shared Debug Signing Across Accounts

[Android guides](README.md) · [Caches](Android%20Toolchains%20-%20Shared%20SDKs%20and%20Gradle%20Caches.md#source-gradle-caches-across-linux-accounts) · [Release signing](Android%20Signing%20Keys%20and%20GitHub%20Secrets.md#source-release-signing-and-apk-distribution)

For ordinary debug APK updates, the same application ID must retain a compatible signing certificate. Two Linux users normally have separate `~/.android/debug.keystore` files. Sharing Gradle, SDK installations, source permissions, or a group does not share that identity. A signature mismatch is not repaired by a clean build, a higher version, or deleting caches. [Android signing documentation](https://developer.android.com/studio/publish/app-signing).

## Select an existing key before copying

Prefer the key that signed the app already installed on the device. Compare its SHA-256 certificate with a known installed-build APK before choosing. The APK carries the public certificate, not the private key. Recover the original key from its protected backup if necessary; do not overwrite either user's keystore or regenerate identity as a troubleshooting step.

Use one maintained copy for the project, protected from unrelated users. Multiple checkouts/machines can select a protected matching copy or an absolute path. Debug sharing does not authorize using that key for production releases.

## Group and parent access

Choose a trusted build group. Check each user's active groups and every parent directory's traversal permissions:

```bash
getent group developer
id first_account
id second_account
```

An administrator must authorize group changes and shared-location preparation. New membership requires a fresh login/session. On ACL-capable storage inspect effective ACLs as well as modes; a matching group name alone proves little.

## Copy once without replacing an existing destination

From the project root, as the key owner already in the chosen group, adapt this reviewed maintenance example. It refuses a symlinked signing directory and an existing destination; the inner noclobber also refuses a concurrently created destination. It affects the newly selected shared copy only.

```bash
(
    set -eu
    BUILD_GROUP=developer
    SOURCE_DEBUG_KEY="$HOME/.android/debug.keystore"
    test -r "$SOURCE_DEBUG_KEY"
    test ! -L .signing
    test ! -e .signing/debug.keystore
    install -d -m 2750 -g "$BUILD_GROUP" .signing
    (set -C; umask 077; cat "$SOURCE_DEBUG_KEY" > .signing/debug.keystore)
    chgrp "$BUILD_GROUP" .signing/debug.keystore
    chmod 0640 .signing/debug.keystore
)
```

Directory 2750 gives the owner control, the group read/traversal and inherited group ownership, and no other-user access. Key 0640 gives the owner write and group read access. Inspect inherited ACLs with `getfacl`; remove unintended permissions only on this deliberately created signing directory/key under maintenance scope. Never recursively change source roots, homes, or unrelated tools. If copying fails, inspect only your incomplete destination before retrying; retain the source key.

Ignore `.signing/` and `local.properties` and verify with `git check-ignore -v --no-index -- .signing/debug.keystore local.properties`. Ignore rules do not remove an already tracked key. Keep a protected backup outside Git.

## Select the key in a Kotlin-DSL application module

This is a portable example to merge into an existing `build.gradle.kts`, not a built-in Android environment option. Reuse an existing properties loader if one exists. Put selection before `android {}`:

```kotlin
val debugSigningProperties = java.util.Properties().apply {
    val propertiesFile = rootProject.file("local.properties")
    if (propertiesFile.exists()) propertiesFile.inputStream().use { load(it) }
}
val sharedDebugKeystore = providers.environmentVariable("PROJECT_DEBUG_KEYSTORE")
    .orElse(debugSigningProperties.getProperty("debug.keystore", ""))
    .get().trim().takeIf { it.isNotEmpty() }?.let { path ->
        rootProject.file(path).also { key ->
            require(key.isFile && key.canRead()) {
                "Configured debug keystore is missing or unreadable."
            }
        }
    }
```

Merge into the existing block without replacing other build settings:

```kotlin
android {
    signingConfigs {
        getByName("debug") {
            sharedDebugKeystore?.let { storeFile = it }
        }
    }
}
```

Append to ignored root `local.properties`, preserving SDK and other settings:

```properties
debug.keystore=.signing/debug.keystore
```

Or supply `PROJECT_DEBUG_KEYSTORE` in the build/IDE environment. This example uses an environment selection when present; existing projects may treat blank selections differently. Current source differs: ShiftReport ignores a blank environment value and falls back to the local property; Mukhtabir's `orElse` runs before trimming, so a present blank environment value shadows the property and leaves no selected shared key. Unset that override to use the property. Inspect the current loader rather than assuming the prose or generic template is equivalent.

The standard debug alias/passwords are `androiddebugkey`/`android`; nonstandard keystores need their actual private configuration. An explicit unreadable key fails; no configured selection retains ordinary account-specific debug signing. Production signing must have its own configuration and must not silently fall back to debug.

The reviewed source projects use **`MUKHTABIR_DEBUG_KEYSTORE`** and **`SHIFTREPORT_DEBUG_KEYSTORE`**, respectively. These names and `debug.keystore` are implemented in their Gradle scripts, not universal settings. [Project tooling map](../Project%20References/Shared%20Android%20Tooling.md).

## Check from each login session

```bash
namei -l .signing/debug.keystore
stat -c '%A %U %G %n' .signing .signing/debug.keystore
getfacl -cp .signing .signing/debug.keystore
test -r .signing/debug.keystore
keytool -list -keystore .signing/debug.keystore -alias androiddebugkey -storepass android
```

Use `-storepass android` only for a known standard debug keystore. Let tools prompt privately for actual nonstandard/release passwords; never substitute those into logs or command history.

After a separately authorized build, use the **installed** SDK Build Tools:

```bash
/path/to/sdk/build-tools/VERSION/apksigner verify --verbose --print-certs /path/to/app-debug.apk
```

Compare the public SHA-256 signer from each account's APK, the selected keystore, and the prior installed build. File permissions and matching keystore fingerprints do not prove Gradle used the key; an APK signature check does not prove a successful device update. Verify the actual update separately while preserving user data.

Studio may use the same Gradle signing block but bypass custom shell launchers. Restart it after environment/group changes. Windows needs Windows-readable paths/ACLs; forward slashes in properties avoid escape problems, and Linux group membership does not transfer.

If the original signer is unavailable, ordinary debug-key updates cannot use a new unrelated key. A separate application ID or an explicitly approved uninstall/reinstall may be necessary; uninstall normally deletes app-local data. Signature mismatch, version downgrade, key alias/password failure, and unreadable paths are different diagnoses.

Source trail: [extraction map](../guide-sources-and-checks.md#historical-project-extraction). The shared-key recipe and Kotlin selection were extracted from Mukhtabir's build guide and compared with both projects' current Gradle signing code. No key, account, permission, build, or device state was changed here.
