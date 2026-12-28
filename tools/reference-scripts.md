---
title: Reference scripts
---

# Reference scripts

Project-neutral versions of scripts from earlier projects, for you or an agent to copy and adapt. Run any of them with `--help` or read the docstring. The Python files need only the standard library unless noted.

[Tools index](README.md)

| Need | Script |
| --- | --- |
| Keep evidence for one build or test run | [run_step.py](testing/run_step.py) |
| Merge an initial run with its retries | [reconcile_junit.py](testing/reconcile_junit.py) |
| Find moved or archived evidence | [resolve_evidence.py](testing/resolve_evidence.py) |
| Check an encrypted format independently (needs `cryptography`) | [verify_aead_vectors.py](testing/verify_aead_vectors.py) |
| Check a Telegram test group, then remove only test messages | [telegram_preflight.py](testing/telegram_preflight.py), [telegram_cleanup.py](testing/telegram_cleanup.py) |
| Run instrumentation tests without harming installed apps | [run_instrumented.py](android/run_instrumented.py) |
| Scripted phone screenshots | [ui_walkthrough.py](android/ui_walkthrough.py) |
| Test recovery from real process death | [process_death.py](android/process_death.py) |
| Sign and verify an APK | [sign_apk.py](android/sign_apk.py) |
| Build several variants, keeping failures | [run_each.py](release/run_each.py) |
| Suggest the next version code | [next_version_code.py](release/next_version_code.py) |
| Scan Git history for secrets | [scan_git_history.py](release/scan_git_history.py) |
| Extract VBA from Office files | [extract_vba.py](vba/extract_vba.py) |

## Agent workflow helpers

These helpers are kept with their reusable skills so each workflow remains self-contained. They are project-neutral and use only the Python standard library.

| Need | Script |
| --- | --- |
| Preview or remove explicitly selected files and empty folders | [prune_empty_dirs.py](../agent-workflows/workspace-cleanup/scripts/prune_empty_dirs.py) |
| Check that an edited document set retained content and structure | [fidelity.py](../agent-workflows/lossless-editing/scripts/fidelity.py), [structure.py](../agent-workflows/lossless-editing/scripts/structure.py) |
| Package new and changed files for safe delivery | [package.py](../agent-workflows/safe-file-delivery/scripts/package.py) |

The helper commands were exercised on synthetic fixtures during the 28 December 2026 integration. They were not run against a live document collection or an external service.

## Design-system helpers

The MIYAAR token builder is source-specific rather than a neutral default. It validates and compiles the supplied Figma extract without network access.

| Need | Script |
| --- | --- |
| Validate and compile MIYAAR tokens into CSS and resolved JSON | [build_tokens.py](../design-and-documents/design-toolkit/skills/miyaar-visual-identity/scripts/build_tokens.py) |

It was exercised on the supplied extract and on synthetic failure fixtures during the 28 December 2026 integration; no live interface or external design service was tested.

## Writing a similar script

1. Take device serials, paths, package names and credentials as arguments, files or environment variables. Never hardcode them.
2. Check prerequisites and refuse early. Do not download or replace tools silently.
3. Confirm ownership before changing anything: if the package, pin or output already exists, stop.
4. Clean up in `finally`, only what this run created, with each step independent so one failure does not skip the rest.
5. Keep secrets out of command lines, output and exception text.
6. Do not use `assert` for safety checks; `python -O` removes it.
7. Treat missing or unreadable results as a failure, never as a pass.
8. Try it against fakes before it touches a real device or service.

## Status

These are rewrites, not the original files. They were exercised on 23 December 2026 with fake `adb`, signing tools and Telegram responses, not on a phone, with real keys or against live services. Try each in a safe setup first.
