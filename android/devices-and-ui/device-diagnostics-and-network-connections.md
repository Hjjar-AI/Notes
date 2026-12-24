---
title: Android - Device Diagnostics and Network Connections
---

# Android - Device Diagnostics and Network Connections

[Android guides](../README.md) · [Build troubleshooting](../build-and-toolchains/build-cache-troubleshooting.md#source-build-and-ksp-troubleshooting)

Use installed platform-tools and an authorized development device. Record the exact action, expected/actual result, app/source revision, device/OS, file provider, and error. Distinguish a failed read, failed local save, failed upload, and failed remote publication. A clean Logcat or an existing file does not prove success.

## Capture one reproduction

Unlock the phone, enable/authorize USB debugging, and inspect `adb devices -l`. With several devices, pass `-s SERIAL` to every command. Windows may need a device driver; Linux may need appropriate udev permissions. Do not run adb or builds as root to bypass an unexplained permission failure.

```bash
adb devices -l
adb shell dumpsys package PACKAGE_NAME
adb shell pidof PACKAGE_NAME
adb logcat --pid=PID -v threadtime
```

Substitute the real package/PID. Refresh PID after an app restart. Save logs to an ignored local file if needed, reproduce once, then stop capture. Do not erase previous logs merely to collect a new incident. Some validation/import failures appear only in app feedback; record their text and stage too.

With explicit device-inspection scope, useful read-only diagnostics include:

| Concern | Tool |
| --- | --- |
| Crash | `adb logcat -b crash -d` |
| ANR | `adb shell dumpsys activity lastanr` |
| Activities/navigation | `adb shell dumpsys activity activities` |
| Memory | `adb shell dumpsys meminfo PACKAGE_NAME` |
| Rendering/frame data | `adb shell dumpsys gfxinfo PACKAGE_NAME` |
| Background scheduling | `adb shell dumpsys jobscheduler`, `adb shell dumpsys deviceidle` |
| Screenshot | `adb exec-out screencap -p > local-debug.png` |

UI hierarchy dumps can contain private text and need temporary device-file creation/pull/cleanup. Do not run a competing hierarchy/instrumentation session. Wait for native search/picker results to settle, identify the exact target, then interact; account for screenshot scaling. Picker timeout alone does not establish import failure. Physical interaction needs the owner's availability and device scope.

Bug reports, screenshots, UI dumps, encrypted databases and Logcat may contain sensitive records or credentials. Keep them local/redacted. Do not clear app data, uninstall, reset storage, or restore backups merely to reproduce a defect. Encrypted database bytes are not an ordinary readable SQLite file.

## Reach a development server

| Client | Host interpretation |
| --- | --- |
| Android emulator | `10.0.2.2` is the emulator's special route to the host loopback |
| Physical phone over LAN | Use the reachable host LAN address and actual backend port |
| Physical phone over authorized adb reverse | `adb reverse tcp:PORT tcp:PORT` forwards the phone port to the host port |
| Phone `localhost` without forwarding | The phone itself |

Check the server bind address, actual port, firewall, network route and app origin policy. Do not hardcode a workstation IP into reusable source. A bind to `0.0.0.0` is a listening selection, not an address to enter as a destination.

API base formats differ: one source accepts an origin or an `/api/v1/` URL with a deployment prefix; another build helper requires an **origin only**, with no path. Validate against the actual client rather than stripping/preserving paths by guesswork. Imported connection files are convenience metadata, not proof of server identity, account authority, or permission to merge profiles.

## HTTP and private HTTPS

Prefer HTTPS. If a development client intentionally supports HTTP, restrict it to the selected origin and keep the explicit policy/confirmation. Never silently downgrade HTTPS.

For private HTTPS, validate both chain and hostname/IP. A certificate for an IP address needs that IP in its IP Subject Alternative Name. Embed/distribute only public certificates or public issuing-CA certificates; private server keys and Firebase service-account keys never belong in an Android app. Verify a private certificate/fingerprint through a trusted channel before distributing trust.

Use declarative Network Security Config with narrowly scoped trust where appropriate. Trusting an issuing CA can allow leaf renewal; replacing the trusted root or a directly trusted self-signed leaf may require an app trust update before the server switch. A public-CA domain can remove a private trust dependency after deliberate configuration and client rollout. Never install a trust-all manager or disable hostname verification.

Older-device trust, actual handshakes and proxy behavior need device verification. XML/resource checks and copying a PEM are not TLS evidence. Keep Django hosts, CORS/CSRF, secure cookies and trusted proxy scheme aligned with the selected origin; an HTTPS listener alone does not fix application-origin settings.

## Files, encoding and providers

Check exact selected file, timestamp, byte length, provider and error. For CSV, validate header/order, UTF-8/BOM policy, quoting, schema, duplicate identity rules and oversized/extra columns without printing private rows. Preserve numeric/string IDs, negative values, leading zeros and long numbers; spreadsheet scientific notation or `.0` coercion can corrupt identity. Do not assume ordinary Excel CSV can represent an app-specific signed/encrypted bundle or metadata envelope.

Separate preparation, review and commit outcomes. “Saved locally; synchronization failed” does not authorize repeating the local mutation. A zero-byte export is invalid even if a provider reports a created name; verify output and use a fresh owned destination rather than overwriting unrelated files.

## References

[adb](https://developer.android.com/tools/adb), [emulator networking](https://developer.android.com/studio/run/emulator-networking), [Network Security Config](https://developer.android.com/privacy-and-security/security-config). Source-specific connection precedence and envelope rules remain in the [project tooling map](../../projects/shared-android-tooling.md) and [source map](../../library/guide-sources-and-checks.md#historical-project-extraction).
