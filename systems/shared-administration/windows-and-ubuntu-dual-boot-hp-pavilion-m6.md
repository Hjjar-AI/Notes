---
title: Windows and Ubuntu Dual Boot - HP Pavilion m6
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Windows and Ubuntu Dual Boot - HP Pavilion m6

## Contents

- [1. Pre-Install Safety Checklist (do these before touching partitions)](#note-section-1)
- [2. Fast Startup & Hibernation (Windows) — ✅ Done](#note-section-2)
- [3. HDD Performance Notes (Windows side)](#note-section-3)
- [4. GRUB Configuration (Ubuntu side)](#note-section-4)
- [5. EFI Boot Management (`efibootmgr`)](#note-section-5)
- [6. Other Gotchas Reference](#note-section-6)
- [Quick Command Cheat Sheet](#note-section-7)


System: HP Pavilion m6 Notebook, UEFI/GPT, single HDD, Windows 10 + Ubuntu (no cross-drive access planned).

---

<a id="note-section-1"></a>

## 1. Pre-Install Safety Checklist (do these before touching partitions)

- **Boot the Ubuntu installer in UEFI mode**, not Legacy/CSM — check the USB entry in the boot menu says "UEFI: ...".
- **Manual partitioning ("Something else")** — never trust "Erase disk and install" blindly on a multi-drive system; double-check the disk identifier before confirming.
- **Reuse the existing EFI System Partition (ESP)** — don't let the installer create a second one.
- **Don't touch Windows' Recovery/MSR partitions** when shrinking the Windows partition.
- **BitLocker** (if enabled) — have your recovery key ready; installing a new bootloader can trigger a recovery prompt.
- **Back up first** — shrink operations are generally safe but not risk-free on an aging HDD.

---

<a id="note-section-2"></a>

## 2. Fast Startup & Hibernation (Windows) — ✅ Done

`powercfg /hibernate /type reduced` alone is **not enough** — it shrinks `hiberfil.sys` but Fast Startup still hibernates the kernel session and marks NTFS volumes "dirty," which can make Ubuntu refuse to mount them read-write.

**Fix (already applied on this machine):**
- Control Panel → Power Options → *Choose what the power buttons do* → uncheck **Turn on fast startup**
- or `powercfg /h off` (disables hibernation entirely)

Since this is off, all your NTFS volumes stay "clean" across reboots — safe for Ubuntu to see (even if you don't mount them).

---

<a id="note-section-3"></a>

## 3. HDD Performance Notes (Windows side)

Two Windows services are common causes of sustained 100% disk usage on HDDs — both safe to disable if you're not relying on them:

| Service | Symptom | Disable via |
|---|---|---|
| **SysMain (Superfetch)** | Disabled already — was pinning HDD to 100% | `services.msc` → SysMain → Disabled |
| **Windows Search (WSearch)** | Same 100%-disk pattern, if instant file search isn't needed | `services.msc` → Windows Search → Disabled |

Other safe speed levers:
- **AHCI mode in BIOS** (not IDE/Legacy) — check before making further changes.
- **Occasional defrag** (HDD only, never SSD) — helps since Superfetch's prefetch cache is off.
- **Task Manager → Startup apps** — disable unneeded high-impact entries.
- **Biggest real fix:** an SSD upgrade. Software tweaks only go so far on a spinning disk; this is a hardware bottleneck.

---

<a id="note-section-4"></a>

## 4. GRUB Configuration (Ubuntu side)

- **Show Windows in the GRUB menu:** edit `/etc/default/grub`, set `GRUB_DISABLE_OS_PROBER=false`, then `sudo update-grub`.
- **Reduce boot menu wait:** `GRUB_TIMEOUT=3` (or lower) in the same file, then `sudo update-grub`.
- **Set a default OS** with `GRUB_DEFAULT=` if you want one to boot automatically without selection.
- **Find slow boot services:** `systemd-analyze blame` → disable unneeded ones with `sudo systemctl disable <service>`.
- **Clock mismatch fix** (Windows shows wrong time after booting Linux, or vice versa): `timedatectl set-local-rtc 0` from Ubuntu.

---

<a id="note-section-5"></a>

## 5. EFI Boot Management (`efibootmgr`)

Pure NVRAM/firmware operations — never touches partition data or filesystems, fully reversible.

**Basics**
```bash
sudo efibootmgr -v                      # list all entries + BootOrder
sudo efibootmgr -o 0002,0000,...        # set boot priority order
sudo efibootmgr -n 0000                 # boot an entry once, don't change default
sudo efibootmgr -c -d /dev/sda -p 1 -L "Label" -l '\EFI\path\loader.efi'   # create entry
sudo efibootmgr -b XXXX -B              # delete entry XXXX
```

**⚠️ Firmware quirk confirmed on this machine:**
This HP firmware does **not** reliably respect `BootOrder` when it points at the named entries (`0000` Windows, `0001`/`0002` Ubuntu). It falls back to internal generic placeholder entries (`3000–3003`, `2001–2002`, labeled things like *"Internal Hard Disk or Solid State Disk"*) regardless of what you set. Symptoms:
- `BootCurrent` doesn't match the entry you put first in `-o`.
- Stale/orphaned numbers can appear in `BootOrder` referencing entries that no longer exist (e.g. a `2003` that was never a real `Boot2003` entry) — `efibootmgr -o` will reject the whole list with "entry XXXX does not exist" if this happens. Drop the invalid number and retry.

**Current known-good entries on this machine (debian entry removed):**
- `0000` = Windows Boot Manager
- `0001` = Ubuntu (direct grub — `grubx64.efi`)
- `0002` = Ubuntu (via shim — `shimx64.efi`, safer with Secure Boot)

**Your pending next step** — set order with the corrected list (no invalid `2003`):
```bash
sudo efibootmgr -o 0002,0000,3000,3001,3002,3003,2001,2002
```
Reboot, then run `sudo efibootmgr -v` again and check if `BootCurrent` becomes `0002`. If it doesn't, that confirms the firmware quirk — control shifts from `BootOrder` to whatever loader occupies the ESP's fallback path (`\EFI\Boot\bootx64.efi`) instead.

**Backup your config** so a future reformat doesn't leave you reconstructing this:
```bash
sudo efibootmgr -v > ~/efiboot-backup.txt
```

---

<a id="note-section-6"></a>

## 6. Other Gotchas Reference

- **BIOS "Fast Boot"** (firmware-level, different from Windows Fast Startup) — safe to enable once boot order is finalized, but can make it harder to interrupt for the firmware/boot menu afterward.
- **Windows updates can silently reset boot order**, hiding GRUB — check `efibootmgr -v` after major updates.
- **Secure Boot + NVIDIA drivers** (if ever added) — may require enrolling a MOK key on first boot after driver install.

---

<a id="note-section-7"></a>

## Quick Command Cheat Sheet

```bash
# Check UEFI mode
[ -d /sys/firmware/efi ] && echo UEFI || echo Legacy

# View boot entries
sudo efibootmgr -v

# Fix boot order (this machine, current state)
sudo efibootmgr -o 0002,0000,3000,3001,3002,3003,2001,2002

# Backup boot config
sudo efibootmgr -v > ~/efiboot-backup.txt

# Show Windows in GRUB + reduce menu wait
sudo nano /etc/default/grub   # set GRUB_DISABLE_OS_PROBER=false, GRUB_TIMEOUT=3
sudo update-grub

# Find slow boot services
systemd-analyze blame

# Fix clock mismatch between Windows/Linux
timedatectl set-local-rtc 0
```
