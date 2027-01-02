# Guide 3: Reading Errors and Logs

[Programming foundations](README.md) · [Learning and research](../README.md)

An error message is the program telling you what went wrong. Many people copy it to AI without reading it. Reading it first makes you much faster.

## Contents

1. How to read any error
2. Python tracebacks
3. Common Python, Flask and Django errors
4. JavaScript and Vue errors
5. Android: Logcat and crashes
6. Android build errors
7. Server logs on Linux
8. Writing your own logs
9. A debugging method
10. Debuggers
11. Asking for help
12. Practice
13. Cheat sheet

---

## 1. How to read any error

Find these four things:

1. **Type**: what kind of problem (`KeyError`, `NullPointerException`).
2. **Message**: the details.
3. **Location**: the file and line number, in *your* code.
4. **Path**: how the program got there (the stack trace).

Then remember:

- The **first** error is usually the real one. Later errors are often its effects.
- Skip lines from libraries at first. Look for your own file names.
- Note **when** it happens: at start, on a click, only in production, only on one phone.
- Read the whole message slowly. It often names the fix.

## 2. Python tracebacks

Read Python from the **bottom up**.

```text
Traceback (most recent call last):
  File "/srv/app/.venv/lib/python3.13/site-packages/flask/app.py", line 917, in full_dispatch_request
    rv = self.dispatch_request()
  File "/srv/app/app.py", line 24, in create_task
    title = data["title"]
KeyError: 'title'
```

- Last line: `KeyError: 'title'`. The dictionary has no key `title`.
- The line above: it happened in `app.py`, line 24, in `create_task`. That is your code.
- Higher lines: library code that called yours.

Fix: check the input.

```text
title = data.get("title")
if not title:
    return jsonify(error="title is required"), 422
```

You may see two tracebacks joined by one of these sentences:

- `During handling of the above exception, another exception occurred`: your error handling failed too. Look at both, starting with the first.
- `The above exception was the direct cause of the following exception`: the first one is the root.

## 3. Common Python, Flask and Django errors

### Python

| Error | Usual cause |
|---|---|
| `ModuleNotFoundError` | Package not installed, or virtual environment not activated |
| `ImportError ... circular import` | Two files import each other |
| `SyntaxError` / `IndentationError` | Typo, missing bracket or colon, mixed spaces |
| `NameError` | Variable used before it exists, or misspelled |
| `TypeError` | Wrong kind of value, or wrong number of arguments |
| `AttributeError: 'NoneType' object has no attribute ...` | Something returned `None` and you used it anyway |
| `KeyError` | Missing dictionary key |
| `IndexError` | Position past the end of a list |
| `ValueError` | Right type, bad value, such as `int("abc")` |
| `FileNotFoundError` | Wrong path. Relative paths depend on where you started the program |
| `PermissionError` | The user running the program may not access the file |
| `OSError: Address already in use` | Another program uses that port |

Check which Python you are using:

```bash
which python
python -m pip list
```

### Django

| Error | Usual cause |
|---|---|
| `DisallowedHost` | Add the IP or domain to `ALLOWED_HOSTS` |
| `OperationalError: no such table` | Run `python manage.py migrate` (after `makemigrations` if you changed models) |
| `CSRF verification failed` | Token not sent, or origin not trusted |
| `TemplateDoesNotExist` | Wrong template path or settings |
| `ImproperlyConfigured` | A setting is missing or wrong. The message says which |
| `IntegrityError` | A database rule was broken, such as a duplicate value |
| `DoesNotExist` | `.get()` found nothing. Use `get_object_or_404` in views |
| `MultipleObjectsReturned` | `.get()` found more than one |

### Flask

| Error | Usual cause |
|---|---|
| `Working outside of application context` | Database or `current_app` used outside a request. Use `with app.app_context():` |
| `405 Method Not Allowed` | The route does not list that method |
| `BuildError` | `url_for` got a wrong function name or missing value |
| `404` for a route that exists | The module with the route or blueprint was never imported or registered |

## 4. JavaScript and Vue errors

Open the browser with F12 and look at **Console** and **Network**.

```text
Uncaught TypeError: Cannot read properties of undefined (reading 'title')
    at TaskItem.vue:14:22
    at renderComponentRoot (runtime-core.js:...)
```

Read JavaScript stack traces from the **top**. The first line with your file is the place.

