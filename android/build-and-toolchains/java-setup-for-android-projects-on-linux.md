---
title: Java Setup for Android Projects on Linux
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Java Setup for Android Projects on Linux

For the expanded JDK/Gradle/SDK distinction and two-account setup, start with the [Android guide index](../README.md).

## Contents

- [TL;DR — the two commands you actually need](#note-section-1)
- [Part 1 — Understand what's happening](#note-section-2)
- [Part 2 — Find a JDK on the system](#note-section-3)
- [Part 3 — Set `JAVA_HOME` for the current shell](#note-section-4)
- [Part 4 — Make it permanent](#note-section-5)
- [Part 5 — Choose the right JDK version for the project](#note-section-6)
- [Part 6 — Point Android Studio at the same JDK](#note-section-7)
- [Part 7 — Full worked example (this session)](#note-section-8)
- [Part 8 — Troubleshooting](#note-section-9)
- [Part 9 — Quick reference card](#note-section-10)
- [Part 10 — Notes for future format / reinstall](#note-section-11)


A reference for setting up `JAVA_HOME` and JDK selection for Android/Gradle builds. Written for Ubuntu/Debian-family systems, but the `find`/`export` commands are portable.

---

<a id="note-section-1"></a>

## TL;DR — the two commands you actually need

```bash
export JAVA_HOME=$HOME/.jdks/jbr-21.0.11
export PATH="$JAVA_HOME/bin:$PATH"
```

Then verify:

```bash
java -version
```

Put those two `export` lines in `~/.bashrc` to make them permanent.

---

<a id="note-section-2"></a>

## Part 1 — Understand what's happening

**The problem:** `./gradlew` prints `ERROR: JAVA_HOME is not set and no 'java' command could be found in your PATH.`

**Why:** Your shell has no Java on its `PATH`. Gradle's wrapper script is a shell script that needs to find a `java` binary to launch Gradle, and it looks in this order:

1. `$JAVA_HOME/bin/java`
2. `java` somewhere in `$PATH`

If neither exists, it bails with that error.

**The fix:** Point `JAVA_HOME` at a JDK installation. Any JDK works for the shell; the *right* JDK depends on what the project needs (see Part 5).

---

<a id="note-section-3"></a>

## Part 2 — Find a JDK on the system

There are three common places a JDK can live on a Linux machine:

| Source | Typical location |
|---|---|
| Downloaded via Android Studio's **Download JDK** button | `~/.jdks/<vendor>-<version>/` |
| Bundled inside Android Studio (JBR) | `<android-studio>/jbr/` |
| Installed via `apt` | `/usr/lib/jvm/java-<version>-openjdk-amd64/` |

### Find Android Studio's bundled JBR

```bash
find ~ /opt /usr/local -maxdepth 4 -type d -iname 'android-studio*' 2>/dev/null
```

Example result: `/home/mhmmd-ali/Android/android-studio` → JBR is at `/home/mhmmd-ali/Android/android-studio/jbr/`.

### Find JDKs downloaded via Android Studio

```bash
ls ~/.jdks/
```

Example: `jbr-21.0.11` → JDK lives at `~/.jdks/jbr-21.0.11/`.

### Find system-installed JDKs

```bash
ls /usr/lib/jvm/
```

Example: `java-17-openjdk-amd64`, `java-21-openjdk-amd64`.

### Nuclear option — find every `java` binary

```bash
find / -name java -type f 2>/dev/null | head -50
```

Slow but conclusive.

### Confirm a candidate JDK actually works

```bash
$HOME/.jdks/jbr-21.0.11/bin/java -version
```

Should print something like:

```
openjdk version "21.0.11" 2024-...
OpenJDK Runtime Environment ...
```

If it prints a version, that path is a valid `JAVA_HOME` candidate.

---

<a id="note-section-4"></a>

## Part 3 — Set `JAVA_HOME` for the current shell

```bash
export JAVA_HOME=$HOME/.jdks/jbr-21.0.11
export PATH="$JAVA_HOME/bin:$PATH"
```

- `JAVA_HOME` must point to the **JDK root** (the folder containing `bin/`), **not** to `bin/java` itself. Common mistake.
- Prepending to `PATH` ensures your chosen JDK wins over any other.
- These exports only affect the current terminal session.

Verify:

```bash
echo $JAVA_HOME
# → /home/mhmmd-ali/.jdks/jbr-21.0.11

java -version
# → openjdk version "21.0.11" ...

which java
# → /home/mhmmd-ali/.jdks/jbr-21.0.11/bin/java
```

If `which java` prints anything other than the JDK you just set, your `PATH` ordering is wrong — make sure your export is prepending, not appending.

---

<a id="note-section-5"></a>

## Part 4 — Make it permanent

Edit `~/.bashrc`:

```bash
nano ~/.bashrc
```

**First, remove any old Java exports you may have added before** (search for lines containing `JAVA_HOME` or `PATH="$JAVA_HOME` and delete them). Leaving multiple conflicting exports at the bottom means the last one wins, which is confusing.

Then add these two lines at the bottom:

```bash
export JAVA_HOME=$HOME/.jdks/jbr-21.0.11
export PATH="$JAVA_HOME/bin:$PATH"
```

Save, then reload:

```bash
source ~/.bashrc
```

Confirm in the *same* shell and in a *fresh* terminal:

```bash
echo $JAVA_HOME
java -version
```

**Note on quoting:** `$HOME` inside single quotes will not expand. In `~/.bashrc`, use either:

```bash
export JAVA_HOME=$HOME/.jdks/jbr-21.0.11        # $HOME expands at source time — fine
export JAVA_HOME="/home/mhmmd-ali/.jdks/jbr-21.0.11"  # absolute path — also fine
```

But if you `echo 'export JAVA_HOME=$HOME/.jdks/jbr-21.0.11' >> ~/.bashrc` from the shell, the single quotes prevent expansion when writing — that's what you want, because you want `$HOME` to be evaluated *when bashrc is sourced*, not when you write the line.

For **zsh** users: same commands, edit `~/.zshrc` instead.

---

<a id="note-section-6"></a>

## Part 5 — Choose the right JDK version for the project

This is the part people get wrong. Every Gradle/AGP/Kotlin version combination has a supported JDK window:

| Gradle | AGP | Kotlin | Works with JDK |
|---|---|---|---|
| 8.x | 8.x | 1.9.x | **17 or 21** |
| 8.9+ | 8.6+ | 2.0+ | 17, 21 |
| 8.13+ | 9.x | 2.2.x | 17, 21, 23 |

**Rules of thumb:**

- **JDK 17** — safest for older AGP (8.5 and below) and Kotlin 1.9.
- **JDK 21** — supported by Gradle 8.5+ and AGP 8.2+. Good modern default.
- **JDK 22+** — only newer Gradle supports it; check the compatibility matrix before using.
- **JDK 25+ (Android Studio JBR on the newest releases)** — usually **too new** for pinned AGP/Kotlin versions in existing projects. Don't use it for building; use a separately installed JDK.

### How to know what a project needs

Look at `settings.gradle.kts` (or `settings.gradle`) in the project root:

```kotlin
plugins {
    id("com.android.application") version "8.5.0"     // AGP
    id("org.jetbrains.kotlin.android") version "1.9.0" // Kotlin
}
```

Also check `gradle/wrapper/gradle-wrapper.properties`:

```
distributionUrl=https\://services.gradle.org/distributions/gradle-8.7-bin.zip
```

Cross-reference those versions in the table above (or the official [Gradle Java compatibility](https://docs.gradle.org/current/userguide/compatibility.html) page) to pick your JDK.

### If the project needs a JDK you don't have

Install from apt (simplest):

```bash
sudo apt update
sudo apt install -y openjdk-17-jdk
# or openjdk-21-jdk
```

Then point `JAVA_HOME` at `/usr/lib/jvm/java-17-openjdk-amd64` (or `-21-`).

Alternatively, use Android Studio:

- **Settings** → **Build, Execution, Deployment** → **Build Tools** → **Gradle** → **Gradle JDK** → **Download JDK…**
- Pick version 17 or 21, any vendor.
- It downloads to `~/.jdks/`.

---

<a id="note-section-7"></a>

## Part 6 — Point Android Studio at the same JDK

If you only set `JAVA_HOME` for the shell, Android Studio's GUI builds will still use whatever it had configured. Keep them in sync:

1. Open Android Studio → **Settings** (Ctrl+Alt+S) → **Build, Execution, Deployment** → **Build Tools** → **Gradle**
2. Under **Gradle JDK**, pick your JDK from the dropdown. Options you'll see:
   - `jbr-21.0.11` (if it was downloaded via Studio)
   - `Embedded JDK` (the `<android-studio>/jbr/` one — avoid for JDK-version-sensitive projects)
   - **Add JDK…** → navigate to `/usr/lib/jvm/java-17-openjdk-amd64` etc.
3. Apply / OK.

**Why this matters:** if the IDE builds with JDK 21 but your terminal builds with JDK 17, you'll get mysterious "works in the IDE, fails on the command line" (or vice versa) behavior.

---

<a id="note-section-8"></a>

## Part 7 — Full worked example (this session)

Starting state: no Java on `PATH`, no `JAVA_HOME`.

```bash
# 1. Try gradle — fails
./gradlew --stop
# ERROR: JAVA_HOME is not set ...

# 2. Hunt for a JDK
ls /opt/android-studio/jbr/bin/java                # not found
ls ~/android-studio/jbr/bin/java                   # not found
find ~ /opt /usr/local -maxdepth 4 \
     -type d -iname 'android-studio*' 2>/dev/null
# → /home/mhmmd-ali/Android/android-studio

# 3. That one has a jbr, but it's JDK 25 — too new for AGP 8.5
export JAVA_HOME=/home/mhmmd-ali/Android/android-studio/jbr
java -version
# → openjdk version "25.0.3" ...    ← bad for this project

# 4. Look for JDKs downloaded by Android Studio
ls ~/.jdks/
# → jbr-21.0.11

# 5. Use that one
export JAVA_HOME=$HOME/.jdks/jbr-21.0.11
export PATH="$JAVA_HOME/bin:$PATH"
java -version
# → openjdk version "21.0.11" ...   ← good

# 6. Make it stick
nano ~/.bashrc        # remove old JAVA_HOME lines, add:
                      #   export JAVA_HOME=$HOME/.jdks/jbr-21.0.11
                      #   export PATH="$JAVA_HOME/bin:$PATH"
source ~/.bashrc

# 7. Build
cd ~/AndroidStudioProjects/RushdPatients
./gradlew --stop
./gradlew :app:assembleDebug
```

---

<a id="note-section-9"></a>

## Part 8 — Troubleshooting

### "Unsupported class file major version NN"

JDK too new for the Gradle/AGP version. `major version 65` = JDK 21, `66` = JDK 22, `67` = JDK 23, `69` = JDK 25.

**Fix:** switch to an older JDK (17 or 21 for AGP 8.5), or upgrade Gradle + AGP.

### "Could not connect to Kotlin compile daemon"

Two causes, usually:

1. **JDK mismatch** — Gradle's JVM and the Kotlin daemon's expectations disagree. Fix by using a supported JDK (17 or 21).
2. **Out of memory** — the JVM ran out of heap starting the daemon. Bump heap in `gradle.properties`:

   ```properties
   org.gradle.jvmargs=-Xmx4096m -XX:MaxMetaspaceSize=1024m
   ```

   Then stop old daemons and retry:

   ```bash
   ./gradlew --stop
   ./gradlew :app:assembleDebug --no-daemon   # last resort
   ```

Gradle's fallback message ("Compile without Kotlin daemon") means it recovered — the build continues, just slower. Only worry if the build actually fails.

### `which java` shows a path different from `$JAVA_HOME/bin/java`

Your `PATH` has another JDK ahead of the one you just exported. Always prepend:

```bash
export PATH="$JAVA_HOME/bin:$PATH"     # correct — prepend
export PATH="$PATH:$JAVA_HOME/bin"     # wrong — appends, loses to earlier entries
```

### Multiple `JAVA_HOME` exports in `~/.bashrc`

The **last** one wins. Open `~/.bashrc`, delete every stale `JAVA_HOME` and `PATH="$JAVA_HOME…` line, keep just one pair. Then `source ~/.bashrc`.

### Android Studio works, terminal doesn't (or vice versa)

They're using different JDKs. Fix Part 6 above.

### `/opt/android-studio/jbr/bin/java: No such file or directory`

Android Studio isn't at `/opt`. Use `find` (Part 2) to locate it. Tarball installs usually end up in `~/android-studio`, `~/Android/android-studio`, `~/Downloads/android-studio`, or `/usr/local/android-studio` depending on how you unpacked it.

### Sanity check — everything at once

```bash
echo "JAVA_HOME      = $JAVA_HOME"
echo "which java     = $(which java)"
echo "java -version  = $(java -version 2>&1 | head -1)"
echo "gradle version = $(cd ~/AndroidStudioProjects/RushdPatients && ./gradlew --version 2>/dev/null | grep Gradle | head -1)"
```

All four lines should agree on the same JDK.

---

<a id="note-section-10"></a>

## Part 9 — Quick reference card

```bash
# ── Find JDKs ─────────────────────────────────────────────
ls ~/.jdks/                                    # Studio-downloaded
ls /usr/lib/jvm/                               # apt-installed
find ~ /opt /usr/local -maxdepth 4 -type d -iname 'android-studio*' 2>/dev/null

# ── Test a candidate ──────────────────────────────────────
$HOME/.jdks/jbr-21.0.11/bin/java -version

# ── Use it ────────────────────────────────────────────────
export JAVA_HOME=$HOME/.jdks/jbr-21.0.11
export PATH="$JAVA_HOME/bin:$PATH"
java -version

# ── Make permanent ────────────────────────────────────────
# add the two export lines to ~/.bashrc, then:
source ~/.bashrc

# ── Build ─────────────────────────────────────────────────
cd ~/AndroidStudioProjects/RushdPatients
./gradlew --stop
./gradlew :app:assembleDebug

# ── If daemon crashes ─────────────────────────────────────
./gradlew :app:assembleDebug --no-daemon
# and consider bumping in gradle.properties:
#   org.gradle.jvmargs=-Xmx4096m -XX:MaxMetaspaceSize=1024m
```

---

<a id="note-section-11"></a>

## Part 10 — Notes for future format / reinstall

After a fresh Linux install or reformat, do these in order:

1. **Install a JDK** — `sudo apt install openjdk-21-jdk` (or 17 if the project is old).
2. **Set `JAVA_HOME` permanently** — append the two `export` lines to `~/.bashrc`.
3. **Open a fresh terminal** and confirm `java -version` works.
4. **Install Android Studio** — it brings its own `jbr/`, which is *not* a substitute for the JDK above.
5. **In Studio**: point **Gradle JDK** at the system JDK, not the embedded one. (Part 6.)
6. **Clone the project** and read `settings.gradle.kts` + `gradle-wrapper.properties` to confirm which JDK version the project wants.
7. **First build**: `./gradlew :app:assembleDebug` — downloads Gradle, dependencies, KSP processors, then compiles. Expect several minutes on a cold cache.
8. **If a Gradle daemon misbehaves**: `./gradlew --stop`, then retry, then `--no-daemon`.

Save this file somewhere like `~/notes/android-java-setup.md` so it survives browser cleanups.
