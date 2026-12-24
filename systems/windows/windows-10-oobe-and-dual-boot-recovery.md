---
title: Windows 10 - OOBE and Dual-Boot Recovery
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:27:38Z
---

# Windows 10 - OOBE and Dual-Boot Recovery

Additional recovered setup note: obtain drivers for the exact device/OS from its manufacturer and compare failures with networking disabled through supported controls. Removing antennas does not reliably disable a radio; a restart loop or error 0x80070057 alone does not prove Wi-Fi-driver corruption or justify deleting partitions. Preserve disks/EFI recovery first. Historical instructions below were not executed or validated.

Saved recovery scenario: update/OOBE loops (**Getting ready**, **Just a moment**, or **defaultuser0** password prompt), attributed in the source to driver conflicts or corrupted ISO deployment on shared EFI/GPT. This is an organized record of those instructions; no disk, registry, user, or boot changes were performed here.

## 1. Offline installation using Ventoy WIM mode

Disconnect Ethernet/LAN and external Wi-Fi dongles to avoid automatic driver downloads. Boot the Windows 10 ISO from Ventoy using **WIM Boot Mode**; the source describes this as running the installer from RAM to avoid drive conflicts.

The original procedure includes these destructive partition actions, retained here as source instructions:

| Source action | Recorded scope/outcome |
|---|---|
| Format the EFI System Partition | FAT32, ~100–500 MB; source says this clears corrupt Windows boot/deployment state while leaving the Kubuntu data partition. |
| Delete the target Windows partition | Select resulting **Unallocated Space → Next**; Windows creates MSR and performs a fresh install. |

## 2. Bypass a looping OOBE screen

Open the setup terminal with **Shift+F10** or **Fn+Shift+F10**. Run the saved commands one by one:

```bat
net user EmergencyAdmin /add
net localgroup administrators EmergencyAdmin /add
reg add "HKLM\SYSTEM\Setup" /v CmdLine /t REG_SZ /d "" /f
reg add "HKLM\SYSTEM\Setup" /v OOBEInProgress /t REG_DWORD /d 0 /f
reg add "HKLM\SYSTEM\Setup" /v SetupType /t REG_DWORD /d 0 /f
reg add "HKLM\SYSTEM\Setup" /v SystemSetupInProgress /t REG_DWORD /d 0 /f
shutdown /r /t 0
```

The source says to unplug the USB immediately after rebooting.

## 3. Black screen or Explorer crash after first login

**Windows key → `taskmgr` → Enter → File → Run new task**. Enter `explorer.exe`, check **Create this task with administrative privileges**, then OK to restore taskbar/wallpaper/icons. For flashes or graphics glitches, source shortcut: **Windows+Ctrl+Shift+B** to reset graphics drivers.

## 4. Updates and Linux boot restoration

In **Settings → Update & Security → Windows Update**, choose **Pause updates for 7 days** before reconnecting the cable. The source suggests manually downloading drivers from the hardware manufacturer's website.

Windows may change boot priority. The saved GRUB procedure boots a Kubuntu Live USB, opens its terminal, and runs:

```bash
sudo add-apt-repository ppa:yannubuntu/boot-repair
sudo apt update
sudo apt install -y boot-repair && boot-repair
```

Choose **Recommended Repair**. The source describes restoring GRUB alongside the Windows loader on the EFI partition. Its suggested follow-up topics are Linux boot configuration and Windows desktop layout.
