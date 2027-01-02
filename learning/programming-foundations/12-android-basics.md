# Guide 12: Android Basics

[Programming foundations](README.md) · [Learning and research](../README.md)

The things behind most "it works on my phone, sometimes" bugs: lifecycle, state, threads, permissions and release. Examples use Kotlin and Jetpack Compose.

## Contents

1. Anatomy of a project
2. The building blocks
3. The lifecycle
4. Compose basics
5. State
6. Coroutines and threads
7. Navigation
8. Background work
9. Permissions
10. Storing data
11. Looks, languages and accessibility
12. Performance
13. Debugging tools
14. Building and signing
15. Releasing
16. Exercises and checklist

---

## 1. Anatomy of a project

| File or folder | Purpose |
|---|---|
| `AndroidManifest.xml` | Declares components and permissions |
| `settings.gradle.kts` | Which modules exist |
| `build.gradle.kts` (project and app) | Plugins, SDK levels, dependencies |
| `gradle/libs.versions.toml` | Library versions in one place |
| `src/main/java` or `kotlin` | Code |
| `src/main/res` | Strings, icons, themes, XML |
| `src/test`, `src/androidTest` | Tests |

| Setting | Meaning |
|---|---|
| `applicationId` | The app's unique identity. Fixed once published |
| `minSdk` | Oldest Android you support |
| `targetSdk` | Android behaviour you have tested for |
| `compileSdk` | APIs available when building |
| `versionCode` | Whole number, higher for each upload |
| `versionName` | What users see |

Raising `targetSdk` can change how your app behaves. Read the behaviour changes and test.

## 2. The building blocks

| Component | What it is |
|---|---|
| Activity | A window with UI. Many apps have only one |
| Service | Work without a screen |
| BroadcastReceiver | Reacts to system or app messages |
| ContentProvider | Shares data with other apps |

An **Intent** is a message asking to start something, in your app or another.

## 3. The lifecycle

The system, not your app, decides when things start and stop.

```text
onCreate -> onStart -> onResume   (visible and in use)
                          |
                       onPause    (losing focus)
                          |
                       onStop     (not visible)
                          |
                       onDestroy
```

Two things surprise beginners:

- **Configuration change** (rotation, language, theme, window size): the Activity is usually destroyed and created again.
- **Process death:** in the background, Android may kill your app to free memory. Later it returns the user to the same screen, with your variables gone.

Test process death: open a screen, type something, press Home, run the command below, then reopen the app.

```bash
adb shell am kill com.example.myapp
```

## 4. Compose basics

A **composable** is a function that describes UI. When state it reads changes, Compose runs it again. This is **recomposition**.

```kotlin
@Composable
fun Greeting(name: String) {
    Text("Hello, $name")
}
```

- A composable can run many times. Don't start network calls or write to a database directly in its body.
- Order modifiers with care: padding before background looks different from after.
- In lists use `LazyColumn`, and give items a stable `key`.

Side effects belong in effect functions:

```kotlin
@Composable
fun DetailScreen(id: Long, load: suspend (Long) -> Unit) {
    LaunchedEffect(id) {
        load(id)          // runs when the screen appears and when id changes
    }
}
```

## 5. State

| Where | Survives recomposition | Survives rotation | Survives process death |
|---|---|---|---|
| Plain variable | No | No | No |
| `remember` | Yes | No | No |
| `rememberSaveable` | Yes | Yes | Yes (small values) |
| `ViewModel` | Yes | Yes | No |
| `SavedStateHandle` | Yes | Yes | Yes (small values) |
| Database or DataStore | Yes | Yes | Yes |

```kotlin
@Composable
fun NameField() {
    var name by rememberSaveable { mutableStateOf("") }
    TextField(value = name, onValueChange = { name = it }, label = { Text("Name") })
}
```

**State hoisting:** move state up, pass values down and events up. It makes composables reusable and testable.

```kotlin
@Composable
fun NameInput(name: String, onNameChange: (String) -> Unit) {
    TextField(value = name, onValueChange = onNameChange)
}
```

Screen data belongs in a `ViewModel` as a `StateFlow`. [Guide 9](09-project-structure.md) has a complete example.