| Message | Usual cause |
|---|---|
| `Cannot read properties of undefined` | Data not loaded yet, or wrong property name |
| `x is not a function` | Wrong import, or the value isn't what you think |
| `x is not defined` | Missing import or declaration |
| `Failed to fetch` | Server down, wrong address, blocked by CORS or mixed content |
| `Unexpected token '<' ... is not valid JSON` | You got an HTML page (often 404 or `index.html`) and parsed it as JSON |
| `[Vue warn]: Property ... was accessed during render but is not defined` | Typo, or missing from `<script setup>` |
| `[Vue warn]: Failed to resolve component` | Component not imported |

Guard against data that has not arrived:

```text
{{ user?.name ?? 'Loading…' }}
```

**npm errors:** scroll up to the first lines marked as errors. The last lines are often only a summary.

**Production only:** the built code is compressed. Source maps connect it back to your files.

## 5. Android: Logcat and crashes

In Android Studio open **Logcat**. A crash looks like this:

```text
E AndroidRuntime: FATAL EXCEPTION: main
E AndroidRuntime: Process: com.example.tasks, PID: 12345
E AndroidRuntime: java.lang.RuntimeException: Unable to start activity ...
E AndroidRuntime:     at android.app.ActivityThread.performLaunchActivity(...)
E AndroidRuntime: Caused by: java.lang.NullPointerException
E AndroidRuntime:     at com.example.tasks.MainActivity.onCreate(MainActivity.kt:31)
```

1. Find `FATAL EXCEPTION`.
2. Find the **last** `Caused by`. That is the root cause.
3. Under it, find the first line with your package name.
4. Open that file and line.

Useful Logcat filters:

```text
package:mine level:error
tag:TaskRepository
```

From a terminal:

```bash
adb devices
adb logcat -c                       # clear old messages
adb logcat '*:E'                    # errors only
adb logcat --pid=$(adb shell pidof -s com.example.tasks)
```

### Frequent Android errors

| Error | Usual cause |
|---|---|
| `NullPointerException` | Using something that is empty, often from Java code or `!!` |
| `UninitializedPropertyAccessException` | A `lateinit` value used too early |
| `IllegalStateException` | Something done at the wrong moment. Read the message |
| `NetworkOnMainThreadException` | Network call on the UI thread |
| `SecurityException` | Missing permission |
| `ActivityNotFoundException` | Activity not in the manifest, or no app can handle the intent |
| `CLEARTEXT communication ... not permitted` | Plain HTTP blocked |
| `ConnectException: ... ECONNREFUSED` | Nothing listening at that address. `localhost` means the phone |
| `SocketTimeoutException` | Server unreachable or too slow |
| `OutOfMemoryError` | Often very large images |

**Release crashes only:** code shrinking (R8) renames things. Keep the `mapping.txt` file of each release to decode the stack trace, and check your keep rules if serialization or reflection breaks.

## 6. Android build errors

Gradle output is long. Look for:

```text
* What went wrong:
```

Also look for lines that start with `e:`, which are Kotlin compile errors with file and line.

```bash
./gradlew assembleDebug --stacktrace
./gradlew clean
```

Common causes: a missing dependency or repository, versions that don't fit together (Kotlin, Gradle plugin, libraries), the wrong JDK, or a missing `local.properties` SDK path.

When AI suggests upgrading many versions at once, commit first and change one thing at a time.

## 7. Server logs on Linux

A production server has no screen to show errors, so read the logs.

### Your app's service

```bash
sudo systemctl status myapp
sudo journalctl -u myapp -n 100                  # last 100 lines
sudo journalctl -u myapp -f                      # follow live
sudo journalctl -u myapp --since "10 min ago"
sudo journalctl -u myapp -p err
```

### Nginx

```bash
sudo tail -n 50 /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

An access log line:

```text
192.168.1.20 - - [02/Jan/2027:10:15:32 +0100] "POST /api/tasks HTTP/1.1" 500 145 "-" "okhttp/4.12.0"
```

Who (`192.168.1.20`), when, what (`POST /api/tasks`), result (`500`), size (145 bytes), client (`okhttp`, so an Android app).

### Searching

```bash
grep -i "error" app.log
grep -B 5 -A 20 "Traceback" app.log      # 5 lines before, 20 after
grep " 500 " /var/log/nginx/access.log
less +G app.log                          # open at the end, q to quit
```

## 8. Writing your own logs

Logs you write today help you next month.

### Python

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger(__name__)


def save_task(task_id, user_id):
    log.info("Saving task %s for user %s", task_id, user_id)
    try:
        pass  # save here
    except Exception:
        log.exception("Could not save task %s", task_id)  # includes traceback
        raise
```

