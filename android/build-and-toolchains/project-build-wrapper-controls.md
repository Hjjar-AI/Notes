# Controls for a customized Android build wrapper

What a project's `gradlew` or build script may override, and patterns to reuse. `PROJECT` and `project` stand for your own prefix. These are conventions a project implements, not Gradle switches.

[Android](../README.md) · [Toolchains and caches](android-toolchains-shared-sdks-and-gradle-caches.md)

## Read the launcher first

A wrapper may replace your Gradle user home, redirect build output, reserve a version or copy APKs. Studio, direct Gradle and Windows can skip those POSIX blocks and use stored values. A helper's `--check` may still install or change things.

Pins used together in one setup: a pinned Gradle with checksum, a named SDK and build tools, a JDK runtime that differs from the compile target (e.g., JDK 21 with target 17, used in ShiftReport and Lects). Checking a launcher's file name or a wrapper checksum does not authenticate a manually selected installation.

## Homes, caches and output

| Control | Pattern | Example |
| --- | --- | --- |
| Gradle user home | Per account; if the wrapper forces it, an explicit `-g` should still win | Forced to `$HOME/.gradle` (Mukhtabir) |
| Project cache and output | Namespace per checkout, such as the first 16 hex characters of SHA-256 of its physical path | Mukhtabir; ShiftReport uses one namespace per account, so two checkouts need distinct `--project-cache-dir` and build-root values |
| Read-only dependency seed | `GRADLE_RO_DEP_CACHE`, with an optional ignored local-property alias | Select the directory above `modules-2`; a bad seed can fail before Gradle starts, even for `--stop` |
| Gradle executable or tools root | An override variable or ignored property | `MUKHTABIR_GRADLE_HOME`, `MUNASSIQ_ANDROID_TOOLS_ROOT` |

Moving a checkout changes a path-hash namespace; recompute it. Changing the dependency home does not isolate a fixed output directory.

## Exported APKs

A wrapper may copy artifacts to a per-variant Desktop folder with versioned names, overridable by property (used in Mukhtabir, ShiftReport). Keep publication a separate step over an already verified artifact (used in Lects). Compile-only creates no APK, and an old exported file does not prove the last run packaged anything.

## Version reservation

- Keep an explicit off switch (`-Pproject.autoVersion=false`) and require `versionCode` and `versionName` overrides together.
- Reserve once per packaging invocation and share it across variants; a failure or cancellation consumes the number.
- Lock a directory and replace the counter atomically; skip reservation for help, version and dry runs.
- State the time zone if the version name carries a date (`major.minor.patch.YYYYMMDD` in Mukhtabir and ShiftReport).
- Install tasks can count as packaging. A local lock cannot keep two offline machines from choosing the same number.

## Signing inputs

- Debug: an ignored `debug.keystore` property plus a `PROJECT_DEBUG_KEYSTORE` override. Decide what a present but blank variable means (it shadows the property in one project and is ignored in another). A selected unreadable file must fail; no selection means the account's standard debug key. See [shared debug signing](../signing-and-release/shared-debug-signing-across-accounts.md).
- Release: `PROJECT_KEYSTORE_FILE`, `PROJECT_KEY_ALIAS`, store and key passwords, or an ignored protected `keystore.properties`. No debug fallback, and reject validation builds.

## Server settings at build time

- Know whether a value is a Gradle property or an environment variable: `-PPROJECT_API_BASE_URL=...` is not set by exporting a variable of the same name.
- Record the precedence between build value, properties files and a server saved on the phone.
- A validation configuration can point at a reserved, non-connecting address for debug builds only (used in Lects).
- Ship only a public certificate or CA in the app, never a private key. Client configuration files are separate from server secrets.

*From a source inspection of several projects on 26 October 2026; nothing was run.*
