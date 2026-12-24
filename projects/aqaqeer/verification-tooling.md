# Aqaqeer: verification tooling

Repository: `Hjjar-AI/Aqaqeer`. The scripts stay there because they depend on its build layout; these are the points to remember.

| Script | Purpose |
| --- | --- |
| `android_environment.py`, `build_debug.py` | Find the SDK and Gradle home without downloading; build the Standard and Demo debug flavors |
| `run_android_suite.py` | Unit and device batch on a physical phone, with an optional dedicated Telegram test group |
| `run_restore_process_death.py` | Restore, export and maintenance recovery after real process death |
| `sign_release.py`, `sign_debug.py`, `next_release_code.py` | Isolated signing and a version-code suggestion |
| `scan_history.py` | Pinned history secret scan |
| `verify_crypto_vectors.py` | Public encryption vectors |
| `run_ui_*.py`, `ui_step.py`, `reconcile_ui.py`, `ui_phone_smoke.py`, `acceptance_*.py` | Campaign helpers tied to one phone and workstation |
| `resolve_evidence.py` | Find retained evidence by its original path |

## Before reusing

- **Known defect in the supplied `run_android_suite.py`:** cleanup uses `ADB`, which is never defined (`adb_path` is). The `finally` block stops there, so the credential file with the bot token stays on the phone and the test messages and pin stay in the group. Fix it, and remove `/data/local/tmp/aqaqeer-suite-*.json*` from any phone used with that copy.
- Campaign helpers hardcode a device serial and workstation paths; parameterize both.
- The verification init script is not part of an ordinary checkout.

Related: [test scope and recovery](../../verification-and-recovery/verification-test-scope-evidence-and-recovery.md#testing-real-process-death-from-the-host).

*From Aqaqeer verification scripts supplied on 23 December 2026; not re-run here.*
