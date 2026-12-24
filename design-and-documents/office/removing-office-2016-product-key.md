---
title: Removing Office 2016 Product Key
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Removing Office 2016 Product Key

Use the Office Software Protection Platform (`OSPP.VBS`) script to remove an installed key when switching licenses, resolving license conflicts, or troubleshooting activation. This also covers systems with multiple installed keys.

## Requirements and command prompt

Office 2016 must be installed. Run Command Prompt or PowerShell as administrator: press `Windows + X`, select **Command Prompt (Admin)** or **Windows PowerShell (Admin)**, and accept the User Account Control prompt. Alternatively, search for `cmd`, right-click it, and choose **Run as administrator**.

## 1. Choose the installation path

| Office | Windows | Status command |
|---|---|---|
| 32-bit | 32-bit | `cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /dstatus` |
| 32-bit | 64-bit | `cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /dstatus` |
| 64-bit | 64-bit | `cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /dstatus` |

Use the same script path for status checks and removal.

## 2. Identify, remove, and verify the key

Run the applicable `/dstatus` command. Example output:

```text
LICENSE NAME: Office 16, OfficeProPlusR_Subscription1 edition
LICENSE DESCRIPTION: Office 16, RETAIL channel
LICENSE STATUS: ---LICENSED---
Last 5 characters of installed product key: XXXXX
```

Copy the key's **last five characters** exactly; the source notes that case sensitivity may matter. Replace `XXXXX` in the removal command:

```batch
cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /unpkey:XXXXX
```

Leave a space between the quoted script path and `/unpkey`. Run `/dstatus` again to verify removal.

### Examples by installation

32-bit Office on 64-bit Windows:

```batch
cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /dstatus
cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /unpkey:ABCDE
```

64-bit Office on 64-bit Windows:

```batch
cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /dstatus
cscript "C:\Program Files\Microsoft Office\Office16\OSPP.VBS" /unpkey:FGHIJ
```

Complete workflow for a sample key ending in `12345`:

```batch
cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /dstatus
cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /unpkey:12345
cscript "C:\Program Files (x86)\Microsoft Office\Office16\OSPP.VBS" /dstatus
```

## Troubleshooting

| Symptom | Cause and response from the source |
|---|---|
| `Input Error: There is no file extension in '...OSPP.VBS\unpkey:xxxxx'` | Incorrect syntax, missing space, or wrong path. Verify the installation path and use `OSPP.VBS" /unpkey` with a space after the quote. |
| `ERROR CODE: 0xC004F056` | KMS activation issue. Retry removal. If it persists, the key may be tied to KMS; consider reinstalling Office, using Microsoft's Office Deployment Tool (ODT), or contacting Microsoft Support. |
| License returns after restart | Check whether your signed-in Office account supplies a license. In **Control Panel → Credential Manager**, remove Office-related credentials. For advanced registry troubleshooting, back up the registry, then inspect `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Office\16.0\Common\Licensing` and remove problematic entries. |

## Expected result and resources

The removed license should disappear from `/dstatus`. Office may prompt for activation or revert to a trial or unlicensed state. Always double-check the installation path, copy the five characters accurately, run with administrator privileges, and verify removal.

Use the **Office Deployment Tool** for advanced license management and **Microsoft Support** for persistent activation problems. Back up the registry before editing it.

*Source last-updated label: 2026.*
