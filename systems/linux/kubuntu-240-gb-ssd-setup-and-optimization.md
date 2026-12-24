---
title: Kubuntu - 240 GB SSD Setup and Optimization
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:27:38Z
---

# Kubuntu - 240 GB SSD Setup and Optimization

A compact historical setup record. Statements that steps were completed/verified come from the saved note; they are not verification performed here.

## Installation decision and layout

The recorded decision is Kubuntu-only. Source storage estimates: Windows **40–60 GB**, Kubuntu **20–30 GB**, and a restrictive **60–70 GB per OS** after overhead in a dual-boot arrangement on the **240 GB SSD**. For minor Windows dependencies, the source favors a VirtualBox/KVM VM inside Kubuntu.

The selected layout avoids a separate `/home` partition to prevent root/app-space shortages while another partition sits empty.

| Partition | Size | Filesystem | Mount | Recorded purpose |
|---|---|---|---|---|
| EFI System Partition | 500–1024 MB | FAT32/vfat | `/boot/efi` | UEFI bootloaders such as GRUB; the source also describes boot/kernel-image storage here. |
| Root | Remaining ~239 GB | Ext4 | `/` | OS, APT/Flatpak/Snap applications, and user data. |

Installer error: **“file system is prohibited for use boot/efi”**. The source attributes this to UEFI not reading Ext4/Swap for initial boot and records the fix as FAT32, explicit EFI-system-partition flag, and `/boot/efi` mount.

No dedicated swap partition was selected. The note describes Ubuntu/Kubuntu **18.04+** using a root-partition swap file at `/swapfile` instead.

## Diagnostic tools

| Task | Command/tool | Source output/role |
|---|---|---|
| Windows `fsutil fsinfo` alternative | `lsblk -f` | Device hierarchy, filesystems, UUIDs, and mount targets. |
| Windows `fsutil volume diskfree` alternative | `df -h` | Human-readable total/used/free space and percentage for mounts. |
| Windows Disk Management alternative | KDE Partition Manager | Source describes a preinstalled GUI for resizing, labels, and sector-health checks. |

## SSD optimization record

The saved diagram links weekly `fstrim.timer`, manual `sudo fstrim -av`, and the `mq-deadline`/`none` scheduler as the SSD setup stack.

| Check/action | Source explanation |
|---|---|
| `systemctl status fstrim.timer` | Weekly background trim should show **active (waiting)**. TRIM tells the controller which pages are unused so blocks can be prepared for later writes. |
| `sudo fstrim -av` | Immediate pass over supported filesystems; reports GiB trimmed. The source describes this as controller-level cleaning. |
| `cat /sys/block/sda/queue/scheduler` | Active scheduler is in brackets `[...]`; source expects `[none]` or `[mq-deadline]`. |
| `cat /sys/block/nvme0n1/queue/scheduler` | Corresponding example path for modern NVMe. |

The source compares mechanical-drive `bfq` scheduling (minimizing read-head movement) with SSDs lacking moving parts, where it describes rotational scheduling overhead as unnecessary.

## Finalization and possible next steps

The recorded system update command is:

```bash
sudo apt update && sudo apt upgrade -y
```

The note records Driver Manager checks for proprietary modules/microcode (examples: NVIDIA graphics and Broadcom Wi-Fi), and `kubuntu-restricted-extras` for proprietary media codecs covering MP4/MKV and web streams.

Potential next work in the source: Timeshift restore points (Windows System Restore analogy), ZRAM for RAM/performance optimization, and Linux alternatives for previously used Windows applications.
