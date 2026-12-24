---
title: Samsung Custom ROMs with Odin
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Samsung Custom ROMs with Odin

## Contents

- [🚀 Introduction: Why This Guide Exists](#note-section-1)
- [🧠 Part 1: Understanding the Core Technologies](#note-section-2)
- [🛠️ Part 2: Prerequisites – What You Need](#note-section-3)
- [🔓 Part 3: Unlocking the Bootloader (If Not Already Unlocked)](#note-section-4)
- [🗂️ Part 4: Step‑by‑Step Flashing Guide](#note-section-5)
- [🧩 Part 5: Troubleshooting – Common Issues and Solutions](#note-section-6)
- [🔬 Part 6: Advanced Topics and Customisation](#note-section-7)
- [🧰 Part 7: Alternative Tools and Methods](#note-section-8)
- [❓ Part 8: Frequently Asked Questions (Extended)](#note-section-9)
- [📚 Part 9: Conclusion and Final Words](#note-section-10)
- [📋 Appendix: Quick Command Reference](#note-section-11)
- [📄 Appendix: Required File Checklist](#note-section-12)


<a id="note-section-1"></a>

## 🚀 Introduction: Why This Guide Exists

Welcome to the most comprehensive, step-by-step guide on installing a custom Generic System Image (GSI) ROM on your Samsung Galaxy smartphone using **Odin** – **without** the need for TWRP recovery.

This guide has been crafted for users who own Samsung devices where TWRP is either not available, does not work properly (especially with newer Android versions), or is simply not preferred. It is based on the original XDA guide by **kkoo** and enriched with years of community expertise, deep technical explanations, and practical troubleshooting.

### What You Will Achieve

By the end of this guide, you will have:

- A fully functional custom ROM (AOSP, LineageOS, or other GSIs) running on your Samsung device.
- A rooted system (optional) with Magisk.
- A deeper understanding of how Android's Project Treble, Verified Boot, and partition structures work.
- The ability to revert to stock firmware at any time.

### Who Should Read This

- **Tech‑savvy users** who are comfortable with command-line tools and flashing procedures.
- **Samsung owners** of Snapdragon or Exynos variants (with unlocked bootloader) who want a clean, bloatware‑free Android experience.
- **Developers and enthusiasts** who experiment with GSIs and want a reliable flashing method.

### Critical Warnings – Please Read Before Proceeding

| Warning | Explanation |
|---------|-------------|
| **Knox will be tripped** | Once you unlock the bootloader and flash custom software, the Knox fuse blows (0x1). Samsung Pay, Secure Folder, and other Knox‑dependent features will be permanently disabled. |
| **Warranty void** | Custom modifications void your manufacturer warranty. |
| **Data loss** | All user data will be erased during the flashing process. Back up everything important. |
| **Brick risk** | Using incorrect files (wrong model firmware, corrupted images) can hard‑brick your device. Follow each step meticulously. |
| **No official support** | Custom ROMs are community‑built; you assume all risks. |

---

<a id="note-section-2"></a>

## 🧠 Part 1: Understanding the Core Technologies

Before diving into the practical steps, it is essential to grasp the underlying technologies that make this method possible.

### 1.1 What is a Generic System Image (GSI)?

A **Generic System Image (GSI)** is a pure, unmodified Android system image built from the Android Open Source Project (AOSP). It is designed to run on any device that supports **Project Treble** – a major re‑architecture of Android that decouples the vendor implementation (drivers, hardware‑specific code) from the Android OS framework.

**Key characteristics of GSIs:**

- **Universal compatibility**: A single GSI can be flashed on any Treble‑compliant device (Arm64, A‑only or A/B partitions).
- **Clean AOSP experience**: No manufacturer skins, bloatware, or carrier customisations.
- **Faster updates**: Google and community developers often release new GSI versions with the latest security patches.
- **Variety**: There are multiple flavours – pure AOSP, LineageOS, Pixel Experience, Evolution X, etc.

### 1.2 Project Treble and Partition Layouts

Project Treble introduced a clear separation between the **system** partition and the **vendor** partition. This allows the system image to be replaced independently of the hardware drivers.

Two partition schemes exist:

- **A‑only** (non‑A/B): A single system partition. When you flash a new system, the old one is overwritten. Most Samsung devices up to Android 10 were A‑only.
- **A/B** (seamless updates): Two system partitions (slot A and slot B). The device boots from the active slot; updates are installed to the inactive slot, and then a reboot switches slots. This enables background updates without interrupting the user.

Most Samsung devices (especially Snapdragon variants) are **A‑only**, so we focus on that in this guide. However, the same principles apply to A/B devices, and you can choose the appropriate GSI image accordingly.

### 1.3 Android Verified Boot (AVB) and vbmeta

**Android Verified Boot (AVB)** ensures that only authorised software can boot on the device. It uses cryptographic signatures to verify the integrity of boot, system, and vendor partitions.

The **vbmeta** partition contains the verification metadata (hashes and signatures) for these partitions. When you flash a custom system image (which is not signed by the manufacturer), the device will refuse to boot because the hashes don't match.

**Solution:** Replace the stock `vbmeta.img` with a **Google‑signed vbmeta** that disables AVB verification. This allows the device to boot any system image, regardless of signature. This is why we download a fresh `vbmeta.img` from Google and include it in our custom AP package.

### 1.4 Odin – The Samsung Flashing Tool

**Odin** is Samsung's proprietary firmware flashing tool, used to write firmware images to the device's internal memory. It operates in **Download Mode** (a low‑level bootloader interface) and is the official method for restoring stock firmware.

Unlike TWRP (a custom recovery), Odin does not rely on a bootable recovery environment; it works directly with the device's bootloader. This makes it an ideal fallback when TWRP is unavailable or non‑functional.

**Odin file types:**

- **BL** – Bootloader partition.
- **AP** – Android Platform (contains system, kernel, recovery, etc.).
- **CP** – Modem/radio firmware.
- **CSC** – Carrier‑specific configuration (user data is wiped when using this).
- **HOME_CSC** – Carrier configuration **without** wiping user data.

### 1.5 LZ4 Compression

Samsung uses **LZ4** – a lossless compression algorithm that provides extremely fast compression and decompression speeds – to reduce the size of system images. Stock firmware's `system.img` and `boot.img` are stored as `.lz4` files within the AP tarball.

When building our custom AP, we need to **re‑compress** our modified images back to `.lz4` format so that Odin can flash them correctly. We use the official `lz4.exe` tool with specific parameters (`-B6 --content-size`) to match Samsung's compression method.

---

<a id="note-section-3"></a>

## 🛠️ Part 2: Prerequisites – What You Need

### 2.1 Hardware Requirements

- **A Samsung Galaxy device** with an unlocked bootloader (see Section 3.1).
- **A Windows PC** (Windows 7, 8, 10, or 11) – Odin does not run on macOS or Linux natively, though you can use a Windows virtual machine.
- **A high‑quality USB cable** – preferably the original Samsung cable, to ensure stable data transfer during flashing.
- **Sufficient battery** – at least 70% charge to prevent power loss during the process.

### 2.2 Software and Tools (Download Links & Installation)

| Tool | Description | Download Source | Installation Notes |
|------|-------------|-----------------|-------------------|
| **Odin** | The flashing tool | Official Samsung Odin website (or trusted XDA mirror) | Extract the ZIP and run `Odin.exe` as Administrator. No installation required. |
| **Samsung USB Drivers** | Enables PC to recognise the device in Download Mode | Samsung official website | Run the installer and reboot the PC. |
| **7‑Zip** | File archiver to extract `.tar.md5` and `.xz` files | 7‑zip.org | Install with default settings; add to context menu for easy extraction. |
| **LZ4** | Command‑line compression tool | GitHub: lz4/lz4 releases | Download `lz4.exe` (Windows binary) and place it in a folder (e.g., `C:\LZ4`). Add this folder to your system PATH for easy access. |
| **TAR‑MD5 Script Tool** | Batch script to package files into Odin‑compatible `.tar.md5` | Original XDA attachment (see the guide file) | Extract to a folder (e.g., `C:\ODIN_ROM_BUILDER`). |
| **Stock Firmware** | Official Samsung firmware for your exact model | SamFW.com or Frija tool | Download the full package (BL, AP, CP, CSC). |
| **vbmeta.img** | Google‑signed vbmeta to disable AVB | Google's GSI page (dl.google.com/developers/android/qt/images/gsi/vbmeta.img) | Save it to your working folder. |
| **Custom GSI ROM** | Your chosen GSI (e.g., PHH, LineageOS) | GitHub / SourceForge / XDA | Choose the correct architecture (arm64) and variant (A‑only or A/B). |
| **Magisk (optional)** | For rooting | Official Magisk GitHub | Download `Magisk-v*.apk` and install on the device after flashing. |

### 2.3 Verifying Your Device Model

**Extremely important:** Flashing firmware from a different model will **brick** your device. Always double‑check your exact model number:

1. Open the **Settings** app.
2. Go to **About Phone** → **Model Number**.
3. Note the full string (e.g., `SM‑G9700`, `SM‑N950U`, etc.).
4. Use this exact model when downloading stock firmware and choosing custom ROMs (most GSIs are universal, but ensure your device is arm64 and Treble‑compatible).

---

<a id="note-section-4"></a>

## 🔓 Part 3: Unlocking the Bootloader (If Not Already Unlocked)

This guide assumes you have already **unlocked the bootloader**. If you haven't, follow these steps (varies by device and Android version).

### 3.1 Enable OEM Unlocking

1. Go to **Settings** → **About Phone** → **Software Information**.
2. Tap **Build Number** seven times until "Developer mode has been enabled" appears.
3. Go back to **Settings** → **Developer Options**.
4. Enable **OEM Unlocking** (if available). If it's greyed out, you may need to connect to the internet and wait a few days (Samsung's anti‑rollback policy).
5. Also enable **USB Debugging** (useful for ADB commands).

### 3.2 Unlock the Bootloader

1. Power off the device.
2. Press and hold **Volume Up + Volume Down** (on some devices, it's Volume Up + Bixby) and connect the USB cable to your PC. This boots into **Download Mode**.
3. Press **Volume Up** to continue.
4. Long‑press **Volume Up** (or follow on‑screen instructions) to unlock the bootloader. **This will wipe all data**.
5. The device will reboot and reset. Set it up minimally (skip Google account) to proceed.

---

<a id="note-section-5"></a>

## 🗂️ Part 4: Step‑by‑Step Flashing Guide

### 4.1 Preparing the Stock Firmware

1. **Download the correct stock firmware** for your device from SamFW or Frija. Ensure you select the correct region (CSC) – using the wrong CSC can cause network or functionality issues.

2. **Extract the firmware ZIP** using 7‑Zip. You will obtain four (or five) `.tar.md5` files. Place them in a dedicated folder (e.g., `C:\ODIN_STOCK`).

3. **Extract the AP tarball**:
   - Right‑click `AP_*.tar.md5` and select **7‑Zip → Extract Here**.
   - Inside you will find multiple `.lz4` files: `boot.img.lz4`, `vbmeta.img.lz4`, `system.img.ext4.lz4`, `dtbo.img.lz4`, `vendor.img.ext4.lz4`, `dqmdbg.img.ext4.lz4`, `persist.img.ext4.lz4`, `recovery.img.lz4`, `userdata.img.ext4.lz4`, etc.
   - Copy **all** of these `.lz4` files to a working folder (e.g., `C:\ODIN_CUSTOM`). We will replace some of them.

### 4.2 Preparing the vbmeta Image (Disable AVB)

1. **Download the Google‑provided vbmeta.img** from the link above. Save it to your working folder.

2. **Compress it to LZ4 format**:
   - Open a command prompt (`cmd`) as Administrator.
   - Navigate to your LZ4 folder (or if you added it to PATH, you can run from anywhere).
   - Run:
     ```cmd
     lz4.exe -B6 --content-size vbmeta.img vbmeta.img.lz4
     ```
   - This creates `vbmeta.img.lz4` in the same directory.

3. **Replace** the stock `vbmeta.img.lz4` in your working folder with this newly created one. This step is critical: the Google vbmeta disables verification, allowing the custom system to boot.

### 4.3 Preparing the Custom ROM System Image

1. **Choose your GSI**:
   - **PHH‑based (AOSP)**: Download the `system-quack-arm64-aonly-floss.img.xz` (or with GApps if you prefer).
   - **LineageOS**: Download the `lineage-*.treble_arm64_bvN.img.xz` (vanilla, no GApps) or variants with GApps (`bgN`, etc.).

2. **Extract the `.img.xz`**:
   - Right‑click and choose **7‑Zip → Extract Here**.
   - The resulting file will be something like `system-quack.img` or `lineage-*.img`.

3. **Rename** the extracted `.img` to `system.img.ext4`. This naming is required for the packaging script to recognise it.

4. **Compress the system image to LZ4**:
   ```cmd
   lz4.exe -B6 --content-size system.img.ext4 system.img.ext4.lz4
   ```
   - This produces `system.img.ext4.lz4`, which replaces the stock `system.img.ext4.lz4` in your working folder.

### 4.4 Optional: Rooting with Magisk

If you want root access, follow these extra steps; otherwise, skip to Section 4.5.

1. **Decompress the stock boot image**:
   ```cmd
   lz4.exe -d boot.img.lz4 boot.img
   ```
   - This yields a raw `boot.img` file.

2. **Patch with Magisk**:
   - Transfer `boot.img` to your phone (via USB or cloud).
   - Install the Magisk Manager APK on your phone.
   - Open Magisk Manager → tap **Install** → **Select and Patch a File**.
   - Choose the `boot.img` file and let Magisk patch it.
   - The patched file will be saved as `magisk_patched-*.img` (usually in the Downloads folder).

3. **Transfer back** to your PC and rename the patched file to `boot.img`.

4. **Re‑compress** it to LZ4:
   ```cmd
   lz4.exe -B6 --content-size boot.img boot.img.lz4
   ```

5. **Replace** the stock `boot.img.lz4` in your working folder with this patched version. This gives you root access after flashing.

### 4.5 Building the Custom AP Package

Now we have all the necessary `.lz4` files in your working folder:

- `boot.img.lz4` (patched or stock)
- `vbmeta.img.lz4` (Google version)
- `system.img.ext4.lz4` (your GSI)
- `dtbo.img.lz4` (stock)
- `vendor.img.ext4.lz4` (stock)
- `dqmdbg.img.ext4.lz4` (stock)
- `persist.img.ext4.lz4` (stock)
- `recovery.img.lz4` (stock – note: this may be overwritten if you want a custom recovery, but we keep stock)
- `userdata.img.ext4.lz4` (stock)

**Do not include the `meta-data` folder** from the stock AP; we only need the image files.

1. **Copy all these files** into the `tar-md5-script-tool` folder (the one containing `batch.bat`).

2. **Run the script**:
   - Double‑click `batch.bat`. A command window will open and process the files.
   - The script will create a `temp-folder` and inside it, you will find `AP_TAR_MD5_CUSTOM_FILE_ODIN.tar.md5`.

3. **Rename** this file (optional) to something memorable, e.g., `AP_CUSTOM_G9700.tar.md5`.

### 4.6 Flashing with Odin

1. **Boot your device into Download Mode**:
   - Power off completely.
   - Press and hold **Volume Down + Bixby** (or **Volume Down + Power** on newer models) while plugging the USB cable into the PC.
   - When the warning screen appears, press **Volume Up** to enter Download Mode.

2. **Launch Odin** as Administrator. You should see an **Added!** message and a COM port number (e.g., COM3) in the log box.

3. **Load the firmware files**:
   - **BL**: Select the `BL_*.tar.md5` from your stock firmware folder.
   - **AP**: Select your custom `AP_TAR_MD5_CUSTOM_FILE_ODIN.tar.md5`.
   - **CP**: Select `CP_*.tar.md5` from stock.
   - **CSC**: Choose `HOME_CSC_*.tar.md5` if you want to keep your data (though a clean flash is recommended) or `CSC_*.tar.md5` to factory reset.

4. **Important Odin settings**:
   - **Auto Reboot** – **checked**.
   - **F. Reset Time** – **checked**.
   - **Re‑Partition** – **UNCHECKED** (critical – do not enable).
   - Any other options should remain at default.

5. **Start the flash**:
   - Click **Start**.
   - Odin will flash the files; this may take 3–5 minutes.
   - When successful, you will see a green **PASS!** box, and the device will reboot automatically.

6. **First boot**:
   - The first boot may take 5–10 minutes (especially if it's a fresh system). Be patient.
   - If the device gets stuck in a boot loop, force‑reboot by holding **Volume Down + Power** for 10 seconds, then try again. If that fails, you may need to boot into recovery (stock recovery) and perform a factory reset.

### 4.7 Post‑Flash Configuration

1. **Initial setup**:
   - Follow the on‑screen wizard (language, Wi‑Fi, etc.).
   - If you flashed a **vanilla** GSI (no GApps), skip Google account sign‑in.

2. **Enable Developer Options and USB Debugging** (for future modifications).

3. **For PHH‑based ROMs**, go to **Settings → System → Treble Settings** and:
   - Enable **"Enable extra sensors"** – this fixes the proximity sensor issue (common on S10e).
   - Under **Developer Options**, toggle **"Disable Bluetooth A2DP hardware offload"** to fix Bluetooth audio.

4. **Install apps**:
   - For vanilla ROMs: download **F‑Droid** APK and install. From F‑Droid, you can get **Aurora Store** for Play Store access.
   - For ROMs with GApps, sign in and restore your apps.

5. **If you rooted with Magisk**, install the Magisk Manager APK (if not already) and complete the root setup.

---

<a id="note-section-6"></a>

## 🧩 Part 5: Troubleshooting – Common Issues and Solutions

| Symptom | Likely Cause | Solution |
|---------|--------------|----------|
| **Odin does not detect the phone** | USB drivers not installed, wrong cable, or phone not in Download Mode | Install Samsung USB drivers, try a different USB port (preferably USB 2.0), use the original cable, and re‑enter Download Mode. |
| **Odin flash fails with "FAIL!" or "Complete(Write) operation failed"** | Corrupted files, incorrect partition size, or mismatched bootloader version | Redownload the stock firmware and re‑extract. Ensure your custom system.img is not larger than the stock partition size (if it's too large, you may need a lite GSI). Try flashing with a different version of Odin. |
| **Device boots into recovery or download mode after flash** | The system image may be corrupt or incompatible, or you didn't replace vbmeta correctly | Re‑extract and re‑compress the system image. Ensure you used the correct Google vbmeta. Perform a factory reset from recovery. |
| **Boot loop / infinite restart** | System or kernel incompatibility | Force‑reboot (Volume Down + Power) and boot into recovery (Volume Up + Bixby + Power). Perform a **wipe data/factory reset**. If that doesn't help, reflash the stock firmware to recover, then start over. |
| **Proximity sensor not working during calls** | Sensor not enabled in Treble settings | Go to Treble Settings and enable **"Enable extra sensors"**. Reboot. |
| **Bluetooth audio not working** | A2DP hardware offload issue | In Developer Options, enable **"Disable Bluetooth A2DP hardware offload"** and reconnect your Bluetooth device. |
| **Wi‑Fi or cellular not working** | Wrong modem (CP) or vendor mismatch | Flash the correct CP and vendor files from your stock firmware (they are included in the custom AP, but if you kept stock, ensure they are from the same firmware version). |
| **Magisk root not persistent after reboot** | Magisk not properly installed | Ensure you flashed the patched boot.img and not stock. After first boot, open Magisk Manager and check if it prompts to complete setup. |
| **Device is in a boot loop after installing Magisk** | Patched boot image may be corrupted or incompatible | Re‑flash the stock boot.img (or original patched one) via Odin (you can create a new AP with only boot.img.lz4 and vbmeta). Alternatively, use Magisk's "Uninstall" zip via recovery (but we don't have TWRP, so you'd need to re‑flash stock boot). |

### 5.1 Emergency Recovery: Flashing Stock Firmware

If all else fails, you can always revert to the official Samsung firmware:

1. Download the correct stock firmware for your model.
2. Open Odin and load the BL, AP, CP, and CSC files (use regular CSC to wipe data).
3. Uncheck Re‑Partition, check Auto Reboot and F. Reset Time.
4. Start the flash. Your device will return to full stock condition (with Knox tripped, but functional).

---

<a id="note-section-7"></a>

## 🔬 Part 6: Advanced Topics and Customisation

### 6.1 Understanding the Role of Each Image File

| File | Purpose | Modifiable? |
|------|---------|-------------|
| `boot.img` | Kernel + initramfs. Contains the Linux kernel and the ramdisk that mounts system. You can patch it for Magisk or custom kernels. | Yes, but must be compatible. |
| `vbmeta.img` | Verified Boot metadata. Replacing it with a non‑verified version disables AVB. | Yes – we replace it to allow custom system. |
| `system.img` | The Android OS itself (GSI). This is the core of the custom ROM. | Yes – the main file we replace. |
| `vendor.img` | Hardware‑specific proprietary drivers (GPU, sensors, audio, etc.). | Usually kept stock, but can be replaced if you have a custom vendor (rare). |
| `dtbo.img` | Device Tree Blob Overlay – used for kernel device tree. | Usually kept stock. |
| `userdata.img` | User data partition (pre‑installed apps, settings). | We keep stock; after first boot, the device formats this partition. |
| `persist.img` | Persistent data (Wi‑Fi, Bluetooth MAC addresses, calibration). | Keep stock; if corrupted, you may lose Wi‑Fi/Bluetooth. |
| `recovery.img` | Recovery mode (stock recovery). We keep stock; if you want TWRP, you'd replace this, but that defeats the purpose of this guide. | Could be replaced, but not needed. |

### 6.2 Debloating and Customising Your GSI

Once your GSI boots, you can further customise it:

- **Remove unwanted system apps** (requires root): use a system app remover tool or manually delete APKs from `/system/app` and `/system/priv-app`.
- **Install a custom launcher** (e.g., Nova, Lawnchair) for a different home screen experience.
- **Enable developer options** and tweak animation scales, background processes, etc.
- **Install a firewall** (like NetGuard) to control app internet access.

### 6.3 Updating Your Custom ROM

Because this method uses a GSI, updating to a newer version involves:

1. Downloading the new GSI image (`.img.xz`).
2. Repeating the compression steps to create a new `system.img.ext4.lz4`.
3. Re‑building the AP package (you can reuse the same other files) and flashing only the AP file (you can keep BL, CP, and CSC unchanged if they are from the same firmware base).
4. Flashing with Odin – this will overwrite only the system partition, preserving your data (if you use HOME_CSC).

### 6.4 Restoring Root After an Update

If you update the GSI, you will need to repatch the boot image with Magisk. Follow the root section again, using the new GSI's stock boot image (or if you have a stock kernel, patch it).

---

<a id="note-section-8"></a>

## 🧰 Part 7: Alternative Tools and Methods

### 7.1 Heimdall (Linux/macOS)

**Heimdall** is an open‑source alternative to Odin that works on Linux and macOS. While the original guide mentions that the author couldn't get it to work, it is possible.

- **Advantages**: Cross‑platform, open‑source.
- **Disadvantages**: Sometimes less reliable, requires more command‑line knowledge, and may not support newer Samsung devices.

If you are on Linux and want to try Heimdall, you would:

1. Install Heimdall from your distribution's repositories.
2. Use `heimdall flash --AP system.img ...` with the individual partitions.
3. This guide does not cover Heimdall in depth, but you can research it.

### 7.2 Using TWRP (If Available)

If your device does have a working TWRP, you can flash GSIs directly through recovery (using `fastboot` or TWRP's "Install Image" feature). However, this guide is specifically for users without TWRP.

### 7.3 Flashing via `fastboot` (for some devices)

Some devices support `fastboot` flashing directly. Samsung devices generally do not have `fastboot`; they rely on Odin. So this is not applicable.

---

<a id="note-section-9"></a>

## ❓ Part 8: Frequently Asked Questions (Extended)

### Q1: Will this method work on Exynos devices?

Yes, the same principles apply to Exynos variants. However, ensure you download the correct GSI (arm64) and use the appropriate stock firmware. The process is identical, but some Exynos devices may have different partition sizes or bootloader behaviours.

### Q2: Can I flash a GSI with GApps (Google Apps) included?

Absolutely. Many GSIs come with GApps pre‑included (e.g., `bgN` or `gN` variants). Just choose the appropriate file when downloading. If you flash a vanilla GSI, you can later flash a GApps package via recovery – but since we don't have TWRP, you would need to use a **GApps‑included** GSI from the start.

### Q3: My phone has a locked bootloader (USA/Canada models). Can I still do this?

**No.** North American Snapdragon models (US, Canadian) typically have **permanently locked bootloaders** that cannot be unlocked. This guide will not work on those devices. Only international models with unlockable bootloaders (e.g., G9700, G973F, etc.) can proceed.

### Q4: How do I know if my device supports Project Treble?

Most Samsung devices launched with Android 8.0 or later support Treble. You can check by installing an app like "Treble Check" from the Play Store. If it shows "Supported", you are good to go.

### Q5: Can I use a custom kernel with this method?

Yes, you can replace `boot.img` with a custom kernel (like ElementalX, or a kernel built for your device). However, ensure the kernel is compatible with your GSI and your bootloader version. Patching the kernel with Magisk is also possible.

### Q6: What are the differences between A‑only and A/B GSIs?

- **A‑only** – single system partition; flashing overwrites the current system. This is the default for most Samsung devices.
- **A/B** – two partitions; allows seamless updates. You must flash the correct version for your device's partition scheme. Most Samsung devices are A‑only, so download the `aonly` variant.

### Q7: Will I receive OTA updates from the custom ROM?

That depends on the GSI maintainer. Some GSIs (like LineageOS GSI) may offer OTA updates via the built‑in updater if they have a dedicated server. However, because we are using a non‑standard flashing method, OTA may not work. In most cases, you will need to manually flash newer GSIs as described in Section 6.3.

### Q8: I lost my IMEI or network after flashing. How to fix?

This is rare but can happen if you flash a wrong CP (modem) file or if the vendor partition is mismatched. Re‑flash the stock CP and vendor (by extracting them from the stock AP and including them in your custom AP, or by flashing them separately via Odin). Ensure you use the correct region's firmware.

### Q9: Can I go back to stock and restore Knox?

No, Knox is a physical e‑fuse that gets permanently blown when you unlock the bootloader or flash non‑official software. Once tripped, it cannot be reverted. You can still use the phone normally, but Samsung Pay, Secure Folder, and other Knox‑dependent apps will not work.

---

<a id="note-section-10"></a>

## 📚 Part 9: Conclusion and Final Words

### Summary of Achievements

You have now mastered a powerful technique to breathe new life into your Samsung Galaxy device. By following this extended guide, you have:

- Unlocked the bootloader and prepared your device for customisation.
- Understood the roles of Project Treble, GSI, vbmeta, and LZ4 compression.
- Successfully created a custom Odin‑flashable AP package containing your chosen GSI.
- Flashed the ROM and, optionally, gained root access with Magisk.
- Learned to troubleshoot common issues and revert to stock if needed.

### Community and Further Resources

- **XDA Forums** – The primary hub for Android development. Find device‑specific threads, GSI updates, and user experiences.
- **GitHub** – Follow GSI maintainers (phhusson, AndyYan, etc.) for the latest releases.
- **Telegram groups** – Many GSI projects have active communities for real‑time help.
- **YouTube** – Visual walkthroughs can complement this guide.

### Final Advice

- **Always back up your EFS partition** (if possible) – this contains your IMEI and network settings. Without it, you may lose cellular connectivity.
- **Keep your stock firmware** handy – it's your safety net.
- **Be patient** – custom ROMs may have minor bugs; report them to the developers so they can improve.
- **Experiment responsibly** – understanding what each component does will make you a better Android power user.

---

<a id="note-section-11"></a>

## 📋 Appendix: Quick Command Reference

```cmd
REM -- Compress vbmeta --
lz4.exe -B6 --content-size vbmeta.img vbmeta.img.lz4

REM -- Decompress boot image (to patch) --
lz4.exe -d boot.img.lz4 boot.img

REM -- Compress boot image (after patching) --
lz4.exe -B6 --content-size boot.img boot.img.lz4

REM -- Compress system image --
lz4.exe -B6 --content-size system.img.ext4 system.img.ext4.lz4
```

---

<a id="note-section-12"></a>

## 📄 Appendix: Required File Checklist

| File | Status | Source |
|------|--------|--------|
| Stock BL, AP, CP, CSC | Downloaded | SamFW / Frija |
| Google vbmeta.img | Downloaded | Google GSI page |
| Custom GSI `.img.xz` | Downloaded | GitHub / SourceForge |
| LZ4 executable | Installed | GitHub releases |
| Odin | Installed | Official site |
| USB drivers | Installed | Samsung |
| TAR‑MD5 script tool | Extracted | XDA attachment |
| Working folder | Created | Your PC |

---

**End of Guide**

*This guide is a collaborative effort based on community knowledge. Always verify the latest information for your specific device. Happy flashing!*
