# Handle Android API differences at runtime

[Android compatibility index](README.md)

- [6. Reference catalog: API cut-offs and fixes](#6-reference-catalog-api-cut-offs-and-fixes)
- [7. Crypto and security on older Android](#7-crypto-and-security-on-older-android)
- [8. Language runtime: Java, Kotlin, desugaring, Unicode](#8-language-runtime-java-kotlin-desugaring-unicode)
- [9. Resources, themes and UI](#9-resources-themes-and-ui)
- [10. Background work and networking](#10-background-work-and-networking)
- [11. Storage and databases](#11-storage-and-databases)
- [12. Signing and packaging](#12-signing-and-packaging)
- [13. Performance and memory on old devices](#13-performance-and-memory-on-old-devices)
- [16. Code patterns for version-gated code](#16-code-patterns-for-version-gated-code)
- [17. Anti-patterns](#17-anti-patterns)

## 6. Reference catalog: API cut-offs and fixes

Use this to recognise a blocker quickly. Items are grouped by the API level that introduced them, so lowering `minSdk` below a level makes all items for that level and above relevant.

Legend: **Crash** = missing class or method (crash or exception). **Behaviour** = works but differs. **Resource** = XML or resource problem.

### 6.1 API 24 (Android 7.0) items

Relevant if your floor is 23 or lower.

| Item | Kind | Fix |
|---|---|---|
| `ConnectivityManager.registerDefaultNetworkCallback` | Crash | Below 24 use `registerNetworkCallback(NetworkRequest, callback)` with the internet capability. Guard callbacks so they ignore non-default networks. |
| `android.os.LocaleList`, `Configuration.getLocales/setLocales` | Crash | Below 24 use `Configuration.setLocale(Locale)` |
| `android.icu.*` (text, time zone names, number and date formats) | Crash | Below 24 fall back to `java.text`/`java.util` equivalents or your own data |
| `Settings.Global.BOOT_COUNT` | Behaviour/Crash | The setting does not exist; the read throws. Estimate the boot moment from wall clock minus `elapsedRealtime`, with a tolerance. Treat a change as a reboot. |
| `Map.getOrDefault/putIfAbsent/computeIfAbsent/forEach(BiConsumer)`, `Collection.removeIf/stream`, `Iterable.forEach`, `java.util.function.*`, `Optional` | Crash | Enable core library desugaring (4.2) or avoid them |
| `NetworkType.NOT_ROAMING`, `NetworkType.METERED` in WorkManager constraints | Behaviour | Not supported below 24; use `CONNECTED`/`UNMETERED` or gate |
| `FileUriExposedException` for `file://` URIs shared with other apps | Behaviour | Not an old-version problem; when you share files to other apps use `FileProvider` content URIs on every version |
| Network Security Config XML | Behaviour | Ignored below 24; manifest `usesCleartextTraffic` is honoured from 23 |
| APK Signature Scheme v2 | Install | Below 24 the v1 (JAR) signature is required ([Part 12](#12-signing-and-packaging)) |
| `Process.getStartElapsedRealtime` and similar process timing | Crash | Use `SystemClock.elapsedRealtime` and your own start mark |

### 6.2 API 26 (Android 8.0) items

Relevant if your floor is 25 or lower.

| Item | Kind | Fix |
|---|---|---|
| `java.time.*` (`Instant`, `LocalDate`, `ZoneId`, `Duration`, `Clock`, `DateTimeFormatter`) | Crash | Core library desugaring (4.2) |
| `java.util.Base64` | Crash | Desugaring in recent 2.x, or `android.util.Base64` |
| `java.nio.file.*` (`Files`, `Paths`, `Path`) | Crash | Use `java.io.File` and streams. Check the desugaring table before assuming support. Beware Kotlin's `kotlin.io.path` extensions, which sit on `java.nio.file`. |
| `SecretKeyFactory` `PBKDF2WithHmacSHA256` (and other SHA-2 PBKDF2 names) | Crash (runtime) | Implement PBKDF2 over `Mac` (7.3) or bundle a crypto library |
| `NotificationChannel` | Behaviour | Required for notifications on 26 and above; use `NotificationManagerCompat` and create channels only when `SDK_INT >= 26` |
| Adaptive icons (`<adaptive-icon>`) | Resource | Put the adaptive icon only in `mipmap-anydpi-v26`, and provide legacy PNG or inset icons for older versions |
| XML font families in `res/font` | Resource | Plain font files work through `ResourcesCompat`; XML families need the compat loader below 26 |
| Variable fonts and `FontVariation` | Behaviour | Variation settings are ignored below 26. Ship static weights for older versions. |
| `ValueAnimator.areAnimatorsEnabled()` | Crash | Below 26 read `Settings.Global.ANIMATOR_DURATION_SCALE` (zero means animations are off) |
| `Color.valueOf`, `ColorSpace`, wide-gamut bitmaps, `Bitmap.Config.HARDWARE/RGBA_F16` | Crash | Use `Color.argb`, standard configs |
| Autofill framework | Behaviour | Features absent below 26; no crash if you only set hints |
| `Context.startForegroundService`, background execution limits | Behaviour | Below 26 services can start in the background freely. Use `ContextCompat.startForegroundService`. |
| Implicit broadcast limits | Behaviour | Below 26 manifest receivers for implicit broadcasts still work |
| `SecureRandom.getInstanceStrong`, `Process.destroyForcibly`, `ThreadLocal.withInitial` and other Java 8 library additions | Crash | Desugaring or rewrite |
| `TextView.setJustificationMode`, `StaticLayout.Builder.setJustificationMode` | Crash | Gate the call; accept ragged text below 26 |
| `View.setTooltipText`, `View.setFocusable(int)`, `keyboardNavigationCluster` | Crash | Use compat helpers or gate |
| Light navigation bar flag | Behaviour | Light nav icons exist from 26 (flag) and 27 (theme attribute). Test contrast on older versions. |

### 6.3 API 27 to 28 items

| Item | Kind | Fix |
|---|---|---|
| `windowLightNavigationBar` theme attribute | Resource | Put it in a `values-v27` theme overlay |
| `navigationBarDividerColor`, `windowLayoutInDisplayCutoutMode` | Resource | Put in `values-v28` |
| `Application.getProcessName`, `Handler.createAsync`, `ClipboardManager.clearPrimaryClip` | Crash | Gate by 28 and provide an alternative (for the clipboard, overwrite with empty `ClipData`) |
| `Typeface.create(Typeface, int weight, boolean italic)` | Crash | Use style flags below 28 |
| `ImageDecoder` | Crash | Use `BitmapFactory` below 28 |
| `FOREGROUND_SERVICE` permission | Manifest | Needed on 28 and above only; older versions ignore it |
| `setUnlockedDeviceRequired`, `setIsStrongBoxBacked` in `KeyGenParameterSpec` | Crash | Call only when `SDK_INT >= 28` |
| `BiometricPrompt` | Crash | Use `androidx.biometric` (check its floor) |
| Cleartext traffic default turned off | Behaviour | Not an old-device problem; declare policy explicitly |

### 6.4 API 29 and above (if you are comparing or testing behaviour across versions)

These matter when you test an old device against new ones and need to know what differs.

| Item | Note |
|---|---|
| `LineBreaker` and the newer line-break strategy | Older versions use the older breaker; text and PDF layout can differ |
| Scoped storage, `MediaStore` changes | Old versions allow broad storage access; do not assume behaviour is the same |
| Background clipboard restriction | **Before Android 10, any app can read the clipboard.** Do not put secrets there ([Part 7.7](#77-clipboard-screenshots-and-recents)) |
| `enforceNavigationBarContrast`, gesture navigation | Edge-to-edge behaviour differs |
| Dark theme and force-dark | Use your own night resources and an app-level setting |
| `WindowInsetsController`, `setDecorFitsSystemWindows` (30) | Use `WindowCompat`/`WindowInsetsControllerCompat` |
| Native splash screen (31) | Use the AndroidX splash screen compat library for older versions |
| Per-app language (33), notification permission (33), `EXTRA_IS_SENSITIVE` on clips (33) | Features absent on old versions; gate them |

### 6.5 API 23 baseline facts (useful when your floor is 23)

| Fact | Meaning |
|---|---|
| Runtime permissions begin | Request dangerous permissions at runtime from 23. Below 23 they are granted at install. |
| Doze and App Standby begin | Background work can be delayed; design for it |
| `windowLightStatusBar` exists | Light status bar icons are available from 23 |
| `StaticLayout.Builder`, hyphenation controls | Available from 23 |
| `KeyGenParameterSpec`, AES and HMAC keys in the keystore | Available from 23 |
| `Context.getSystemService(Class)` | Available from 23 |
| `NetworkCapabilities.NET_CAPABILITY_VALIDATED`, `ConnectivityManager.activeNetwork` | Available from 23 |
| `PendingIntent.FLAG_IMMUTABLE` | Available from 23 |

## 7. Crypto and security on older Android

Security code is where old-version fixes are most dangerous. A fallback that is wrong or weaker can silently break data or reduce protection.

### 7.1 Principles

1. **A fallback must produce the same output as the primary path.** Then stored data, backups and verifiers stay compatible across versions.
2. **Never weaken security on old devices without saying so.** If you must, document it and make it visible to the user.
3. **Prove equivalence with test vectors,** run on the host JVM and on a real old device.
4. **Keep one implementation behind one function,** with a single version check inside it.
5. **Prefer the platform on new versions** and use the fallback only where the platform lacks the feature.

### 7.2 Algorithm availability (typical)

Names vary by provider. **VERIFY** each on an old device. Prefer a maintained cryptographic library for production and test the original compatibility prototype against known-answer vectors before porting it. [Android SecretKeyFactory reference](https://developer.android.com/reference/javax/crypto/SecretKeyFactory)

| Need | Availability |
|---|---|
| `AES/GCM/NoPadding` | Listed as supported from API 10, but the provider and its memory behaviour can differ by version. Measure it. |
| `PBKDF2WithHmacSHA1` | Android platform factory lists it from API 10. Treat this as a compatibility entry and review the KDF and work factor for new formats |
| `PBKDF2WithHmacSHA256` and other SHA-2 PBKDF2 | **API 26 and above only** |
| `ChaCha20-Poly1305` | API 28 and above (platform); otherwise bundle a library |
| AndroidKeyStore AES and HMAC keys | API 23 and above |
| AndroidKeyStore EC keys | API 23 and above |
| `setUnlockedDeviceRequired`, StrongBox | API 28 and above |
| `setUserAuthenticationParameters` | API 30 and above |
| Key attestation | API 24 and above |
| Argon2, scrypt | Not in the platform; bundle a library |

### 7.3 Pattern: a KDF fallback with identical output

```kotlin
internal object Pbkdf2Sha256 {
    fun derive(password: CharArray, salt: ByteArray, iterations: Int, keyBits: Int): ByteArray =
        if (Build.VERSION.SDK_INT >= 26) platform(password, salt, iterations, keyBits)
        else manual(password, salt, iterations, keyBits)

    internal fun platform(password: CharArray, salt: ByteArray, iterations: Int, keyBits: Int): ByteArray {
        val spec = PBEKeySpec(password, salt, iterations, keyBits)
        try {
            return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).encoded
        } finally { spec.clearPassword() }
    }

    // RFC 8018 PBKDF2-HMAC-SHA256. Internal so tests can run it on any API level.
    internal fun manual(password: CharArray, salt: ByteArray, iterations: Int, keyBits: Int): ByteArray {
        val encoded = Charsets.UTF_8.encode(CharBuffer.wrap(password))
        val keyBytes = ByteArray(encoded.remaining()).also { encoded.get(it) }
        try {
            val mac = Mac.getInstance("HmacSHA256").apply { init(SecretKeySpec(keyBytes, "HmacSHA256")) }
            val hLen = 32; val len = keyBits / 8
            val out = ByteArray(len)
            for (block in 1..(len + hLen - 1) / hLen) {
                mac.update(salt)
                mac.update(byteArrayOf((block ushr 24).toByte(), (block ushr 16).toByte(), (block ushr 8).toByte(), block.toByte()))
                var u = mac.doFinal(); val t = u.copyOf()
                for (round in 2..iterations) { u = mac.doFinal(u); for (i in t.indices) t[i] = (t[i].toInt() xor u[i].toInt()).toByte() }
                System.arraycopy(t, 0, out, (block - 1) * hLen, minOf(hLen, len - (block - 1) * hLen))
                u.fill(0); t.fill(0)
            }
            return out
        } finally { keyBytes.fill(0); encoded.array().fill(0) }
    }
}
```

Checks you must do:

- **Password encoding.** Make sure the manual path encodes the password exactly like the platform provider on API 26 and above (UTF-8 is typical). **VERIFY** with a non-ASCII password vector on both.
- **Empty passwords.** `SecretKeySpec` rejects an empty key. Decide what your app does.
- **Speed.** A high iteration count in a Java loop can take seconds on old CPUs. Measure on a low-end device, run off the main thread, show progress. If too slow, use a library that reuses HMAC state.
- **Zeroing.** Clear secrets from arrays you control.

Test it like this:

```kotlin
// Host JVM: the JDK provider is the independent oracle
@Test fun manualMatchesProvider() {
    val cases = listOf(
        Triple("password".toCharArray(), "salt".toByteArray(), 1),
        Triple("password".toCharArray(), "salt".toByteArray(), 4096),
        Triple("كلمة-سر".toCharArray(), ByteArray(16) { it.toByte() }, 2000),
    )
    for ((pw, salt, n) in cases) {
        val expected = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
            .generateSecret(PBEKeySpec(pw, salt, n, 256)).encoded
        assertArrayEquals(expected, Pbkdf2Sha256.manual(pw, salt, n, 256))
    }
}
```

Also run your published known-answer vectors through the manual path inside an instrumented test, because on new emulators the fallback is otherwise never executed.

### 7.4 Key storage

- AES and HMAC keystore keys exist from API 23. On older versions use another scheme and say so.
- Some old devices have unreliable keystores. Test key creation, decrypt after reboot, after a lock-screen change and after an app update on a real device. Define and test what happens when the key is lost (a recovery path), and what the user loses.
- Always supply an explicit nonce or IV where the algorithm needs one and the provider might invent a different length. One provider generated 16-byte GCM IVs while the keystore accepts only 12.

### 7.5 TLS and certificates

- TLS 1.2 is enabled by default from API 20, TLS 1.3 from API 29.
- Old trust stores can lack newer root certificates. Example: a widely used free CA root is trusted only from Android 7.1.1. Chains that depend on it can fail on older devices. **VERIFY** your real endpoints on an old device.
- Do not "fix" this by disabling certificate validation. Options are: pin a different chain, add a trusted root through network security config where supported, or document the limitation.
- If you use a custom `SSLSocketFactory`, test on the oldest version.

### 7.6 Throttles, timers and reboot detection

Anything that uses `SystemClock.elapsedRealtime` plus a boot marker needs a boot marker on old versions. The boot-count setting exists only from API 24. A safe fallback estimates the boot time and treats a change beyond a small tolerance as a reboot.

Design rule for any lockout or delay: **a wrong "reboot detected" decision must only lengthen the delay, never shorten it.** A missed reboot is the unsafe error, because uptime restarts near zero and the user could stay locked out for as long as the device had been running.

### 7.7 Clipboard, screenshots and recents

- Before Android 10 any app in the background can read the clipboard. Do not copy passwords, tokens or keys to the clipboard on these versions. Hide the button, or clear the clipboard soon after (overwrite with empty `ClipData`; `clearPrimaryClip` exists from 28), and warn the user.
- The sensitive-content clip flag exists only from API 33.
- `FLAG_SECURE` works on all versions. Consider it for screens with secrets, and for the recents thumbnail.

### 7.8 Backup and data extraction

- `allowBackup` and `fullBackupContent` apply to old versions. Newer data extraction rules apply from 31. Set `allowBackup="false"` if the data must not leave the device.

### 7.9 Document the trade-off

Write in your security document that the older range receives no or few platform security updates. This belongs in the threat model, not only in the release notes.

## 8. Language runtime: Java, Kotlin, desugaring, Unicode

### 8.1 What desugaring does and does not do

| Covered (check the table) | Not covered |
|---|---|
| Most of `java.time`, `java.util.function`, streams, `Optional`, many `Collection`/`Map` default methods | Newer language runtime changes in the VM |
| In recent versions `java.util.Base64` | Platform behaviour differences (formatting, ICU data) |
| Some `java.util.concurrent` classes | Android framework classes (`android.*`) |
| | Many `java.nio.file` operations (check) |

Language features (lambdas, records in newer toolchains where supported, try-with-resources) are desugared by D8 and are not the same thing as library desugaring.

### 8.2 Kotlin pitfalls

- Kotlin shows Java default methods on its collection types. `Map.getOrDefault`, `putIfAbsent`, `computeIfAbsent`, `merge`, `removeIf`, `stream()` resolve to Java members and crash on old versions unless desugared. Prefer Kotlin's own extension functions (`getOrElse`, `getOrPut`, `filter`).
- `kotlin.io.path` and `Path` extensions depend on `java.nio.file`. Avoid them below 26.
- `Result.getOrDefault` is Kotlin's and fine; do not confuse it with the Java `Map` method.
- Calls inside lambdas, `inline` functions and companion objects can be verified when a class loads, even if never executed on old devices. Isolate version-gated calls ([Part 16](#16-code-patterns-for-version-gated-code)).

### 8.3 Unicode, ICU and regex differences

Old Android versions ship an older Unicode and ICU version. Effects:

- Character classes (`\p{M}`, `isLetter`, `isDigit`) and `Normalizer` results can differ for rare or very new characters.
- Locale data (month names, digits, plural rules) differs. If you rely on locale-specific formatting, test the exact locale on the oldest version.
- If a normalized string is hashed, compared across devices or synced, test a corpus on the oldest and newest version and compare.
- Prefer explicit `Locale.ROOT` or a fixed locale for formatting that must be identical everywhere.

### 8.4 Dates and time zones

- Use one date-time stack. Do not mix desugared `java.time` with platform `Calendar`/`TimeZone` for the same value.
- Desugared `java.time` bundles its own tz data. Old devices have old platform tz data. Know which one you are using.
- Date pickers: the Material date picker uses a legacy calendar implementation below API 26. That class follows the Julian to Gregorian switch of 1582, so very old dates can display differently. Narrow the picker's year range to what your data needs. **VERIFY** on an old device.

## 9. Resources, themes and UI

### 9.1 Drawables and icons

| Topic | Rule |
|---|---|
| Vector drawables | Supported from API 21. Gradient fills in vector XML are supported by the framework from API 24. On older versions use the compat loader or flatten gradients. **VERIFY**. Compose's own vector parser may handle features the framework does not. |
| Adaptive icons | API 26. Keep them in `mipmap-anydpi-v26`. Provide a plain icon for older versions. A launcher icon defined only as adaptive crashes or shows nothing below 26. |
| Layer lists, insets, bitmaps | Fine on all versions |
| Animated vector drawables | Supported from 21; check features |

### 9.2 Themes and attributes

Use `values-vNN` overlays for attributes that exist only from a certain version. Putting a newer attribute in the base theme is ignored by older versions, but check that lint and aapt do not fail.

| Attribute | From API |
|---|---|
| `windowLightStatusBar` | 23 |
| `windowLightNavigationBar` | 27 |
| `navigationBarDividerColor` | 28 |
| `windowLayoutInDisplayCutoutMode` | 28 |
| `enforceNavigationBarContrast` | 29 |
| `windowSplashScreen*` | 31 (use the compat library below) |

### 9.3 Edge-to-edge, system bars and the keyboard

- Use `WindowCompat` and `WindowInsetsControllerCompat`, not raw platform calls.
- Below 27 there is no light navigation bar theme attribute and below 26 no flag. Verify that navigation icons stay readable in light themes on the oldest version.
- Keyboard (IME) insets below API 30 depend on `adjustResize`. Test every form with the keyboard open on the oldest version.
- The AndroidX splash screen library backports the splash behaviour. The appearance below API 31 differs from the native one. Check logo size and background on the oldest version.

### 9.4 Fonts and text

- Plain static font files in `res/font` load on all versions through the compat APIs.
- Variable fonts: weight axes are ignored below 26. Ship static weight files for old versions and choose by `SDK_INT`.
- Prefer official static font files over self-generated instances, to keep the licence notice simple.
- `StaticLayout.Builder` exists from 23. Hyphenation controls from 23. Justification from 26. The line breaker below 29 is older, so line breaks and PDF pagination can differ.
- Arabic and other complex scripts: bundle the font you need; do not rely on system fonts.

### 9.5 Compose and Material specifics

- Compose has its own minimum SDK. Check your versions ([Part 5](planning-and-build.md#5-dependencies-and-their-own-floors)).
- Components can switch implementation by API level (date picker, ripple, blur).
- Modifiers that need a newer platform (for example blur) do nothing on older versions. Do not rely on them for meaning.
- Dynamic colour needs API 31. Always keep a fixed colour scheme for older versions.

### 9.6 Accessibility

Re-run the screen-reader pass on the oldest version. Accessibility node recycling and some semantics differ by version.

## 10. Background work and networking

### 10.1 Work scheduling

| Version | Behaviour |
|---|---|
| Below 23 | No Doze; older WorkManager releases supporting 21–22 used alarms and broadcast receivers |
| 23 and above | Doze and App Standby delay background work; WorkManager uses `JobScheduler` |
| 26 and above | Background execution limits and implicit broadcast limits |

Design rule: **never promise exact timing for background work on old versions.** Also refresh when the user opens the app. Confirm the behavior for your chosen library version and device. WorkManager 2.11 requires API 23. [Android task scheduling](https://developer.android.com/develop/background-work/background-tasks/persistent) · [WorkManager release notes](https://developer.android.com/jetpack/androidx/releases/work/)

WorkManager constraints that need API 24 (`NOT_ROAMING`, `METERED`) are not honoured below 24. Use `CONNECTED` and `UNMETERED`, or check at run time.

### 10.2 Network state

```kotlin
internal fun ConnectivityManager.registerDefaultCallbackCompat(cb: ConnectivityManager.NetworkCallback) {
    if (Build.VERSION.SDK_INT >= 24) registerDefaultNetworkCallback(cb)
    else registerNetworkCallback(
        NetworkRequest.Builder().addCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET).build(), cb)
}
```

Below 24 the callback fires for all networks. In `onCapabilitiesChanged`, ignore events for networks that are not `activeNetwork`.

`activeNetwork` and `NET_CAPABILITY_VALIDATED` exist from 23. Below 23 use the older `NetworkInfo` APIs.

### 10.3 HTTP

- Test a real request to your real server on the oldest version, including certificate chains (7.5).
- Check that compression, HTTP/2 and keep-alive assumptions hold on the old stack.

## 11. Storage and databases

### 11.1 Files

- Storage Access Framework (document pickers) exists from API 19. Handle `ActivityNotFoundException`, because some old devices lack the document UI.
- Share files with other apps through `FileProvider` content URIs on every version.
- Avoid `java.nio.file`. Use `File`, `AtomicFile` (API 17) and streams.

### 11.2 SQLite and encrypted databases

- The system SQLite version is older on old Android. Features such as window functions, `ALTER TABLE ... DROP COLUMN` and `RETURNING` arrive in later SQLite releases. **VERIFY** against the SQLite version your oldest device uses.
- If you bundle SQLite (for example an encrypted-database library), the system version does not matter, but the library's own floor does.
- Check that the bundled library ships the ABIs your old devices need.
- Write and run a migration test: a database created on a new device must open on an old one if your product allows moving data between devices.

### 11.3 Data compatibility between versions

Test both directions with real artifacts:

- A backup or export created on the newest version restores on the oldest, and the reverse.
- A verifier, token or key blob written on one version verifies on the other.
- Include non-ASCII input in the test data.

## 12. Signing and packaging

### 12.1 Signature schemes

| Scheme | Introduced | Notes |
|---|---|---|
| v1 (JAR signing) | Original | **Required for installs below API 24** |
| v2 | API 24 | Faster and stronger |
| v3 | API 28 | Key rotation |
| v3.1 | API 33 | Improved rotation |
| v4 | API 30 | Incremental install |

Without a v1 signature an APK is treated as unsigned on Android 6 and fails with "App not installed".

Below API 24, verify the final artifact includes the v1 signature scheme. `apksigner` defaults to the manifest SDK range when it selects schemes. Check AGP settings or signing flags that override that selection. [apksigner options](https://developer.android.com/tools/apksigner)

### 12.2 Verify it

```bash
apksigner verify -v --print-certs app-release.apk
# expect: Verified using v1 scheme (JAR signing): true   (when minSdk < 24)
```

Then install the signed APK on an old device or emulator. The certificate fingerprint stays the same, because the key does not change.

### 12.3 Order of operations

Run `zipalign` before signing with `apksigner`. Do not modify the APK after signing.

### 12.4 Release artifacts

- Say which APK old users should download (the ABI that matches their device).
- Static fonts, desugaring and extra ABIs increase size. Check each artifact's size.
- App bundles are optional; sideloaded APKs need the schemes above.

## 13. Performance and memory on old devices

Old phones often have 1 to 2 GB of RAM, slow storage and weak CPUs.

| Area | Guidance |
|---|---|
| Cold start | Measure on a real low-end device. Avoid heavy work in `Application.onCreate`. Defer initialisation. |
| Ahead-of-time profiles | Baseline profiles are installed on API 24 and above. Below that there is no benefit. |
| Memory | Do not rely on large heaps. Stream large files. Measure peak heap for the largest realistic input. Beware providers that buffer whole ciphertext. |
| Key derivation | Measure a high iteration count on the oldest CPU. Show progress. |
| UI | Test scrolling in the largest realistic list. Reduce overdraw. Avoid heavy blur and shadows. |
| Images | Downsample. Avoid hardware-only bitmap configs below 26. |
| APK and install size | Check the size per ABI. |

Treat measurements on a modern emulator as meaningless for performance.

## 16. Code patterns for version-gated code

### 16.1 One place for gates

Put every version gate in a `compat` package. The rest of the code calls plain helper functions.

```kotlin
// compat/Animation.kt
internal fun animationsEnabled(context: Context): Boolean =
    if (Build.VERSION.SDK_INT >= 26) ValueAnimator.areAnimatorsEnabled()
    else Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) != 0f
```

### 16.2 Locale

```kotlin
override fun attachBaseContext(base: Context) {
    val locale = Locale.forLanguageTag("ar")
    val config = Configuration(base.resources.configuration).apply {
        if (Build.VERSION.SDK_INT >= 24) setLocales(LocaleList(locale)) else setLocale(locale)
        setLayoutDirection(locale)
    }
    super.attachBaseContext(base.createConfigurationContext(config))
}
```

### 16.3 Boot marker

```kotlin
private fun bootMarker(context: Context): Int {
    if (Build.VERSION.SDK_INT >= 24) {
        runCatching { return Settings.Global.getInt(context.contentResolver, Settings.Global.BOOT_COUNT) }
    }
    return ((System.currentTimeMillis() - SystemClock.elapsedRealtime()) / 1000L).toInt()
}
private fun sameBoot(saved: Int, now: Int) =
    if (Build.VERSION.SDK_INT >= 24) saved == now else kotlin.math.abs(saved - now) <= 5
```

### 16.4 Time zone names

```kotlin
fun zoneLabel(id: String, locale: Locale): String {
    val fallback = id.substringAfterLast('/').replace('_', ' ')
    return if (Build.VERSION.SDK_INT >= 24)
        android.icu.text.TimeZoneNames.getInstance(locale).getExemplarLocationName(id) ?: fallback
    else fallback
}
```

### 16.5 Fonts by version

```kotlin
val family = if (Build.VERSION.SDK_INT >= 26) variableFamily else staticFamily
```

### 16.6 Clipboard clearing

```kotlin
fun clearClipLater(cm: ClipboardManager, delayMs: Long) {
    Handler(Looper.getMainLooper()).postDelayed({
        if (Build.VERSION.SDK_INT >= 28) cm.clearPrimaryClip()
        else cm.setPrimaryClip(ClipData.newPlainText("", ""))
    }, delayMs)
}
```

### 16.7 Safe gating rules

- Check `Build.VERSION.SDK_INT` immediately before the call, in a small function.
- Annotate gated functions with `@RequiresApi(N)` and helpers with `@ChecksSdkIntAtLeast(api = N)` so lint can follow your checks.
- Put a gated call that uses a new class in its own class (an "impl" holder) so old devices never verify it. For simple method calls the inline check is usually enough.
- Never use `try { newApi() } catch (e: NoSuchMethodError)` as the primary strategy.
- Do not detect versions by device model or by reflection unless nothing else works.
- Add a test for each gate: one for the new path, one for the fallback.

## 17. Anti-patterns

| Anti-pattern | Why it is a problem |
|---|---|
| Lowering `minSdk` and trusting a green lint run | Lint misses string-named algorithms, constants, and behaviour differences |
| Silencing `NewApi` with `@SuppressLint` | Hides crashes |
| A fallback that produces a different output | Breaks stored data and backups across devices |
| A silent security downgrade on old devices | Users cannot know their data is weaker |
| Testing only on emulators | Misses keystore, TLS, speed and memory problems |
| Mixing the floor change with feature work | Cannot tell what broke what |
| Raising `targetSdk` in the same change | Same |
| Disabling certificate checks to "fix" old devices | Serious vulnerability |
| Leaving fixtures and scripts on new APIs | CI fails for reasons unrelated to the product |
| Not updating docs and policy scripts | Statements drift from reality |
| No owner and no old device | Support decays within a release or two |
| Copying secrets to the clipboard on versions that allow background reads | Exposure to other apps |
