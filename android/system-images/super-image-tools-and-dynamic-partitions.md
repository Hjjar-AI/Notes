---
title: Super Image Tools and Dynamic Partitions
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Super Image Tools and Dynamic Partitions

## Contents

- [📖 Introduction](#note-section-1)
- [🧱 Part 1: Understanding Android Dynamic Partitions](#note-section-2)
- [🛠️ Part 2: Tool Overview – `superunpack` vs. `superrepack`](#note-section-3)
- [⚙️ Part 3: Preparing Your Environment](#note-section-4)
- [📦 Part 4: Using `superunpack` – Extract Logical Partitions](#note-section-5)
- [🔓 Part 5: Using `superrepack` – Convert Partitions to RW On‑Device](#note-section-6)
- [🧪 Part 6: Advanced – Manual Patching with Linux Tools](#note-section-7)
- [🔨 Part 7: Building from Source](#note-section-8)
- [📜 Part 8: Changelog & Version History (Expanded)](#note-section-9)
- [🚨 Part 9: Troubleshooting & Common Errors](#note-section-10)
- [❓ Part 10: Frequently Asked Questions (FAQ)](#note-section-11)
- [📚 Part 11: Additional Resources & Community](#note-section-12)
- [✅ Conclusion](#note-section-13)


---

<a id="note-section-1"></a>

## 📖 Introduction

Android’s transition to **dynamic partitions** (introduced in Android 10) fundamentally changed how system partitions are managed. Instead of separate physical partitions for `system`, `vendor`, `product`, and others, all these logical partitions are housed inside a single physical partition called **`super`**. This design allows for flexible resizing and seamless over‑the‑air (OTA) updates, but it also introduces complexity for developers and power users who want to modify system images.

**Super Image Tools** – created by XDA Recognized Developer **munjeni** – are a suite of utilities that simplify working with `super` partitions. This guide provides a complete, in‑depth reference for using these tools, from basic extraction to advanced on‑device repacking, covering all platforms (Windows, Linux, macOS, and Android) with detailed explanations, troubleshooting, and best practices.

---

<a id="note-section-2"></a>

## 🧱 Part 1: Understanding Android Dynamic Partitions

### 1.1 What Is the `super` Partition?

- The `super` partition is a **physical** partition on the device’s eMMC/UFS storage.
- Inside it, the **Logical Partition (LP) Metadata** describes the layout of **logical** partitions (system, vendor, product, etc.).
- This metadata includes:
  - Partition names and attributes (read‑only, read‑write, etc.)
  - Extents (physical offsets within the `super` partition)
  - Grouping (e.g., `somc_dynamic_partitions_a` for slot A)
- The LP metadata is stored in a well‑defined structure (`LpMetadataGeometry`, `LpMetadataHeader`) with SHA‑256 checksums to ensure integrity.

### 1.2 Why You Need Special Tools

- You cannot simply mount a `super.img` file as a loop device because it contains a container format.
- Standard Linux tools (like `mount`) do not understand the LP metadata.
- While Android’s `lpunpack` and `lpmake` can handle this, they require the entire Android build environment and have dependencies.
- **Super Image Tools** are:
  - **Self‑contained** – no external libraries.
  - **Cross‑platform** – run on Windows, Linux, macOS, and Android.
  - **User‑friendly** – drag‑and‑drop on Windows, detailed output, and automatic slot detection.

---

<a id="note-section-3"></a>

## 🛠️ Part 2: Tool Overview – `superunpack` vs. `superrepack`

| Tool | Purpose | Best Used For |
|------|---------|---------------|
| **`superunpack`** | **Extract** logical partitions from a `super` image or block device. | Extracting `system.img`, `vendor.img`, etc., from firmware or from a live device for analysis/modification. |
| **`superrepack`** | **Convert** logical partitions **on‑device** from read‑only (RO) to read‑write (RW) **without extraction**. | Patching a live device to allow system‑level modifications (e.g., debloating, customisation) without repacking. |

Both tools are statically compiled and require no external runtime dependencies.

---

<a id="note-section-4"></a>

## ⚙️ Part 3: Preparing Your Environment

### 3.1 Download the Tools

- **Latest version**: `super_image_tools_v15.zip` from the [XDA thread](https://forum.xda-developers.com/attachments/super_image_tools_v15-zip.5303007/).
- **Extract** the archive. You will find:
  - `superunpack.exe` (Windows)
  - `superunpack` (Linux, macOS – usually named `superunpack.x64` or similar)
  - `superrepack.arm64_pie` (Android)
  - `superunpack.arm64_pie` (Android)
  - Other platform‑specific binaries.

### 3.2 Verify Your Device Supports Dynamic Partitions

- Most devices launched with Android 10 or later have dynamic partitions.
- Check if your device has a `super` partition:
  ```bash
  adb shell
  su
  ls -l /dev/block/bootdevice/by-name/super
  ```
- If the path exists, your device supports dynamic partitions.

### 3.3 Backup Your Data

- Modifying partitions always carries risk. **Backup all personal data**.
- If possible, back up the entire `super` partition using `dd`:
  ```bash
  adb shell
  su
  dd if=/dev/block/bootdevice/by-name/super of=/sdcard/super_backup.img
  ```
- Transfer the backup to your PC for safekeeping.

### 3.4 Prepare Root and Unlocked Bootloader

- **Root**: `superrepack` requires `su` access. Use Magisk or similar.
- **Unlocked bootloader**: To flash modified partitions or boot images, your bootloader must be unlocked.
- **Disable verity/verification** (optional but recommended): This prevents the device from rejecting modified partitions. You can do this with:
  ```bash
  fastboot flash vbmeta --disable-verity --disable-verification vbmeta.img
  ```

---

<a id="note-section-5"></a>

## 📦 Part 4: Using `superunpack` – Extract Logical Partitions

`superunpack` reads the LP metadata and extracts each logical partition as a separate image file (e.g., `system_a.ext4`, `vendor_a.ext4`). It automatically handles **raw** and **sparse** images.

### 4.1 Windows Usage

#### Drag‑and‑Drop (Simplest)
- Simply drag your `super.img` file onto `superunpack.exe`. The extraction starts immediately.
- The extracted images are saved in the same folder as the `super.img`.

#### Command‑Line (More Control)
Open a Command Prompt in the folder containing `superunpack.exe` and run:
```cmd
superunpack.exe super.img
```
- You can also specify a different input path:
```cmd
superunpack.exe C:\firmware\super.img
```

### 4.2 Linux / macOS Usage

Make the binary executable (if needed) and run:
```bash
chmod +x superunpack
./superunpack super.img
```
- If you have a different filename, replace accordingly.

### 4.3 Android Usage

- Push the Android binary to the device:
  ```bash
  adb push superunpack.arm64_pie /data/local/tmp/
  adb shell chmod 755 /data/local/tmp/superunpack.arm64_pie
  adb shell su -c "/data/local/tmp/superunpack.arm64_pie /dev/block/bootdevice/by-name/super"
  ```
- The extracted images will be saved in the current working directory (`/data/local/tmp` or wherever you run it).

### 4.4 Extracting in Read‑Write Mode (RW)

By default, extracted images are **read‑only** and can be mounted with `mount -o ro`. If you intend to modify them **and** want to mount them as read‑write, add a `1` as a second argument:
```bash
./superunpack super.img 1
```
**Crucial**: After extraction, you **must** repair the file systems:
```bash
# For each extracted .ext4 file:
resize2fs /path/to/system_a.ext4
e2fsck -fy -E unshare_blocks /path/to/system_a.ext4
```
- `resize2fs` adjusts the filesystem size to the partition size.
- `e2fsck -E unshare_blocks` removes the “shared blocks” feature that is used in read‑only images to save space. Without this, you cannot write to the filesystem.

**Note**: If you skip these steps and try to mount as RW, you will get errors.

### 4.5 Understanding the Output

- The tool prints detailed information about the LP metadata, including:
  - Magic numbers (to verify integrity)
  - Partition names, attributes (RO/RW), extents, offsets.
  - File system type detection (EXT4 is auto‑detected).
- Example output snippet (from the XDA thread):
  ```
  partition_1_name = system_a
    attributes = 0x1
    first_extent_index = 0x0
    num_extents = 0x1
    group_index = 0x1
    partition_group = somc_dynamic_partitions_a
    extent num_sectors = 0x336390 (0x66c72000 bytes total)
    ...
    Filetype EXT4. EXT4 size = 0x6526c000
    Dumping system_a.ext4 ...
  ```
- The extracted files are named after the partition (e.g., `system_a.ext4`, `vendor_a.ext4`).

### 4.6 Use Cases for `superunpack`

- **ROM development**: Extract factory images for analysis or modification.
- **Debloat**: Extract `system.img`, remove unwanted apps, repack and flash.
- **Customisation**: Modify build.prop, add features, then repack.
- **Forensics**: Examine the contents of a device’s system partitions offline.

---

<a id="note-section-6"></a>

## 🔓 Part 5: Using `superrepack` – Convert Partitions to RW On‑Device

`superrepack` operates **directly** on your device’s `super` partition, altering the LP metadata and repairing the underlying file systems to enable **read‑write** access to logical partitions **without** extracting or repacking.

### 5.1 Prerequisites

- **Root access**.
- **`superrepack` binary** pushed to the device.
- **Enough free space** in `/data/local/tmp` (the tool creates temporary loop devices and logs).

### 5.2 Step‑by‑Step Procedure

#### Step 1: Push the Binary
```bash
adb push superrepack.arm64_pie /data/local/tmp/
```

#### Step 2: Enter Shell and Gain Root
```bash
adb shell
su
```

#### Step 3: Navigate and Set Permissions
```bash
cd /data/local/tmp
mv superrepack.arm64_pie superrepack
chmod 755 superrepack
```

#### Step 4: Stop the Android Runtime (Highly Recommended)
```bash
stop
```
- Stopping `zygote` and other core processes prevents them from using the partitions during modification, reducing the risk of corruption.

#### Step 5: Run `superrepack`
**For a single partition** (e.g., `system_a`):
```bash
./superrepack /dev/block/bootdevice/by-name/super system_a
```
**For all partitions** (no argument):
```bash
./superrepack /dev/block/bootdevice/by-name/super
```
- **Important**: The device may have a different `super` block path. If the above fails, find the correct path with:
  ```bash
  ls -l /dev/block/bootdevice/by-name/
  ```
  or
  ```bash
  find /dev/block -name super
  ```

#### Step 6: Run **Multiple Times** Until Errors Disappear
- The tool may need 3‑5 passes to fully repair the filesystem (especially `unshare_blocks`).
- After each run, check the log:
  ```bash
  cat /data/local/tmp/script.log
  ```
- **Only proceed when there are no errors** in the log.

#### Step 7: Sync and Reboot
```bash
sync
reboot
```

### 5.3 How It Works (Under the Hood)

- **Modifies LP Metadata**: The tool changes the `attributes` flag for the specified partitions from `0x01` (read‑only) to `0x00` (read‑write).
- **Recalculates SHA‑256 Checksums**: The LP metadata has two checksums (for geometry and header). The tool updates them after modifying attributes to keep the metadata valid.
- **Filesystem Repair**: It uses `resize2fs` and `e2fsck` to adjust the filesystem size and remove shared block features, making the partition truly writable.
- **Loop Device Setup**: It sets up loop devices to mount the partitions temporarily for repairs.
- **SELinux Handling**: From v15 onward, the tool detects SELinux status and sets it to **permissive** if needed, to avoid permission issues.

### 5.4 After Reboot: Verifying RW Status

Once the device boots, you can verify that the partition is writable:
```bash
adb shell
su
mount -o rw,remount /system   # or /dev/block/... directly
# Or try creating a test file:
touch /system/test.txt
```
If `touch` succeeds, the partition is now RW.

---

<a id="note-section-7"></a>

## 🧪 Part 6: Advanced – Manual Patching with Linux Tools

While `superrepack` does everything on‑device, some users prefer a more hands‑on approach on a Linux PC. This is useful for batch modifications or when you don’t have root access on the device.

### 6.1 Workflow Overview

1. **Dump the `super` partition** from your device using `dd`.
2. **Unpack** using `superunpack` (or `lpunpack`).
3. **Modify** the extracted images (mount, edit, unmount).
4. **Repack** using `lpmake` (Android’s logical partition packing tool).
5. **Flash** the new `super` image back to the device.

### 6.2 Detailed Commands

#### Step 1: Dump the Super Partition
```bash
adb shell
su
dd if=/dev/block/bootdevice/by-name/super of=/sdcard/super.img
adb pull /sdcard/super.img .
```

#### Step 2: Unpack with `superunpack`
```bash
./superunpack super.img
```

#### Step 3: Modify the Extracted Images
- Mount the desired image (e.g., `system_a.ext4`) as a loop device:
  ```bash
  mkdir /mnt/system
  mount -o loop system_a.ext4 /mnt/system
  ```
- Make your changes (add/remove files, edit build.prop, etc.).
- Unmount and optionally check the filesystem:
  ```bash
  umount /mnt/system
  e2fsck -fy system_a.ext4
  ```

#### Step 4: Repack with `lpmake`
- You need the `lpmake` binary (from AOSP or compiled separately). Example command:
  ```bash
  lpmake --metadata-size 65536 --super-name super \
    --metadata-slots 3 \
    --device super:$(stat -c%s super.img) \
    --group somc_dynamic_partitions_a:$(stat -c%s system_a.ext4) \
    --partition system_a:readonly:$(stat -c%s system_a.ext4):somc_dynamic_partitions_a \
    --image system_a=system_a.ext4 \
    --output new_super.img
  ```
  (This is a simplified example; actual parameters depend on your device’s partition table.)

- Alternatively, you can use the `superrepack` approach and then `dd` the modified `super` back to the device.

#### Step 5: Flash the New Super Image
```bash
adb reboot bootloader
fastboot flash super new_super.img
fastboot reboot
```

### 6.3 Working with Sparse Images

- Some extracted images may be in **sparse** format (Android’s sparse image format). Use `simg2img` to convert to raw, and `img2simg` to go back.
- `superunpack` can handle both, but if you need to use tools like `mount`, you may need to convert.

---

<a id="note-section-8"></a>

## 🔨 Part 7: Building from Source

For developers who want to customise the tools, the source is available on GitHub.

### 7.1 Clone the Repository
```bash
git clone https://github.com/munjeni/super_image_dumper.git ~/super_image_tools
cd ~/super_image_tools
```

### 7.2 Build for Your Platform

The project uses a simple Makefile.

**Native build (Linux/Unix):**
```bash
make
```
This produces `superunpack`.

**Windows build (cross‑compile):**
```bash
make superunpack.exe
```
Requires MinGW or similar cross‑compiler.

**Android ARM64 (PIE) build:**
```bash
make superunpack.arm64_pie
make superrepack.arm64_pie
```
Make sure you have an ARM cross‑compiler (e.g., `aarch64-linux-gnu-gcc`).

### 7.3 Build Dependencies

- Standard C compiler (GCC/Clang)
- `make`
- For cross‑compilation: appropriate cross‑toolchain.

---

<a id="note-section-9"></a>

## 📜 Part 8: Changelog & Version History (Expanded)

Understanding the evolution of the tools helps in troubleshooting and knowing which features are available.

| Version | Date | Key Changes |
|---------|------|-------------|
| v1 | 21‑Jun‑2020 | Initial release – basic unpacking. |
| v1.1 | 22‑Jun‑2020 | Added file format detection, partition size correction, progress bar. |
| v2 | 03‑Apr‑2021 | Introduced RW extraction (`superunpack 1`) and `superrepack`. |
| v2 (4 Apr) | 04‑Apr‑2021 | Added ability to convert a single partition instead of all. |
| v3 | 04‑Apr‑2021 | Added return codes and logging for scripting. |
| v5 | 08‑Apr‑2021 | Integrated `resize2fs`, `e2fsck`, `simg2img`, `img2simg`, `lptools` build scripts. |
| v6 | 08‑Apr‑2021 | Better loop device detection and setup. |
| v7 | 08‑Apr‑2021 | Fixed SELinux status detection. |
| v8 | 15‑Apr‑2021 | Fixed loop device setup in `superrepack`. |
| v9 | 16‑Apr‑2021 | Made `losetup` Android‑compatible. |
| v11 | 01‑May‑2021 | Simplified – removed need for `rw` parameter in `superrepack`; added dm‑verity disabler. |
| v12 | 05‑May‑2021 | Old logs are now deleted before each run to prevent accumulation. |
| v13 | 06‑May‑2021 | Linux version made available for use on `super` dumps. |
| v14 | 07‑May‑2021 | Fixed compilation issues between Linux and Android. |
| v15 | 08‑May‑2021 | Uses `libselinux` to set SELinux permissive, instead of calling external tools. |

---

<a id="note-section-10"></a>

## 🚨 Part 9: Troubleshooting & Common Errors

### 9.1 “Couldn't clone file: Could not allocate block in ext2 filesystem”

- **Cause**: The filesystem still has shared blocks that prevent writing.
- **Solution**: Run `superrepack` **again**. Each pass runs `e2fsck -E unshare_blocks` which progressively removes shared blocks. It may take several passes.

### 9.2 Device Boots into Recovery or Gets Stuck at Logo

- **Cause**: dm‑verity detected a modified system partition and refuses to boot.
- **Solution**: Disable verity via Fastboot:
  ```bash
  fastboot flash vbmeta --disable-verity --disable-verification vbmeta.img
  ```
  This must be done after flashing the modified `super` or before repacking.

### 9.3 `superrepack` Cannot Open `/dev/block/bootdevice/by-name/super`

- **Cause**: The path is device‑specific.
- **Solution**: Find the correct `super` path using:
  ```bash
  ls -l /dev/block/bootdevice/by-name/
  ```
  or
  ```bash
  find /dev/block -name super
  ```
  Use the absolute path (e.g., `/dev/block/sda21`) instead.

### 9.4 SELinux Issues After Repack

- **Symptom**: Some operations (like `mount -o rw,remount`) are denied due to SELinux.
- **Solution**: The tool should automatically set SELinux to permissive. If not, you can manually do it:
  ```bash
  setenforce 0
  ```
  (Requires root). To make it permanent, you might need to modify the kernel command line or use a Magisk module.

### 9.5 `superrepack` Log Shows Errors After Many Runs

- **Cause**: Possibly a corrupted filesystem or insufficient space in the `super` partition.
- **Solution**: Ensure you have enough space. You may need to resize the partition using `resize2fs` manually after extraction.

### 9.6 Cannot Mount Extracted Images as RW

- **Cause**: You forgot to add the `1` parameter when extracting, or you didn’t run `e2fsck -E unshare_blocks`.
- **Solution**: Re‑extract with the `1` parameter, or run the repair commands on the existing images.

---

<a id="note-section-11"></a>

## ❓ Part 10: Frequently Asked Questions (FAQ)

**Q1: Is this tool compatible with all devices that have a `super` partition?**
- Yes, the LP metadata format is standardised. However, some OEMs may use custom modifications. The tool has been tested on many devices (Sony, Pixel, OnePlus, etc.) and should work.

**Q2: Can I convert only `vendor` to RW while leaving `system` RO?**
- Yes, specify the partition name as the second argument: `./superrepack ... vendor_a`.

**Q3: Does `superrepack` work on A/B slot devices?**
- Yes, it works with both slots. You can specify `system_a` or `system_b` individually, or run without arguments to convert all partitions in all slots.

**Q4: Will OTA updates still work after converting partitions to RW?**
- No, because OTA updates rely on the partition being unmodified and read‑only. Once you convert to RW, OTA will likely fail. You may need to restore the original state before applying OTA.

**Q5: Can I use `superunpack` on a live device’s `super` partition?**
- Yes, you can run it on Android with the correct path. However, ensure you have enough free space in the output directory (e.g., `/data/local/tmp`).

**Q6: What is the difference between `superunpack` and `lpunpack`?**
- `superunpack` is a standalone tool with no dependencies, supports drag‑and‑drop on Windows, provides detailed output, and automatically skips empty partitions. `lpunpack` is part of AOSP and requires the Android build environment.

**Q7: My device does not have `by-name` symlinks. How do I find the `super` block?**
- Use `ls -l /dev/block/platform/*/by-name/` or `ls -l /dev/block/*/super`. The actual block device might be like `/dev/block/mmcblk0p50`. You can also check the output of `cat /proc/partitions` to guess.

**Q8: Do I need to disable dm‑verity before using `superrepack`?**
- It’s highly recommended. The tool includes a dm‑verity disabler from v11 onward, but it may not work on all devices. Doing it manually via fastboot is safer.

**Q9: Can I use `superrepack` to convert partitions on Android TV or Wear OS?**
- Theoretically, if they use dynamic partitions and you have root, yes. However, these devices may have different partition layouts and security features.

**Q10: What if I forget to run `stop` before using `superrepack`?**
- The tool may still work, but there is a higher risk of filesystem corruption because the running system might have files open on the partition being modified.

---

<a id="note-section-12"></a>

## 📚 Part 11: Additional Resources & Community

- **XDA Thread**: [Super image tools | extract or make partitions RW in super partition](https://forum.xda-developers.com/t/tool-win-lin-and-darw-super-image-tools-extract-or-make-partitions-rw-in-super-partition.4120963/)
- **Source Code**: [GitHub – munjeni/super_image_dumper](https://github.com/munjeni/super_image_dumper)
- **Related Tools**:
  - [lpunpack / lpmake (AOSP)](https://android.googlesource.com/platform/system/core/+/master/fs_mgr/)
  - [simg2img / img2simg](https://android.googlesource.com/platform/system/core/+/master/libsparse/)
- **SystemRW / SuperRW Script**: A community script that wraps `superrepack` for easier use – search on XDA.

---

<a id="note-section-13"></a>

## ✅ Conclusion

Super Image Tools provide a powerful, flexible, and user‑friendly solution for working with Android’s dynamic partitions. Whether you are a developer, a modder, or an advanced user, `superunpack` and `superrepack` equip you with the ability to extract, modify, and repartition the `super` partition with ease.

By following this comprehensive guide, you can confidently perform operations that were previously complex and error‑prone. Remember to always backup your data, double‑check commands, and be patient with the multiple‑run requirement of `superrepack`.

Happy modding!

---

*This guide is based on Super Image Tools v15 (8 May 2021) and is kept as a reference for the community. Always check the XDA thread for the latest updates and discussions.*