### Django (`settings.py`)

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
```

### Android

```text
private const val TAG = "TaskRepository"

Log.d(TAG, "Loading tasks")
Log.e(TAG, "Could not load tasks", exception)
```

### JavaScript

```js
console.log('tasks', [{ id: 1 }])
console.table([{ id: 1, title: 'Buy milk' }])
console.error('Save failed')
```

### Levels

| Level | Use |
|---|---|
| DEBUG | Details while developing |
| INFO | Normal events |
| WARNING | Strange, but still working |
| ERROR | Something failed |
| CRITICAL | The app can't continue |

### Never log

Passwords, tokens, session cookies, secret keys, card numbers, or more personal data than you need. Logs get copied and shared.

### Don't hide errors

```python
def risky():
    raise ValueError("boom")

# Bad: the problem disappears silently
try:
    risky()
except Exception:
    pass
```

AI sometimes writes this to "fix" a crash. The crash is gone, the bug is still there. Search your code for it.

## 9. A debugging method

1. **Reproduce.** Find the exact steps that cause it.
2. **Read** the error and logs.
3. **Shrink.** What is the smallest case that still fails?
4. **Guess** one cause. Say it in a sentence.
5. **Test** the guess with a log line or breakpoint.
6. **Change one thing.**
7. **Verify** with the same steps.
8. **Add a test** so it stays fixed.

If it worked yesterday, ask what changed: `git log`, `git diff`. Git can also search for the bad commit:

```bash
git bisect start
git bisect bad                 # current version is broken
git bisect good abc1234        # this old one worked
# test, then answer: git bisect good OR git bisect bad
git bisect reset               # when finished
```

For "works on my machine" problems, compare versions, environment variables, database contents, file paths, permissions and upper/lower case in file names (Linux cares).

## 10. Debuggers

A breakpoint pauses the program so you can look at the values.

- **Python:** put `breakpoint()` in the code. Then `n` next line, `s` step into, `p name` print, `c` continue, `q` quit. Use only in development.
- **Browser:** write `debugger;` or click a line number in the Sources tab.
- **Android Studio:** click next to a line number and press the bug (Debug) button.

## 11. Asking for help

Give AI or a person this:

```text
What I did:
What I expected:
What happened (full error, as text):
Relevant code:
Versions:
What changed recently:
What I already tried:
```

Remove passwords, tokens, public IPs and personal data first.

Then ask: "Explain the cause before you suggest a fix." If the answer doesn't match the line in the error, be suspicious.

## 12. Practice

What is wrong in each?

**A**

```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(user["email"])
TypeError: 'NoneType' object is not subscriptable
```

**B**

```text
SyntaxError: Unexpected token '<', "<!DOCTYPE "... is not valid JSON
```

**C**

```text
Caused by: java.net.ConnectException: Failed to connect to localhost/127.0.0.1:8000
```

**D**

```text
502 Bad Gateway
```

**Answers:** A: `user` is `None`, so find out why the lookup returned nothing. B: the server sent HTML, so check the URL and status in the Network tab. C: on a phone or emulator `localhost` is the device itself. D: Nginx can't reach the app, so check `systemctl status` and `journalctl`.

## 13. Cheat sheet

```text
Python      read from the bottom
JavaScript  read from the top, find your file
Android     FATAL EXCEPTION -> last "Caused by" -> first line with your package
Gradle      "What went wrong" and lines starting with "e:"
Server      systemctl status, journalctl -u NAME -f, nginx error.log
Method      reproduce, read, shrink, guess, test, change one thing, verify
```

## Go deeper

- [Symptom index](../../library/symptom-index.md)
- [Processes, signals and safe termination](../../systems/linux/process-management-and-signals.md)
- [adb and Gradle cheat sheet](../../android/build-and-toolchains/adb-and-gradle-cheat-sheet.md)
- [Build-cache troubleshooting](../../android/build-and-toolchains/build-cache-troubleshooting.md)
- [Git troubleshooting playbook](../../git/git-troubleshooting-playbook.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Traceback shapes and framework error names were checked against the current Python, Django, Flask and Android documentation; the sample logs are illustrative. Nothing was run here. Source-only review: nothing in it was executed end to end on the target stack.