## 6. Coroutines and threads

The **main thread** draws the screen and handles touches. Block it and the app freezes. The system may show "app isn't responding".

- A `suspend` function can pause without blocking.
- `viewModelScope` cancels work when the ViewModel is cleared.
- `Dispatchers.IO` is for files and other blocking work. Retrofit and Room suspend functions already handle it.

```kotlin
suspend fun readText(file: File): String = withContext(Dispatchers.IO) {
    file.readText()
}
```

Avoid `GlobalScope`. Don't catch `CancellationException` without throwing it again.

## 7. Navigation

- Use the official navigation library for your setup and let one place know all destinations.
- Pass IDs between screens, not large objects. Load the data in the destination.
- Handle the Back gesture and check it on every screen.
- Deep links are input from outside: validate them.

## 8. Background work

| Need | Use |
|---|---|
| Work while the screen is open | Coroutines |
| Deferrable work that must finish later, such as sync | WorkManager |
| Ongoing work the user is aware of, such as navigation or playback | Foreground service |
| A precise alarm the user asked for | AlarmManager, with its restrictions |
| Messages from your server | Push messaging |

Android limits background work to save battery, and some manufacturers limit it more. Test on real devices.

## 9. Permissions

Declare in the manifest:

```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
```

`INTERNET` is granted at install. Sensitive ones must also be requested while the app runs:

```kotlin
@Composable
fun NotificationButton() {
    var result by rememberSaveable { mutableStateOf("Not asked") }
    val launcher = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { granted -> result = if (granted) "Allowed" else "Denied" }

    Column {
        Text(result)
        Button(onClick = {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                launcher.launch(Manifest.permission.POST_NOTIFICATIONS)
            }
        }) { Text("Allow notifications") }
    }
}
```

- Ask when the user reaches the feature, and say why.
- The app must still work, or explain itself, when refused.
- A user can revoke a permission at any time.
- Use system pickers (such as the photo picker) instead of broad storage permissions.
- Apps targeting Android 17 or higher need `ACCESS_LOCAL_NETWORK` to reach devices on the local network.

## 10. Storing data

| Data | Use |
|---|---|
| Small settings | DataStore |
| Structured records | Room |
| Files | App-private storage |
| Files the user should keep | Storage Access Framework or MediaStore |
| Secrets | Encrypt with an Android Keystore key |

Uninstalling removes app-private data. Decide what should be backed up.

## 11. Looks, languages and accessibility

- Put text in `strings.xml`, with translations in `values-xx` folders.
- Support right-to-left languages: use `start` and `end`, not left and right.
- Use `dp` for sizes and `sp` for text.
- Use theme colours so dark mode works.
- Recent target versions draw the app behind the system bars. Handle insets, for example with `Scaffold`.
- Test phones, tablets, split screen and foldables.
- Give meaningful images and icon buttons a `contentDescription`.
- Make touch targets at least 48dp.
- Try TalkBack and the largest font.

## 12. Performance

- Measure before changing.
- Never do slow work on the main thread or inside composable bodies.
- Use lazy lists with keys.
- Load images with an image library that resizes and caches them.
- Judge speed on a **release** build, not debug.

## 13. Debugging tools

```bash
adb devices
adb install -r app-debug.apk
adb logcat '*:E'
adb shell pm clear com.example.myapp     # erases the app's data
```

Android Studio also has Layout Inspector, Database Inspector, Network Inspector and Profiler. [Guide 3](03-errors-and-logs.md) explains crash logs.

## 14. Building and signing

| Build | For |
|---|---|
| Debug | Development. Signed with a debug key |
| Release | Users. Signed with your key, usually shrunk with R8 |

```bash
./gradlew assembleDebug       # APK for testing
./gradlew bundleRelease       # App Bundle for Google Play
./gradlew lint test
```

Create your key with Android Studio (Build, then Generate Signed App Bundle or APK), or:

```bash
keytool -genkeypair -v -keystore upload.jks -keyalg RSA -keysize 2048 \
  -validity 10000 -alias upload
```

Back up the file and passwords, and keep them out of Git.

Always test the release build on a real phone. Shrinking can break code that uses reflection or serialization. Keep each release's `mapping.txt`.

