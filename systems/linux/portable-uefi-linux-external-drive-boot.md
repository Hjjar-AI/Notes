---
title: Portable UEFI Linux - External Drive Boot
---

# Portable UEFI Linux - External Drive Boot

[Systems index](../README.md)

An external Linux installation can depend on the internal disk's EFI System Partition (ESP) or on a firmware boot entry specific to one machine. The recovered Xubuntu note proposes a removable-media fallback. Retain that diagnosis as a possibility; a missing boot entry alone does not prove which disk contains the required files.

## Inspect before changing boot state

Use `lsblk -o NAME,SIZE,MODEL,FSTYPE,UUID,MOUNTPOINTS` and inspect the mounts for `/`, `/boot` and `/boot/efi`. Identify the physical external disk and its own FAT ESP using model/size/UUID, rather than assuming `/dev/sda` or “Drive 0”. Compare `/etc/fstab` entries with the actual intended filesystems. A Linux root on the USB disk does not prove its ESP is there too.

Record current boot entries, partition layout and EFI files and preserve recovery media before an authorized bootloader repair. Every disk write must target the verified external ESP, never whichever `/boot/efi` happens to be mounted. A wrong fstab UUID can make startup depend on a missing disk.

## Fallback path and limits

For x86-64 UEFI, the source's proposed fallback is `EFI/BOOT/BOOTX64.EFI`, using GRUB's `--target=x86_64-efi` and `--removable` installation options. These are repair concepts, not commands to execute against an unidentified mount. Match firmware architecture, installed boot packages, actual ESP mount and distribution Secure Boot requirements. Regenerating the menu is a separate step from installing the EFI loader.

This cannot promise booting on every computer: firmware architecture/policy, Secure Boot trust, USB boot support, drivers, encryption and firmware boot selection can differ. One successful boot with the internal disk connected does not establish independence. After an authorized repair, use the machine's documented UEFI boot menu and verify a cold boot without relying on the internal disk, preserving encryption recovery keys and a rollback route.

Source: technical note found outside the Joplin technology notebook (`3ca17dc65c3a4aad96d7e6540fe7941c.md`). Compacted repeated steps and removed the unsupported “100% portable” outcome. No disk, fstab, firmware or bootloader change was performed. [Source coverage](../../library/guide-sources-and-checks.md#historical-project-extraction).
