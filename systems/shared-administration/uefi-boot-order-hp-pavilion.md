---
title: UEFI Boot Order - HP Pavilion
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# UEFI Boot Order - HP Pavilion

## Contents

- [1. Current System State (What We Know)](#note-section-1)
- [2. Your Goal (Explicit Priority)](#note-section-2)
- [3. Pre‑Execution Checklist (Do These First)](#note-section-3)
- [4. Step‑by‑Step Execution](#note-section-4)
- [5. Optional: Clean Up the Boot Order (Remove Generic Entries Entirely)](#note-section-5)
- [6. Reboot and Test](#note-section-6)
- [7. Critical Details & Background Knowledge (Don’t Skip)](#note-section-7)
- [8. Summary of Final Commands (Copy‑Paste Ready)](#note-section-8)
- [9. What to Do If Something Goes Wrong (Recovery Plan)](#note-section-9)
- [10. Conclusion](#note-section-10)


This guide consolidates everything we’ve discovered about your HP Pavilion m6 system, explains the exact state of your UEFI firmware, and provides a foolproof, step‑by‑step procedure to set your boot priority exactly as you want it: **Ubuntu shim (0002) → Ubuntu grub (0001) → Windows (0000)**.  
Every detail, every possible pitfall, and all the background knowledge you need are covered here.

---

<a id="note-section-1"></a>

## 1. Current System State (What We Know)

From your `sudo efibootmgr -v` output:

| Boot Number | Name | File Path | Purpose |
| :--- | :--- | :--- | :--- |
| **0000** | Windows Boot Manager | `\EFI\Microsoft\Boot\bootmgfw.efi` | Windows 10/11 boot loader |
| **0001** | Ubuntu | `\EFI\ubuntu\grubx64.efi` | Standard GRUB boot loader (no Secure Boot signature checking) |
| **0002** | Ubuntu | `\EFI\ubuntu\shimx64.efi` | **Shim** boot loader – validates and launches `grubx64.efi`; required when Secure Boot is **enabled** |
| 0010 | USB CD/DVD ROM Drive (UEFI) | Hardware path | Boot from external optical drive |
| 2001 | USB Drive (UEFI) | Generic | Boot from USB flash drive (fallback) |
| 2002 | Internal CD/DVD ROM Drive (UEFI) | Generic | Boot from internal optical drive (fallback) |
| 3000 / 3001 / 3002 | Internal Hard Disk or Solid State Disk | Generic | Boot from the internal disk using the default UEFI fallback path (`\EFI\BOOT\BOOTX64.EFI`) |

**Critical observations:**
- Your **current boot** is `BootCurrent: 0001` (Ubuntu grub).
- Your current **BootOrder** is `3000,3001,3002,2001,2002,2003` – **but `2003` does not exist** (which caused the error you saw).
- The explicit OS entries (`0000`, `0001`, `0002`) are **completely missing** from your current boot order. The system is only looking at the generic disk entries (3000 series). The fact that it boots into `0001` anyway is because the firmware’s internal disk probing falls back to the first valid `.efi` file it finds on the disk (which happens to be GRUB). This is messy and unreliable.

---

<a id="note-section-2"></a>

## 2. Your Goal (Explicit Priority)

You want the firmware to obey a strict, clear hierarchy:

1. **First** – `0002` (Ubuntu Shim) – This ensures Secure Boot compatibility. If you ever enable Secure Boot, this entry will still work. If Secure Boot is disabled, shim simply passes control to GRUB anyway. **It is the safest default.**
2. **Second** – `0001` (Ubuntu GRUB) – If `0002` fails for some reason (e.g., the shim file gets corrupted), the system falls back to plain GRUB.
3. **Third** – `0000` (Windows Boot Manager) – If both Ubuntu entries fail (e.g., the Ubuntu partition is damaged), the system boots Windows.
4. **Finally** – the generic entries (`3000`, `3001`, `3002`, `2001`, `2002`) as absolute last‑resort fallbacks.

---

<a id="note-section-3"></a>

## 3. Pre‑Execution Checklist (Do These First)

Before running any commands, confirm the following:

- **You have `sudo` privileges** – you already used it successfully.
- **The `efibootmgr` tool is installed** – it is, since you ran it.
- **Your system is in UEFI mode, not legacy BIOS** – confirmed by the presence of `EFI` paths and GPT partition table.
- **Backup your current BootOrder** – just in case:
  ```bash
  sudo efibootmgr -v > ~/efibootmgr_backup.txt
  ```
  This saves the full output to your home folder. If something goes wrong, you can refer back to it.

---

<a id="note-section-4"></a>

## 4. Step‑by‑Step Execution

### Step 1: Open a Terminal
Press `Ctrl` + `Alt` + `T` on your keyboard to open a terminal window.

### Step 2: Verify the Exact Existing Boot Numbers (Double Check)
Run:
```bash
sudo efibootmgr -v
```
Look at the first few lines. You should see:
```
BootOrder: 3000,3001,3002,2001,2002,2003
```
**Notice that `2003` is present in the order, but it does NOT appear as a `BootXXXX*` entry below.** This is the root cause of the previous error.

### Step 3: Construct the Correct New BootOrder String
Based on your goal, and **excluding the non‑existent `2003`**, the new order must be:
```
0002,0001,0000,3000,3001,3002,2001,2002
```

**Why this exact string?**
- `0002` – Shim (default)
- `0001` – GRUB (fallback)
- `0000` – Windows (second fallback)
- `3000,3001,3002` – Internal disk fallbacks (these usually point to the same physical disk, but having multiple gives the firmware more chances to find a bootable file).
- `2001,2002` – USB and optical fallbacks (placed last so they don’t interfere).

### Step 4: Apply the New Boot Order
Run the following command **exactly**:
```bash
sudo efibootmgr -o 0002,0001,0000,3000,3001,3002,2001,2002
```
**Explanation of the command:**
- `sudo` – run as root (required to write to NVRAM).
- `efibootmgr` – the UEFI boot manager utility.
- `-o` – overwrite the `BootOrder` variable with the comma‑separated list that follows.

### Step 5: Immediate Verification
After running the command, run this again:
```bash
sudo efibootmgr -v
```
Look at the `BootOrder:` line. It must now show:
```
BootOrder: 0002,0001,0000,3000,3001,3002,2001,2002
```
If it does, the change has been successfully written to your motherboard’s NVRAM.

---

<a id="note-section-5"></a>

## 5. Optional: Clean Up the Boot Order (Remove Generic Entries Entirely)

If you prefer a **minimalist** boot order that only contains your three OS entries (and lets the firmware figure out the rest if all three fail), you can use this instead:
```bash
sudo efibootmgr -o 0002,0001,0000
```
The firmware will still look for a bootable disk using its internal default paths if `0000` fails. This is perfectly safe and makes your boot order easier to read.  
**I recommend this cleaner version** for daily use, but if you want the explicit fallback chain to USB/CD as well, stick with the longer list above.

---

<a id="note-section-6"></a>

## 6. Reboot and Test

### Step 6a: Reboot the System
```bash
sudo reboot
```

### Step 6b: Observe the Boot Process
- The system should now boot directly into **Ubuntu** (via the shim loader).
- You will likely see the GRUB menu (if you have a timeout set) or it will boot straight into Ubuntu.
- **Do not interrupt** the boot process – let it load fully.

### Step 6c: Verify Which Entry Was Used
After logging back into Ubuntu, open a terminal and run:
```bash
sudo efibootmgr -v | grep BootCurrent
```
You should see:
```
BootCurrent: 0002
```
If it shows `0002`, then your default (Shim) is working perfectly.

---

<a id="note-section-7"></a>

## 7. Critical Details & Background Knowledge (Don’t Skip)

### A. Why `shim` (0002) is Better Than `grub` (0001)
- **Shim** is a small, Microsoft‑signed EFI application that loads the actual GRUB binary. It is **required** if Secure Boot is enabled in your BIOS.
- If Secure Boot is **disabled**, both `shimx64.efi` and `grubx64.efi` will work. However, `shimx64.efi` will still work even if you later enable Secure Boot. Setting `0002` as default future‑proofs your system.
- Your system currently has `BootCurrent: 0001`, meaning Secure Boot is likely **disabled** (because GRUB cannot boot with Secure Boot on unless signed). By switching to `0002`, you can safely enable Secure Boot in the future without breaking your boot.

### B. What the `3000`/`2000` Generic Entries Actually Do
- Entries like `Internal Hard Disk or Solid State Disk` (3000 series) point to a **UEFI‑defined fallback path**: `\EFI\BOOT\BOOTX64.EFI` on the disk.
- These entries are **not** tied to a specific OS. They are the default UEFI boot loaders used on removable media.
- Having multiple duplicates (3000, 3001, 3002) is common on HP systems – each likely corresponds to a different SATA port or M.2 slot. Placing them after your explicit OS entries ensures they only take over if your primary OS bootloaders vanish.

### C. The `2003` Error – Why It Happened
Your firmware’s `BootOrder` contained `2003`, but `Boot2003*` was **never created**. This is a common NVRAM inconsistency (often leftover from a previous USB device or a failed OS installation). `efibootmgr` validates every number in the list against existing `BootXXXX` entries, and because `2003` didn’t exist, it refused the entire command. We solved this by simply omitting it.

### D. HP Pavilion UEFI Quirks (Very Important)
- HP laptops often have a **“Fast Boot”** or **“Secure Boot”** setting in the BIOS (accessed by pressing `F10` during startup).
- Sometimes HP firmware **caches** the boot order and may ignore `efibootmgr` changes if “Fast Boot” is set to “Ultra Fast” or “Minimal”.  
  **If your new boot order does not stick after a reboot**, do the following:
  1. Reboot and press `F10` to enter BIOS Setup.
  2. Go to the **Boot** tab.
  3. Look for **“OS Boot Manager”** or **“UEFI Boot Order”**.
  4. Manually set `ubuntu` (or `shimx64.efi`) to the top using the `F5`/`F6` keys.
  5. Save & Exit (`F10`).
- HP also has a boot menu (`F9` during startup) – you can always manually select Windows or Ubuntu from there if needed.

### E. What If the Boot Order Resets to Default Later?
- **Windows Updates** – Windows sometimes hijacks the boot order during major updates. If this happens, simply re‑run the `sudo efibootmgr -o ...` command from this guide.
- **CMOS Battery Failure** – If your motherboard’s battery dies, NVRAM settings (including boot order) may reset. Replace the CMOS battery and re‑apply the order.
- **To prevent Windows from overwriting it**, you can disable “Fast Startup” in Windows (Control Panel → Power Options → Choose what the power buttons do → uncheck “Turn on fast startup”).

### F. Adjusting the GRUB Timeout (Optional)
Your current `Timeout: 0 seconds` means the firmware shows no boot menu and boots straight to the default. If you want a menu to choose between Ubuntu and Windows **from the GRUB screen** (not the UEFI menu), you can adjust GRUB’s timeout:
```bash
sudo nano /etc/default/grub
```
Find the line `GRUB_TIMEOUT=0` and change it to `GRUB_TIMEOUT=5` (5 seconds). Then update GRUB:
```bash
sudo update-grub
```
This will show the GRUB menu for 5 seconds on every boot, letting you select Windows without pressing `F9`.

### G. Checking Secure Boot Status
To see if Secure Boot is currently enabled (which influences whether shim or grub is needed), run:
```bash
mokutil --sb-state
```
If it says `SecureBoot enabled`, then `0002` (shim) is **mandatory** – and you’ve now set it as default, which is exactly correct.

### H. Deleting Obsolete Entries (Advanced)
If you ever want to remove the non‑existent `2003` from the list permanently (or delete a duplicate Ubuntu entry), you can delete a boot entry entirely:
```bash
sudo efibootmgr -b 2003 -B   # (only if it existed, but it doesn't)
```
**Be extremely careful** – never delete `0000`, `0001`, or `0002` unless you have a recovery USB handy.

---

<a id="note-section-8"></a>

## 8. Summary of Final Commands (Copy‑Paste Ready)

If you are sitting at your terminal right now, run these **in this exact order**:

```bash
# 1. Backup current configuration
sudo efibootmgr -v > ~/efibootmgr_backup.txt

# 2. Set the new boot order (Ubuntu Shim -> Ubuntu Grub -> Windows -> fallbacks)
sudo efibootmgr -o 0002,0001,0000,3000,3001,3002,2001,2002

# 3. Verify the change
sudo efibootmgr -v | grep BootOrder

# 4. Reboot to test
sudo reboot
```

After reboot and login, verify the active boot entry:
```bash
sudo efibootmgr -v | grep BootCurrent
```
Expected output: `BootCurrent: 0002`

---

<a id="note-section-9"></a>

## 9. What to Do If Something Goes Wrong (Recovery Plan)

- **If the system doesn’t boot after the change**: Restart and immediately press `F9` to enter the HP Boot Menu. From there, manually select `Ubuntu` or `Windows` to boot. Once booted, you can run `sudo efibootmgr -o 0002,0001,0000,3000,...` again, or restore your backup by reading the `~/efibootmgr_backup.txt` file and extracting the old `BootOrder`.

- **If you get a “Permission denied” or “Operation not permitted” error**: Ensure you are using `sudo`. If it persists, your motherboard might have a locked NVRAM – you may need to disable “Secure Boot” or “BIOS Write Protection” in the HP BIOS (F10).

- **If Windows Boot Manager vanishes from the list**: You can re‑add it manually using `efibootmgr -c -L "Windows Boot Manager" -l "\EFI\Microsoft\Boot\bootmgfw.efi" -d /dev/sda -p 1` (replace `/dev/sda` and partition number with your actual EFI system partition – but since it already exists as `0000`, you rarely need to recreate it).

---

<a id="note-section-10"></a>

## 10. Conclusion

You have now:
- Understood exactly how your HP Pavilion’s UEFI boot entries are structured.
- Identified the missing `2003` entry that was causing errors.
- Applied a robust, future‑proof boot order with Ubuntu Shim as the undisputed default.
- Learned how to verify, troubleshoot, and maintain this setup against Windows updates or firmware quirks.

Your system is now configured to boot **Ubuntu (via shim)** first, followed by GRUB and Windows as safe fallbacks, ensuring maximum compatibility whether Secure Boot is on or off. Enjoy your perfectly ordered dual‑boot system!





This is a **success message** from the **Boot Repair** tool on Ubuntu. It means the tool has successfully fixed your GRUB bootloader (the menu that lets you choose between operating systems like Ubuntu and Windows).

Here is exactly what you should do next:

### 1. Immediate Next Steps
*   **Click "OK"** on the dialog box.
*   If you are running this from a **Live USB** (suggested by the "Install 20.04" icon on the desktop), make sure to **remove the USB drive**.
*   **Restart your computer.**

### 2. After Rebooting
*   **If you have a dual-boot setup (Ubuntu + Windows):** Your computer should now show the GRUB menu, allowing you to select which OS to boot.
*   **If it boots directly into Windows:** You need to change your boot order. Restart your computer, press the key to enter your BIOS/UEFI settings (usually F2, F10, F12, or Del), and set the "Ubuntu" entry (`sda1/efi/ubuntu/grubx64.efi`) as the first boot priority.
*   **If it boots directly into Ubuntu and skips Windows entirely:** You can try the command mentioned at the bottom of the screenshot. Open **Windows** (if you can boot into it by pressing F12/F8 during startup), open the **Command Prompt as Administrator**, and type exactly:
    ```bash
    bcdedit /set {bootmgr} path \EFI\ubuntu\grubx64.efi
    ```

### 3. If it still fails
The Boot Repair tool has saved a detailed log file at:
`/var/log/boot-repair/20220616_145055/Boot-Info_20220616_145055.txt`

If the problem persists after rebooting, you can post the contents of that file to the [Boot Repair support forums](https://help.ubuntu.com/community/Boot-Repair) for further advanced troubleshooting.

**Important Note:** Since the message specifically mentions "UEFI firmware", make sure your system is set to **UEFI mode** (not Legacy/CSM) in your BIOS settings, or this fix might not stick.
