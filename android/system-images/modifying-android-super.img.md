---
title: Modifying Android super.img
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Modifying Android super.img

## Table of Contents
1. [Introduction](#introduction)
2. [Prerequisites](#prerequisites)
   - [Required Tools](#required-tools)
   - [Setting Up Your Linux Environment](#setting-up-your-linux-environment)
3. [Understanding the Super Image](#understanding-the-super-image)
   - [Dynamic Partitions](#dynamic-partitions)
   - [Sparse vs. Raw Images](#sparse-vs-raw-images)
   - [The EXT4 Shared Blocks Feature](#the-ext4-shared-blocks-feature)
4. [Step-by-Step Modification Procedure](#step-by-step-modification-procedure)
   - [Step 1: Obtain the Firmware and Extract `super.img`](#step-1-obtain-the-firmware-and-extract-superimg)
   - [Step 2: Convert Sparse to Raw](#step-2-convert-sparse-to-raw)
   - [Step 3: Unpack the Raw `super.img`](#step-3-unpack-the-raw-superimg)
   - [Step 4: Handle the "Shared Blocks" Issue](#step-4-handle-the-shared-blocks-issue)
   - [Step 5: Resize the Target Partition](#step-5-resize-the-target-partition)
   - [Step 6: Mount and Modify the Partition](#step-6-mount-and-modify-the-partition)
   - [Step 7: Unmount and Validate the Filesystem](#step-7-unmount-and-validate-the-filesystem)
   - [Step 8: Shrink the Partition to Minimum Size](#step-8-shrink-the-partition-to-minimum-size)
   - [Step 9: Obtain Correct Partition Sizes](#step-9-obtain-correct-partition-sizes)
   - [Step 10: Repack a New `super.img` with `lpmake`](#step-10-repack-a-new-superimg-with-lpmake)
   - [Step 11: Flash the New Image to Your Device](#step-11-flash-the-new-image-to-your-device)
   - [Step 12: Handle `vbmeta` and Disable Verification (if needed)](#step-12-handle-vbmeta-and-disable-verification-if-needed)
5. [Advanced Topics](#advanced-topics)
   - [Dealing with A/B Slots](#dealing-with-ab-slots)
   - [Modifying Multiple Partitions](#modifying-multiple-partitions)
   - [Building from Scratch with `super_empty.img`](#building-from-scratch-with-super_emptyimg)
   - [Creating a Flashable ZIP for Recovery](#creating-a-flashable-zip-for-recovery)
   - [Signing Images and AVB](#signing-images-and-avb)
6. [Troubleshooting Common Errors](#troubleshooting-common-errors)
   - [Error: `mount: wrong fs type, bad option, bad superblock`](#error-mount-wrong-fs-type-bad-option-bad-superblock)
   - [Error: `Invalid sparse file format at header magic`](#error-invalid-sparse-file-format-at-header-magic)
   - [Error: `Block device required` when mounting on Android](#error-block-device-required-when-mounting-on-android)
   - [Error: `lpmake` complains about metadata size or group size](#error-lpmake-complains-about-metadata-size-or-group-size)
   - [Error: `fastboot flash super` fails with `size too large` or `invalid partition`](#error-fastboot-flash-super-fails-with-size-too-large-or-invalid-partition)
   - [Bootloop or orange state warning](#bootloop-or-orange-state-warning)
7. [Safety, Backup, and Recovery](#safety-backup-and-recovery)
   - [Backup Your Current Super Partition](#backup-your-current-super-partition)
   - [Restoring Stock Firmware](#restoring-stock-firmware)
   - [Precautions Before Flashing](#precautions-before-flashing)
8. [Conclusion](#conclusion)

---

## Introduction

Android 10 and later introduced **Dynamic Partitions**, a system that allows the device to resize system, vendor, and product partitions on the fly. This enables seamless over‑the‑air (OTA) updates without the need to repartition the physical storage. Instead, all these logical partitions are contained within a single physical partition named `super`. Modifying the contents of `system.img` (or any other partition inside `super`) requires unpacking the `super.img`, editing the desired image, and repacking it. This guide provides a comprehensive, step‑by‑step walkthrough of that entire process, including all the pitfalls and advanced considerations.

Whether you want to remove bloatware, add custom binaries, tweak build.prop, or completely de‑Google your device, this guide will give you the knowledge to do so safely and effectively.

---

## Prerequisites

### Required Tools

You need the following command‑line tools. They are part of the Android Open Source Project (AOSP) and can be obtained by compiling the `system/extras` module or by downloading pre‑built binaries from trusted sources (e.g., XDA threads, custom ROM repositories).

| Tool        | Purpose                                                                 |
|-------------|-------------------------------------------------------------------------|
| `simg2img`  | Converts a sparse Android image to a raw (ext4) image.                   |
| `lpunpack`  | Extracts individual partition images from a raw `super.img`.            |
| `lpmake`    | Creates a new `super.img` from a set of partition images.               |
| `e2fsck`    | Checks and repairs an ext2/3/4 filesystem.                              |
| `resize2fs` | Resizes an ext2/3/4 filesystem.                                         |
| `fallocate` | Allocates space to a file (used to enlarge images).                     |

**Installing on Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install e2fsprogs util-linux
```
The Android‑specific tools (`simg2img`, `lpunpack`, `lpmake`) are not always available in package managers. You can obtain them by:

1. **Compiling from AOSP:**
   ```bash
   git clone https://android.googlesource.com/platform/system/extras
   cd extras
   make simg2img lpunpack lpmake
   ```
   (You will need a full AOSP build environment.)

2. **Using pre‑built binaries:** Many developers share pre‑compiled static binaries on XDA. Search for "lpmake binary" or "lpunpack binary" for your architecture (usually x86_64).

3. **Using Android's `otatools`:** Some custom ROMs include these tools in their `otatools` directory.

Place them in your `$PATH` or run them with explicit paths.

### Setting Up Your Linux Environment

- A native Linux installation is ideal, but a virtual machine (VMware/VirtualBox) with Ubuntu works well.
- Ensure you have at least **4 GB of free disk space** to hold the original `super.img` and the extracted/modified images.
- Use a terminal with root privileges (`sudo`) – most operations require superuser access.
- Install additional packages:
  ```bash
  sudo apt install p7zip-full unrar-free  # to extract firmware archives
  ```

---

## Understanding the Super Image

### Dynamic Partitions

Dynamic partitions were introduced with Android 10 to simplify OTA updates. Instead of having fixed‑size partitions like `system`, `vendor`, and `product`, these are now **logical partitions** inside a single physical partition, `super`. The `super` partition itself has a fixed size (e.g., 4 GiB) and contains a header that describes the layout of the logical partitions.

To view the layout of a `super.img` without unpacking, you can use:
```bash
lpdump super.raw.img
```
This prints information about the metadata, slot count, and each logical partition.

### Sparse vs. Raw Images

Android images are often stored in a **sparse format** to save disk space. A sparse image omits blocks that are all zeros, using a map to reconstruct the full image when read. Many stock firmware packages include `super.img` in sparse format.

- **Sparse:** `super.img` (typically ~1‑2 GB)
- **Raw:** `super.raw.img` (full size of the `super` partition, e.g., 4 GB)

`lpunpack` works only on **raw** images, so you must convert the sparse image first.

### The EXT4 Shared Blocks Feature

Starting with Android 10, Google introduced `EXT4_FEATURE_RO_COMPAT_SHARED_BLOCKS`. This is a filesystem feature that deduplicates identical blocks to reduce the image size. However, **it prevents the image from being mounted as read‑write (RW)**.

When you try to mount a shared‑blocks image, you get:
```
mount: wrong fs type, bad option, bad superblock on /dev/loop0
```
The solution is to **unshare the blocks** using `e2fsck -E unshare_blocks`. This creates a new image without shared blocks, which can then be mounted RW. The unshared image may be larger, so you need enough space in the `super` partition to accommodate it.

---

<a id="step-by-step-modification-procedure"></a>

## Step‑by‑Step Modification Procedure

### Step 1: Obtain the Firmware and Extract `super.img`

1. Download the stock firmware for your device. It is usually a `.zip` or `.7z` archive containing images like `boot.img`, `system.img`, `vendor.img`, and `super.img`.
2. Extract the archive to a working directory:
   ```bash
   mkdir ~/android_mod
   cd ~/android_mod
   unzip stock_firmware.zip -d stock
   # or
   7z x stock_firmware.7z -ostock
   ```
3. Locate the `super.img` file. If the firmware does **not** contain a `super.img` but instead has separate `system.img`, `vendor.img`, etc., then your device does **not** use dynamic partitions – you can skip this guide and modify those images directly.

### Step 2: Convert Sparse to Raw

```bash
cd ~/android_mod/stock
simg2img super.img super.raw.img
```
If you get `command not found`, ensure the tool is in your `PATH` or use the full path.

**Verify:** The raw image should be exactly the size of the `super` partition. You can check the size with `ls -lh super.raw.img`.

### Step 3: Unpack the Raw `super.img`

```bash
lpunpack super.raw.img
```
This will produce files like `system.img`, `vendor.img`, `product.img`, etc. – one for each logical partition inside `super`. The names correspond to the partition names in the metadata.

**Note:** Some partitions may not appear if they are not present in your device (e.g., `odm.img`, `system_ext.img`).

### Step 4: Handle the "Shared Blocks" Issue

Before you can mount and modify `system.img` (or any other partition), you **must** remove the shared blocks. Skip this step and you will get a mount error.

```bash
# For system.img:
e2fsck -E unshare_blocks system.img
```
This command will output a message like:
```
Pass 2: Checking directory structure
Pass 3: Checking directory connectivity
Pass 4: Checking reference counts
Pass 5: Checking group summary information
...
```
After completion, you will have a new file named `system.img.dup`. This file is the unshared version. Rename it to `system.img`:

```bash
mv system.img.dup system.img
```

**Important:** The unshared image is now larger. You may need to resize it further to allow modifications (see next step). If `unshare_blocks` fails because the partition is too small to hold the unshared data, you might have to **first resize the image** (Step 5) and then unshare. The order can be tricky; a safe approach is:

1. `fallocate -l 2.5G system.img` (increase size)
2. `resize2fs system.img 2.5G`
3. `e2fsck -E unshare_blocks system.img`
4. `mv system.img.dup system.img`
5. Proceed with mounting.

### Step 5: Resize the Target Partition

Now that you have a writable filesystem, you need to allocate more space to accommodate your modifications (e.g., adding files, increasing `build.prop`).

```bash
# Extend the image file to, say, 2.5 GB
fallocate -l 2.5G system.img

# Resize the filesystem to fill the new space
resize2fs system.img 2.5G
```
The `fallocate` command is fast and atomic. If your system does not support `fallocate`, you can use `dd if=/dev/zero of=system.img bs=1M count=2500 seek=...` but `fallocate` is preferred.

**Choose the size wisely:** It must be ≤ the free space available in the `super` partition after accounting for other partitions. We will calculate exact sizes later.

### Step 6: Mount and Modify the Partition

Create a mount point and mount the image with read‑write permissions.

```bash
mkdir system
sudo mount -t ext4 -o loop,rw system.img system/
```

Now you can freely modify the files inside `system/`. For example, to enable multi‑user support:

```bash
sudo nano system/build.prop
# Add or edit:
# fw.max_users=3
# fw.show_multiuserui=1
```

**Important:**
- Always use `sudo` when editing files, as they are owned by root.
- **Do not** modify files while inside the mount directory; use a separate terminal.
- For large operations (copying many files), consider using a GUI file manager with root privileges:
  ```bash
  sudo nautilus system/
  ```

**Handling SELinux Contexts:** If you add new files or binaries, you may need to restore the correct SELinux security contexts after unmounting. This is beyond the scope of this guide, but you can use `restorecon -R` on the mounted directory before unmounting. However, if you only edit existing files, SELinux contexts remain unchanged.

### Step 7: Unmount and Validate the Filesystem

After modifications, unmount the image. **Make sure you are not inside the mount point or any subdirectory.**

```bash
# Navigate out of the mount point
cd ~/android_mod/stock

# Unmount
sudo umount system/

# Check and repair filesystem
e2fsck -yf system.img
```
The `-y` flag answers "yes" to all repair prompts, which is safe for automated fixes. The `-f` forces checking even if the filesystem seems clean.

### Step 8: Shrink the Partition to Minimum Size

To save space and ensure the repacked `super.img` fits within the physical partition, shrink the filesystem to its minimum possible size.

```bash
resize2fs -M system.img
```
This will shrink the filesystem to the smallest size that can hold all current data. After shrinking, run `e2fsck` again:

```bash
e2fsck -yf system.img
```

### Step 9: Obtain Correct Partition Sizes

For `lpmake`, you need the exact file sizes of all partition images you will include in the new `super.img`. Use `stat`:

```bash
stat -c '%n %s' system.img vendor.img product.img
```
Example output:
```
system.img  1434726400
vendor.img  330866688
product.img 1373761536
```
Note these numbers. They are in bytes.

**Also determine the `super` partition size** on your device. This can be obtained by:
- Checking the scatter file (if using MediaTek) or partition table.
- Using `fastboot getvar all` and looking for `(max-download-size)` or `partition-size:super`.
- Checking the firmware's `partition-table.txt` or `META-INF/com/google/android/updater-script` in an OTA update package.

For example, if the `super` partition is exactly 4,294,967,296 bytes (4 GiB), note that number.

### Step 10: Repack a New `super.img` with `lpmake`

The `lpmake` command combines all partition images into a new `super.img`. This is the most critical step; incorrect parameters will cause the flash to fail.

```bash
lpmake \
    --metadata-size 65536 \
    --super-name super \
    --metadata-slots 1 \
    --device super:4294967296 \
    --group main:3139354624 \
    --partition system:readonly:1434726400:main --image system=./system.img \
    --partition vendor:readonly:330866688:main --image vendor=./vendor.img \
    --partition product:readonly:1373761536:main --image product=./product.img \
    --sparse \
    --output ./super.new.img
```

**Parameter Explanation (in depth):**

| Parameter | Description |
|-----------|-------------|
| `--metadata-size` | Maximum space allocated for the logical partition metadata. A value of 65536 (64 KiB) is standard and sufficient for most devices. |
| `--super-name` | The name of the physical partition (usually `super`). Must match the device's partition name. |
| `--metadata-slots` | Number of slots for metadata. Use `2` for A/B devices, `1` for non‑A/B. Check your device's `lpdump` output or firmware. |
| `--device super:size` | The **exact** size of the `super` partition in bytes. Must be divisible by 512. If wrong, flashing will fail. |
| `--group main:sum_of_sizes` | The sum of all partition sizes in that group. This must equal the total of the `--partition` sizes you specify. |
| `--partition name:readonly:size:group` | For each logical partition, specify its name, type (`readonly` for system/vendor/product), its **file size** in bytes, and the group it belongs to. |
| `--image name=./path` | The path to the corresponding image file for that partition. |
| `--sparse` | Outputs a sparse image (required for `fastboot flash`). |
| `--output` | The output file name. |

**Common mistakes:**
- Using the wrong `--device super` size. If you are unsure, you can use a slightly smaller value (e.g., 4,294,000,000) but it must be an exact multiple of 512. Better to get the exact size.
- Forgetting the `--sparse` flag – the resulting image will be raw, and `fastboot` will reject it.
- Using wrong `--metadata-slots` – check your device's `lpdump`.
- Mismatch between the group sum and the sum of partition sizes – `lpmake` will error.

### Step 11: Flash the New Image to Your Device

Before flashing, ensure your bootloader is unlocked.

1. **Enable OEM Unlocking:** On your device, enable **Developer Options**, then toggle **OEM unlocking**.
2. **Reboot to bootloader:**
   ```bash
   adb reboot bootloader
   ```
3. **Unlock the bootloader (this wipes data):**
   ```bash
   fastboot flashing unlock
   ```
   Follow the on‑screen prompts to confirm.
4. **Flash the new super image:**
   ```bash
   fastboot flash super super.new.img
   ```
5. **Reboot:**
   ```bash
   fastboot reboot
   ```

**If your device has A/B slots**, you may need to flash to both slots or specify the active slot. Typically, `fastboot flash super super.new.img` flashes to the current slot. If you want to flash to both, use `fastboot flash super:all super.new.img` (check your device support).

### Step 12: Handle `vbmeta` and Disable Verification (if needed)

If you modified system partitions, the device's **Verified Boot** (AVB) will likely fail verification on boot, causing the device to fall back to recovery or bootloop. To prevent this, you must flash a `vbmeta` image with verification disabled.

1. **Obtain the stock `vbmeta.img`** from your firmware.
2. **Disable verity and verification:**
   ```bash
   fastboot --disable-verity --disable-verification flash vbmeta vbmeta.img
   ```
3. This tells the bootloader not to enforce verification on the logical partitions. After this, your modified `super` should boot normally.

**Note:** Some devices require a **patched `vbmeta`** that has been signed with your own test key. Advanced users can use `avbtool` to create a custom `vbmeta`. This is beyond the scope of this guide but is well documented in AOSP.

---

## Advanced Topics

### Dealing with A/B Slots

A/B devices have two sets of partitions (slot A and slot B). The `super` partition also has slot‑specific metadata. When you run `lpmake`, you must specify `--metadata-slots 2`. However, the `lpunpack` tool extracts only the current slot's images. If you want to modify both slots, you need to repeat the process for each slot.

**To flash to both slots:**
```bash
fastboot flash super:all super.new.img
```
This writes the same image to both slots, which is usually fine.

### Modifying Multiple Partitions

You can modify any partition inside `super` using the same steps: unshare blocks (if needed), resize, mount, edit, shrink, and include in `lpmake`. Ensure the group sum includes all modified partition sizes.

### Building from Scratch with `super_empty.img`

Some firmware packages include a `super_empty.img` – this is a zero‑filled image of the correct size. You can use it as a base to create a brand‑new `super.img` without unpacking an existing one. However, you would need to create the partition metadata yourself using `lpmake` with the `--empty` flag. This is rarely needed unless you are porting a ROM.

### Creating a Flashable ZIP for Recovery

You can package your new `super.new.img` into a ZIP that can be flashed in custom recovery (like TWRP). The ZIP should contain the image and an `updater-script` that does:
```
package_extract_file("super.new.img", "/dev/block/by-name/super");
```
But be careful – this bypasses the logical partition mapping and may cause issues. It's safer to use `fastboot` for `super` partitions.

### Signing Images and AVB

If you want to maintain Verified Boot (to lock the bootloader again), you must sign your modified images with a private key and update `vbmeta` accordingly. This requires `avbtool` and is an advanced topic. Most custom ROM developers use the **test‑key** for testing and leave the bootloader unlocked.

---

## Troubleshooting Common Errors

### Error: `mount: wrong fs type, bad option, bad superblock`

**Cause:** The image has `shared_blocks` enabled, or the filesystem is corrupted.

**Solution:** Run `e2fsck -E unshare_blocks system.img` as described in Step 4. If that fails, you may need to increase the image size first (`fallocate` and `resize2fs`) and then try unsharing again.

### Error: `Invalid sparse file format at header magic`

**Cause:** The output image from `lpmake` is not sparse, or `fastboot` cannot parse it.

**Solution:** Ensure you included the `--sparse` flag when running `lpmake`. Also, verify that your `simg2img` conversion was successful.

### Error: `Block device required` when mounting on Android

**Cause:** You are trying to mount an image on Android using the toybox `mount` command, which does not support loop devices.

**Solution:** If you must mount on Android, use a static `busybox` binary that includes `mount` with loop support:
```bash
busybox mount -t ext4 -o loop,rw system.img /mnt/system
```
Alternatively, perform the modifications on a Linux PC.

### Error: `lpmake` complains about metadata size or group size

**Cause:** Your `--device super` size is smaller than the total size of the partitions plus metadata overhead, or the sum of partition sizes doesn't match the group sum.

**Solution:**
- Re‑calculate the sizes precisely. Use `stat -c '%s'` for each partition.
- Increase the `--device super` size if you have room (but it must match the physical partition).
- Reduce the size of your modified partition by removing more content or using `resize2fs -M` to shrink it more.
- If the metadata size is insufficient, increase `--metadata-size` (e.g., to 131072). But 65536 is usually enough.

### Error: `fastboot flash super` fails with `size too large` or `invalid partition`

**Cause:** The output `super.new.img` is larger than the physical `super` partition.

**Solution:** Shrink your modified partition(s) more aggressively. Remove unnecessary files (bloatware) to reduce the size, then run `resize2fs -M` again. Ensure the sum of all partition sizes is ≤ the `super` partition size minus metadata overhead (about 1 MB). Use `lpdump` on the original raw image to see the original layout and free space.

### Bootloop or orange state warning

**Cause:** AVB verification fails, or bootloader detects an unlocked state and shows a warning.

**Solution:**
- Flash `vbmeta` with `--disable-verity --disable-verification` as in Step 12.
- The orange state warning is cosmetic and can be ignored. Some Mediatek devices have patches to remove it – search XDA for your device.

---

## Safety, Backup, and Recovery

### Backup Your Current Super Partition

Before flashing, always back up your current `super` partition. You can do this in fastboot:
```bash
fastboot getvar partition-type:super
fastboot getvar partition-size:super
fastboot flash super:raw super_backup.img   # Not possible directly; use:
fastboot getvar partition-size:super
# Then use a tool like dd on the device if rooted, or use the stock firmware.
```
**Simpler:** Keep a copy of the original `super.img` from the firmware package.

### Restoring Stock Firmware

If something goes wrong, you can always flash the stock `super.img` back using:
```bash
fastboot flash super stock_super.img
```
and also flash the stock `vbmeta`:
```bash
fastboot flash vbmeta stock_vbmeta.img
```

### Precautions Before Flashing

- **Battery level** ≥ 80%.
- **Backup all user data** – unlocking the bootloader will wipe data.
- **Have the stock firmware** ready on your PC.
- **Do not interrupt the flash** – a failed flash can corrupt the `super` partition, leading to a brick. Use a reliable USB cable and port.

---

## Conclusion

Modifying `super.img` is a powerful way to customize your Android device. By following this comprehensive guide, you can safely unpack, modify, and repack `super.img` with confidence. The key steps are:

- Converting to raw and unpacking.
- **Always** unshare blocks before mounting.
- Resize the image to make room for changes.
- Mount, edit, unmount, and shrink.
- Repack with precise `lpmake` parameters.
- Flash with `fastboot` and handle `vbmeta`.

With these skills, you can de‑bloat, add features, or even port custom ROMs to devices that use dynamic partitions. Always remember to keep backups and proceed with caution. Happy modding!

---

*This guide was compiled from XDA community knowledge, Android documentation, and practical experience. For device‑specific help, visit the XDA Forums for your device.*
