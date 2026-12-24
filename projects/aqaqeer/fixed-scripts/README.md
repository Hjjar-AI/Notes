---
title: Aqaqeer corrected verification scripts
---

# Corrected verification scripts

Copies of five scripts from the Aqaqeer project with defects fixed on 23 December 2026. Copy them over the originals after review.

[Aqaqeer index](../README.md)

| Script | Fix |
| --- | --- |
| [ui_step.py](ui_step.py) | Fresh reports are found by comparing with a snapshot, not the clock |
| [acceptance_phone.py](acceptance_phone.py) | Safety checks no longer use `assert` |
| [acceptance_ui_review.py](acceptance_ui_review.py) | Same |
| [run-real.py](run-real.py) | Phone credentials are removed first; one failed cleanup step no longer skips the rest |
| [run_android_suite.py](run_android_suite.py) | The undefined `ADB` name is gone; cleanup steps are independent |

Set `ANDROID_SERIAL` before running `ui_step.py` or the acceptance scripts; the phone serial is no longer stored in them. The acceptance scripts also read `ADB` (default `adb`), and `acceptance_phone.py` needs `ANDROID_HOME`. `run-real.py` reads `ADB` too.

Checked by compiling and with fake `adb` and Telegram calls for the two cleanup scripts, not on a phone or against Telegram.

## All files in this folder

- [acceptance_phone.py](acceptance_phone.py)
- [acceptance_ui_review.py](acceptance_ui_review.py)
- [run-real.py](run-real.py)
- [run_android_suite.py](run_android_suite.py)
- [ui_step.py](ui_step.py)