## 15. Releasing

These rules change often. This summary reflects early January 2027, so confirm each one in the official documentation.

### Google Play

- New apps and updates for phones must target Android 16 (API 36) or higher, required since 31 August 2026. Google has said the next step, API 37, applies to new apps and updates in **August 2027**, so treat that as the date to plan for and check the policy page for the day.
- Upload an App Bundle (`.aab`) and use Play App Signing.
- A personal developer account created after 13 November 2023 needs a closed test with at least 12 testers opted in for 14 days in a row before applying for production.
- Prepare a store listing, screenshots, privacy policy, Data safety form and content rating.
- Use testing tracks first, then a gradual rollout.

Other deadlines that are already fixed and easy to miss:

| Date | What it is | Who it hits |
| --- | --- | --- |
| 1 February 2027 | Updates without 16 KB memory-page support cannot be released | Apps with native code, Flutter and React Native included, targeting Android 15 or higher |
| 31 August 2027 | Play Billing Library 9 becomes the minimum (extension to 1 November 2027) | Apps selling in-app purchases or subscriptions |
| 25 August 2027 | Play Console declaration required to use the local-network permission | Apps targeting API 37 that reach devices on the Wi-Fi |

If your live app still targets API 34 or lower, it is already only visible to new users on devices running an Android version at or below that target, and the extension window closed on 1 November 2026. Move to 36 first, ship it, then take 37 as a separate release: two behaviour-change sets in one rollout make any regression very hard to attribute.

### Outside Google Play

Google's **developer verification** starts its global rollout this month, January 2027, and widens over several months to all countries and every installation source on certified devices.

- Every app must be registered to a verified developer, by package name and signing key. Registration takes minutes, and Google says over 99 % of installs are already covered.
- **`adb install` is exempt.** Apps you install over USB for your own testing are not affected, and there is no 24-hour wait for them.
- A user who installs an APK from an *unverified* developer goes through the "advanced flow": enable *Allow apps from unverified developers*, confirm, restart, re-authenticate, wait 24 hours once, then choose a seven-day or indefinite permission. Every such install still shows a warning.
- **Accounts:** a full distribution account needs identity verification and a one-time US$25 fee (an organisation also needs a D-U-N-S number, which can take up to 28 days, and a verified website). A **limited distribution account** is free, needs no government ID, and shares an app with up to 50 authorised devices — the right choice for students, classes and personal use.
- Google's guidance to app stores asks developers to register by **1 March 2027**, so if you hand APKs to other people, register before that rather than waiting for your country's date.

### Before each release

1. Raise `versionCode`.
2. Run tests and lint.
3. Build the release version.
4. Install it fresh, then test updating from the previous version with existing data.
5. Tag the commit in Git ([guide 1](01-git.md)).
6. Watch crash reports after release.

## 16. Exercises and checklist

1. Rotate the screen in your app. What is lost?
2. Do the process death test from section 3.
3. Turn on airplane mode and use every screen.
4. Deny every permission and use every screen.
5. Switch to dark mode, a right-to-left language and the largest font.

- [ ] State survives rotation and process death where it matters
- [ ] No slow work on the main thread
- [ ] Refused permissions are handled
- [ ] Offline and error states exist
- [ ] Release build tested on a real device
- [ ] Signing key backed up
- [ ] Current store rules checked

## Go deeper

- [Kotlin and Android learning roadmap](../../android/kotlin-android-learning-roadmap.md)
- [Build and toolchains](../../android/build-and-toolchains/README.md)
- [Signing and release](../../android/signing-and-release/README.md)
- [adb and Gradle cheat sheet](../../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md)
- [Release automation reference](../../android/signing-and-release/release-automation-reference.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Android behaviour was checked against the current Android developer documentation in January 2027: the Android 17 (API 37) `ACCESS_LOCAL_NETWORK` permission and its Play declaration, the Play target-API step from API 36 to API 37 in August 2027, the 16 KB page-size and Billing Library deadlines, and the developer-verification global rollout that began in January 2027 with `adb` exempt and the advanced flow for unverified developers. No app was built or installed here. Source-only review: nothing in it was executed end to end on the target stack.
